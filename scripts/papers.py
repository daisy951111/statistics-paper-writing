"""Retrieve annotated statistical writing examples from the bundled index."""
import argparse
import csv
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("terms", nargs="*", help="IDs, topics or literal search terms (OR)")
    p.add_argument("--journal", help="JASA, JRSSB, Biometrika, AoS, Biometrics, S&C, SiM")
    p.add_argument("--brief", action="store_true")
    args = p.parse_args()
    path = Path(__file__).resolve().parents[1] / "corpus" / "papers.tsv"
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    hits = []
    for row in rows:
        if args.journal and row["journal"].casefold() != args.journal.casefold():
            continue
        hay = " ".join(row[x] for x in ("tags","title","author","observation","use","boundary")).casefold()
        n = sum(t.casefold() == row["id"].casefold() or t.casefold() in hay for t in args.terms)
        if n or not args.terms:
            hits.append((-n, row))
    if not hits:
        p.error("未命中，试用 ID、一个关键词或不加筛选。")
    for _,r in sorted(hits,key=lambda x:x[0]):
        print("{id}  {journal}  {author} ({year})  {title}\n    https://doi.org/{doi}".format(**r))
        if not args.brief:
            print("    {version}  {alternate}\n    定位  {anchor}\n    观察  {observation}\n    迁移  {use}\n    边界  {boundary}\n".format(**r))
if __name__ == "__main__":
    main()
