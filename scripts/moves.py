"""Inspect sentence functions in the statistics writing corpus (standard library)."""
import argparse
import csv
from pathlib import Path
from statistics import median
from collections import Counter
import itertools

base = Path(__file__).resolve().parents[1] / 'corpus'


def read(name):
    with (base / (name + '.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def read_all():
    roles = {r['code']: r['name'] for r in read('roles')}
    p = {r['id']: r for r in read('papers')}
    sources = read('sources')
    assert len(p) == len(sources) == len({v['doi'].lower() for v in p.values()}) == 60
    assert set(p) == {s['id'] for s in sources}
    for source in sources:
        x = p[source['id']]
        x['src'] = source
        x['A'], x['I'] = [], []
    for r in read('moves'):
        seq = p[r['id']][r['sec']]
        assert int(r['s']) == len(seq) + 1 and r['role'] in roles
        assert r['secondary'] in [*roles, '-'] and r['secondary'] != r['role']
        assert int(r['block']) in ([1] if not seq else [int(seq[-1]['block']), int(seq[-1]['block'])+1])
        seq.append(r)
    for x in p.values():
        for sec in 'AI':
            assert len(x[sec]) == int(x['src'][sec]) > 0
    return p, roles


def runs(rows):
    for _, group in itertools.groupby(rows, key=lambda x: x['block']):
        g = list(group)
        yield g[0]['s'], g[-1]['s'], g[0]['cue'], ''.join(x['role'] for x in g)


def window(seq, pattern, gap):
    for i, s in enumerate(seq):
        if s != pattern[0]:
            continue
        end = i
        for c in pattern[1:]:
            end = seq.find(c, end+1, end+gap+2)
            if end < 0:
                break
        if end >= i:
            return i+1, end+1


def stats(p, sec, roles):
    seqs = [''.join(x['role'] for x in r[sec]) for r in p]
    print(sec, '篇数', len(seqs), '句数', sum(map(len, seqs)), '每篇中位数', median(map(len, seqs)))
    for label, f in [('首句', lambda s:s[0]), ('末句', lambda s:s[-1])]:
        print(label, ' '.join(roles[k]+str(v) for k, v in Counter(map(f, seqs)).most_common()))
    for c in 'GMTEA':
        pos = [100*s.index(c)/max(1,len(s)-1) for s in seqs if c in s]
        if pos:
            print(roles[c], f'{len(pos)}/{len(seqs)} 篇，首次出现位置中位数 {median(pos):.1f}%')
    print('先出现缺口，随后有构造的篇数', sum('G' in s and 'M' in s.split('G', 1)[1] for s in seqs))
    print('相邻 G→M 的篇数', sum('GM' in s for s in seqs))


def main():
    data, roles = read_all()
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('ids', nargs='*', help='B1 S3 等，省略时列出统计')
    p.add_argument('--section', choices=['A', 'I', 'AI'], default='AI')
    p.add_argument('--journal', help='JASA / AoS / Biometrika / JRSSB / S&C / SiM / Biometrics')
    p.add_argument('--group', choices=['参考', '练习'])
    p.add_argument('--kind', choices=['期刊正文', '作者稿', '预印本'])
    p.add_argument('--pattern', help='按主功能序列查找，如 GM 或 GIM')
    p.add_argument('--gap', type=int, default=0, help='相邻指定角色间最多可夹几个其他句子')
    p.add_argument('--outline', action='store_true', help='引言只显示功能块，原文自然段另查 paragraphs.py')
    p.add_argument('--stats', action='store_true')
    a = p.parse_args()
    if a.gap < 0 or a.pattern is not None and (not a.pattern or any(c not in roles for c in a.pattern)):
        p.error('检查间隔与角色代码')
    ids = [k.upper() for k in a.ids] or list(data)
    if set(ids)-set(data):
        p.error('未找到 ID ' + ','.join(sorted(set(ids)-set(data))))
    items = [data[k] for k in dict.fromkeys(ids)]
    items = [x for x in items if (not a.journal or a.journal.lower()==x['journal'].lower())
             and all(not v or x['src'][key]==v for key, v in [('kind', a.kind), ('group', a.group)])]
    if not items:
        p.error('筛选后没有论文')
    print('  '.join(c+v for c, v in roles.items()))
    if a.stats or not a.ids and not a.pattern:
        for sec in a.section:
            stats(items, sec, roles)
        if not a.pattern:
            return
    for x in items:
        displayed = False
        for sec in a.section:
            rows = x[sec]
            seq = ''.join(r['role'] for r in rows)
            loc = window(seq, a.pattern, a.gap) if a.pattern else None
            if a.pattern and not loc:
                continue
            if not displayed:
                print('\n{id} {journal} {author} ({year}) {title} https://doi.org/{doi}'.format(**x))
                print('标注版本', x['src']['version'], x['src']['source'])
                displayed = True
            if loc:
                lo, hi = loc
                print(f'{sec}{lo}–{sec}{hi}', seq[lo-1:hi], ' · '.join(dict.fromkeys(z['cue'] for z in rows[lo-1:hi])))
            elif sec == 'I' and a.outline:
                print('以下是论证功能块，原文自然段请查 paragraphs.py')
                for lo, hi, cue, rolestr in runs(rows):
                    print(f'I{lo}–I{hi}', rolestr, cue)
            else:
                for t in rows:
                    alt = t['secondary']
                    print(sec+t['s'], roles[t['role']]+(' + '+roles[alt] if alt!='-' else ''), t['cue'], t['note'] if sec=='I' else '', t['term'], '页'+t['page'] if t['page']!='-' else '')


if __name__ == '__main__':
    main()
