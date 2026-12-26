"""Check the public reader and paper guides against the TSV corpus. Pass --write to rebuild."""
import argparse
import json
from pathlib import Path
import sys
sys.dont_write_bytecode = True
from paragraphs import corpus

BASE = Path(__file__).resolve().parents[1]
JOURNALS = {
    "S&C": ("SC", "Statistics and Computing"),
    "JASA": ("JASA", "Journal of the American Statistical Association"),
    "Biometrics": ("Biometrics", "Biometrics"),
    "SiM": ("SiM", "Statistics in Medicine"),
    "JRSSB": ("JRSSB", "Journal of the Royal Statistical Society, Series B"),
    "Biometrika": ("Biometrika", "Biometrika"),
    "AoS": ("AoS", "The Annals of Statistics"),
}


def reader_data(papers, roles):
    records = []
    for paper in papers.values():
        op = paper["opening"]
        record = {k: paper[k] for k in ("id","title","author","year","journal","doi")}
        record.update(version=paper["src"]["version"], entry=op["entry"], p=int(op["p_count"]),
                      f=int(op["i_first"]), basis=op["basis"], url=op["source"],
                      reading=op["reading"], note=op["note"], units=[])
        for part in paper["units"]:
            row = {k:part[k] for k in ("unit","anchor","items","transition","handoff","logic")}
            row["s"] = [[x["s"],roles[x["role"]],x["note"],x["term"]] for x in part["sentences"]]
            record["units"].append(row)
        records.append(record)
    return records


def table(*values):
    return "| " + " | ".join(str(x).replace("|", "&#124;") for x in values) + " |"


def guides(papers, roles):
    index = ["# 60 篇统计方法论文 · 阅读索引", "",
             "点击编号查看摘要逐句批注和引言段落分析。点击题名访问期刊 DOI。每篇的取材版本单独列出。", "",
             "[引言阅读页](https://daisy951111.github.io/statistics-paper-writing/) · [标注说明](../references/corpus.md) · [段落口径](../references/paragraph-data.md) · [返回项目](../README.md)", "",
             "编号沿用原始语料。A 和 I 分别表示摘要与引言句位数，P 是引言自然段数。独立列表另计。", "",
             "| 期刊 | 篇数 | A | I | P |", "|---|---:|---:|---:|---:|"]
    sections = []
    for name,(slug,title) in JOURNALS.items():
        rows = [p for p in papers.values() if p["journal"]==name]
        link = "guides/"+slug+".md"
        index.append(table(f"[{title}]({link})",len(rows),sum(len(p["A"]) for p in rows),
                           sum(len(p["I"]) for p in rows),sum(int(p["opening"]["p_count"]) for p in rows)))
        sections.extend(["", "## "+title, "", "| 编号 | 论文 | 年份 | 首段切入 | A | I | P |",
                         "|---|---|---:|---|---:|---:|---:|"])
        guide = ["# "+title, "", "[全部论文](../README.md) · [写作功能表](../roles.tsv) · [逐句数据](../moves.tsv)", "",
                 "A 标记摘要句序，I 标记引言句序。P 是原文自然段，L 是单列清单。表中内容为中文阅读批注，定位词只用于回查原文。", "",
                 "　".join(f"[{p['id']}](#{p['id'].lower()})" for p in rows)]
        for paper in rows:
            key=paper["id"]
            op,src=paper["opening"],paper["src"]
            doi=f"[{paper['title']}](https://doi.org/{paper['doi']})"
            sections.append(table(f"[{key}]({link}#{key.lower()})",doi,paper["year"],op["entry"],
                                  len(paper["A"]),len(paper["I"]),op["p_count"]))
            guide.extend(["","## "+key, "", doi, "",
                          f"{paper['author']} ({paper['year']}) · [{src['version']}]({src['source']}) · [引言分段依据]({op['source']}) · {src['group']}组",
                          "", "### 摘要逐句读", "", "| 句序 | 写作功能 | 本句作用 | 定位词 |", "|---|---|---|---|"])
            for s in paper["A"]:
                role=roles[s["role"]]
                if s["secondary"]!="-":
                    role+=" + "+roles[s["secondary"]]
                guide.append(table("A"+s["s"], role, s["cue"],s["term"]))
            guide.extend(["","### 引言如何展开","",op["reading"],"",
                          "| 段落 | 句序 | 与前段的衔接 | 段内逻辑 |","|---|---|---|---|"])
            for s in paper["units"]:
                ids="I"+s["start"]+("–I"+s["end"] if s["start"]!=s["end"] else "")
                bridge=s["transition"]+(" · "+s["handoff"] if s["unit"]!="P1" else "")
                guide.append(table(s["unit"],ids,bridge,s["logic"]))
            if op["note"]:
                guide.extend(["","分段说明　"+op["note"]])
            guide.extend(["", "[返回论文索引](../README.md)"])
        yield BASE/"corpus"/link, "\n".join(guide)+"\n"
    yield BASE/"corpus"/"README.md","\n".join(index+sections)+"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Rebuild the journal guides and reader data")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Please run without -O so that validation is enabled.")
    papers, roles = corpus()
    assert set(x["journal"] for x in papers.values()) == set(JOURNALS)
    reader = BASE / "index.html"
    html = reader.read_text(encoding="utf-8")
    marker = "const D="
    if html.count(marker) != 1:
        parser.error("Cannot locate the reader's data block")
    prefix, body=html.split(marker)
    _, end=json.JSONDecoder().raw_decode(body)
    data=reader_data(papers, roles)
    counts=(len(data),sum(x["p"] for x in data),sum(len(p["I"]) for p in papers.values()),
            sum(len(p["A"]) for p in papers.values()))
    if counts != (60,500,2807,458):
        parser.error("Counts changed. Update the reader headings, guides and summaries before rebuilding.")
    encoded=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
    outputs = list(guides(papers,roles))+[(reader,prefix+marker+encoded+body[end:])]
    stale=[]
    for target,content in outputs:
        if not target.is_file() or target.read_text(encoding="utf-8")!=content:
            stale.append(str(target.relative_to(BASE)))
            if args.write:
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_text(content,encoding="utf-8")
    if stale and not args.write:
        sys.exit("Out of date: "+", ".join(stale))
    print(f"60 papers, 458 abstract and 2,807 introduction positions, 500 paragraphs. Updated {len(stale)} files.")


if __name__=="__main__":
    main()
