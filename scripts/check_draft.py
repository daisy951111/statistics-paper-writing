"""Read-only checks of explicit UTF-8 TeX/Markdown files and optional BibTeX files.
No TeX evaluation, includes, file changes, or external lookups. Review findings by hand.
"""
import argparse, collections, re
from pathlib import Path

FLAGS = [
 ("待填", r"\b(?:TODO|FIXME|TBD|XX+)\b|待补|待核实|待填|\?\?"),
 ("新颖性", r"\b(?:the first (?:method|approach|study|estimator|to)|unprecedented|state[- ]of[- ]the[- ]art|novel)\b|首次|首个|填补.*空白"),
 ("比较基准", r"\b(?:outperform\w*|superior|uniformly better|more efficient|significantly|fastest|more accurate)\b|显著优于|全面优于|始终优于"),
 ("理论范围", r"\b(?:oracle propert\w*|oracle inequalit\w*|exact (?:inference|coverage|pivot)|uniformly valid|minimax|globally converg\w*|doubly robust|unbiased)\b|精确推断|双重稳健|全局收敛|渐近最优"),
 ("推断口径", r"\b(?:post[- ]selection|coverage|simultaneous (?:bands?|inference)|confidence bands?|causal effects?)\b|覆盖率|因果效应|选择后推断"),
 ("引言语气", r"^\s*(?:first(?:ly)?|second(?:ly)?|third(?:ly)?|finally)\s*[,，]|[?？](?:\s|$)"),
]
LABEL = re.compile(r"\\label\s*\{([^{}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|[Cc]ref|pageref|autoref|nameref)\*?\s*\{([^{}]+)\}")
CITE = re.compile(r"\\(?:[Cc]ite(?:[pt]|alp|alt|author|yearpar|year|num)?|[Pp]arencite|[Tt]extcite|autocite|nocite)\*?\s*(?:\[[^\]]*\]\s*){0,2}\{([^{}]+)\}")
BIB = re.compile(r"(?im)^\s*@[a-z]+\s*[\{(]\s*([^,\s{}()]+)\s*,")
def uncomment(s):
    for i,c in enumerate(s):
        if c == "%" and (i-len(s[:i].rstrip("\\"))) % 2 == 0:
            return s[:i]
    return s

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("draft",nargs="+",type=Path)
    p.add_argument("--bib",action="append",type=Path,default=[])
    p.add_argument("--closed",action="store_true",help="All referenced TeX parts are given, check missing labels")
    args=p.parse_args()
    notes=[]
    labels=collections.defaultdict(list)
    entries=collections.defaultdict(list)
    refs=[]; cites=[]
    for file in dict.fromkeys(args.bib):
        src=file.read_text(encoding="utf-8-sig")
        for m in BIB.finditer(src):
            entries[m[1]].append(f"{file}:{1+src.count(chr(10),0,m.start(1))}")
    for file in dict.fromkeys(args.draft):
        lines=file.read_text(encoding="utf-8-sig").splitlines()
        if file.suffix.lower() in (".tex",".ltx"):
            lines=[uncomment(s) for s in lines]
        for i,s in enumerate(lines,1):
            for title,pattern in FLAGS:
                m=re.search(pattern,s,re.I)
                if m:
                    notes.append((f"{file}:{i}",title,s[max(0,m.start()-28):m.end()+52].strip()))
        src="\n".join(lines)
        for rx,kind in [(LABEL,"label"),(REF,"ref"),(CITE,"cite")]:
            for m in rx.finditer(src):
                loc=f"{file}:{1+src.count(chr(10),0,m.start())}"
                for key in map(str.strip,m[1].split(",")):
                    if not key or "\\" in key or key=="*":
                        continue
                    if kind=="label":
                        labels[key].append(loc)
                    else:
                        (refs if kind=="ref" else cites).append((loc,key))
    for obj,caption in [(labels,"重复标签"),(entries,"重复文献键")]:
        for key,locations in obj.items():
            if len(locations)>1:
                notes.append((", ".join(locations),caption,key))
    for loc,key in refs:
        if args.closed and key not in labels:
            notes.append((loc,"所给 TeX 未找到标签",key))
    for loc,key in cites:
        if args.bib and key not in entries:
            notes.append((loc,"所给 bib 未找到键",key))
    print(f"共 {len(notes)} 项人工核对线索。语义提示不判错。仅扫描指定文件，无法识别所有宏、代码环境或外部标签。")
    for item in notes:
        print(*item,sep="  ")
if __name__=="__main__":
    main()
