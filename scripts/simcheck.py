"""Summarize one scalar estimand per scenario. UTF-8 CSV, no dependencies.
Required scenario,rep,method,truth,estimate,status. One row incl. failure per planned cell.
status=ok|fail|timeout|not_selected. Optional selected=0|1, lo,hi (both or neither).
If selected is supplied, errors and intervals use selected=1 successes only.
"""
import argparse, csv, itertools, json, math, statistics as st
from collections import Counter, defaultdict

def check(test, message):
    if not test:
        raise ValueError(message)

def number(x,where):
    v=float(x)
    check(math.isfinite(v),f"{where} nonfinite input")
    return v

def mcse(xs):
    return st.stdev(xs)/math.sqrt(len(xs)) if len(xs)>1 else None

def point(xs):
    return {"value":st.mean(xs) if xs else None,"mcse":mcse(xs)}

def rate(k,n):
    out={"hits":k,"denominator":n,"value":None,"mcse":None,"wilson95":None}
    if n:
        h=k/n; z=1.959963984540054; q=z*z/n
        radius=z*math.sqrt((h*(1-h)+q/4)/n)/(1+q)
        center=(h+q/2)/(1+q)
        out.update(value=h,mcse=math.sqrt(h*(1-h)/n) if 0<k<n else None,
                   wilson95=[max(0,center-radius) if k else 0,min(1,center+radius) if k<n else 1])
    return out

def read(path):
    data=defaultdict(lambda:defaultdict(dict))
    truths={}
    with open(path,encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f)
        keys=reader.fieldnames or []
        check(len(set(keys))==len(keys),"duplicate header")
        check(set("scenario rep method truth estimate status".split())<=set(keys),"missing required columns")
        select="selected" in keys
        ci="lo" in keys
        check(ci==("hi" in keys),"provide both lo and hi columns")
        for raw in reader:
            line=f"line {reader.line_num}"
            check(None not in raw and None not in raw.values(),line+" invalid field count")
            r={k:v.strip() for k,v in raw.items()}
            s,m,i,t=r["scenario"],r["method"],r["rep"],r["status"]
            check(s and m and i,line+" empty key")
            check(i not in data[s][m],line+" duplicate scenario/method/rep")
            check(t in {"ok","fail","timeout","not_selected"},line+" invalid status")
            y=number(r["truth"],line)
            check(truths.setdefault((s,i),y)==y,line+" inconsistent paired truth")
            sel=r.get("selected","1")
            check(sel in ("0","1") or (sel=="" and t in ("fail","timeout")),line+" invalid selection flag")
            check(t!="not_selected" or sel=="0",line+" not_selected requires selected=0")
            if t=="ok":
                e=number(r["estimate"],line)-y
                check(math.isfinite(e*e),line+" error too large")
            else:
                check(not r["estimate"],line+" non-ok estimate must be blank")
                e=None
            active=(t=="ok" and sel=="1")
            interval=None
            if ci and (r["lo"] or r["hi"]):
                check(active,line+" interval outside evaluation set")
                l,h=number(r["lo"],line),number(r["hi"],line)
                check(l<=h and math.isfinite(h-l),line+" invalid interval")
                interval=(int(l<=y<=h),h-l)
            data[s][m][i]=(t,sel,e if active else None,interval)
    check(data,"empty input")
    return data,select,ci

def summarize(path,planned=None):
    data,select,ci=read(path)
    result={"scope":"selected successful fits only" if select else "successful fits only",
            "coverage_scope":"available intervals among evaluated fits",
            "paired_direction":"first minus second, common evaluated rep IDs only",
            "warnings":[],"scenarios":{}}
    warn=result["warnings"].append
    if planned is None:
        warn("No planned count supplied. IDs missing from every method cannot be detected.")
    else:
        check(planned>0,"planned must be positive")
    for s,methods in data.items():
        ids=set().union(*(set(d) for d in methods.values()))
        goal=planned if planned is not None else len(ids)
        check(len(ids)<=goal,s+" observed IDs exceed planned count")
        group={"planned":planned,"distinct_ids":len(ids),"methods":{},"paired":[]}
        result["scenarios"][s]=group
        by={}
        for m,rows in sorted(methods.items()):
            miss=goal-len(rows)
            if miss:
                warn(f"{s}/{m}: {miss} missing rows")
            counts=Counter(r[0] for r in rows.values())
            if counts["fail"]+counts["timeout"]:
                warn(f"{s}/{m}: errors exclude failed runs. Check informative failures.")
            by[m]={i:r[2] for i,r in rows.items() if r[2] is not None}
            e=list(by[m].values()); sq=[v*v for v in e]
            rm=math.sqrt(st.mean(sq)) if e else None
            se=mcse(sq)
            a={"status":dict(counts),"rows":len(rows),"missing":miss,"evaluated":len(e),
               "bias":point(e),"mse":point(sq),"rmse":rm,
               "rmse_mcse_delta":se/(2*rm) if rm and se is not None else None}
            if select:
                a["selected_known"]=sum(r[1]!="" for r in rows.values())
                a["selected_count"]=sum(r[1]=="1" for r in rows.values())
            if ci:
                ints=[r[3] for r in rows.values() if r[3] is not None]
                a["coverage"]=rate(sum(v[0] for v in ints),len(ints))
                a["interval_length"]=point([v[1] for v in ints])
                a["missing_intervals"]=len(e)-len(ints)
                if len(e)>len(ints):
                    warn(f"{s}/{m}: missing intervals. Coverage conditional on interval availability.")
            group["methods"][m]=a
        for a,b in itertools.combinations(sorted(by),2):
            both=sorted(by[a].keys() & by[b].keys())
            group["paired"].append({"first":a,"second":b,"common_n":len(both),
                "first_rmse":math.sqrt(st.mean(by[a][i]**2 for i in both)) if both else None,
                "second_rmse":math.sqrt(st.mean(by[b][i]**2 for i in both)) if both else None,
                "delta_bias":point([by[a][i]-by[b][i] for i in both]),
                "delta_mse":point([by[a][i]**2-by[b][i]**2 for i in both])})
            if len(both)<goal:
                warn(f"{s}/{a}-{b}: common subset may differ from marginal targets.")
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--planned",type=int,help="planned replicates per scenario and method")
    x=p.parse_args()
    try:
        print(json.dumps(summarize(x.csv,x.planned),ensure_ascii=False,allow_nan=False,indent=2))
    except (ValueError,OSError,OverflowError,csv.Error) as exc:
        p.error(str(exc))
