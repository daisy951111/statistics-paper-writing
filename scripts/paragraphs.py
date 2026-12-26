"""Query the source paragraphs and their editorial reading. Python 3.9+, stdlib."""
import argparse
import statistics
import sys
from collections import Counter
sys.dont_write_bytecode = True
from moves import read, read_all


def corpus():
    papers, roles = read_all()
    openings = read('openings')
    assert len(openings) == len(papers) == 60
    assert {x['id'] for x in openings} == set(papers)
    for op in openings:
        item = papers[op['id']]
        item['opening'], item['units'] = op, []
        assert op['source'].startswith('https://') and op['basis'] and op['reading']
    for r in read('paragraphs'):
        item = papers[r['id']]
        us = item['units']
        start, end = int(r['start']), int(r['end'])
        assert start == (int(us[-1]['end']) + 1 if us else 1)
        assert start <= end <= len(item['I']) and r['logic'] and r['transition'] and r['anchor'] and r['handoff']
        r['sentences'] = item['I'][start - 1:end]
        assert int(r['items']) >= 0
        us.append(r)
    for x in papers.values():
        seq, op = x['units'], x['opening']
        assert seq[0]['unit'] == 'P1' and seq[0]['end'] == op['i_first']
        assert int(seq[-1]['end']) == len(x['I'])
        assert [u['unit'] for u in seq if u['unit'].startswith('P')] == [
            'P'+str(i+1) for i in range(int(op['p_count']))]
        assert [u['unit'] for u in seq if u['handoff']=='起笔']==['P1']
        assert len(set(u['anchor'] for u in seq)) == len(seq)
        assert all(u['unit'].startswith('P') or (x['id']=='R4' and u['unit']=='L1' and u['items']=='4') for u in seq)
    return papers, roles


def stats(xs):
    n = [int(x['opening']['p_count']) for x in xs]
    f = [int(x['opening']['i_first']) for x in xs]
    scale = lambda a: f'{min(a)}–{max(a)}，中位数 {statistics.median(a):g}'
    print(f'{len(xs)} 篇，{sum(n)} 个自然段，{sum(len(x["I"]) for x in xs)} 个原标注句位。')
    print('每篇段数', scale(n), '｜首段句位', scale(f), '｜5–7 段', sum(5<=v<=7 for v in n))
    for key in ['entry','basis']:
        print(' '.join(k+' '+str(v) for k,v in Counter(x['opening'][key] for x in xs).most_common()))
    print('含引言内小节和导航。独立列表不计段。区间与中位数只描述所选版本。')


def main():
    articles, roles = corpus()
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('ids', nargs='*')
    ap.add_argument('--group', choices=['参考','练习'])
    ap.add_argument('--journal', help='例如 S&C、JASA 或 Biometrics')
    ap.add_argument('--entry', choices=sorted({x['opening']['entry'] for x in articles.values()}))
    ap.add_argument('--stats', action='store_true')
    ap.add_argument('--check', action='store_true')
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--opening',action='store_true',help='同时显示首段与次段')
    g.add_argument('--at',type=int,help='原句序 I 的编号，返回所在段及相邻段')
    g.add_argument('--bridge',help='承接类型关键词，如 比较 或 引出限制，显示前后段')
    ap.add_argument('--sentences',action='store_true')
    a = ap.parse_args()
    if a.check:
        print('已核对文章、原句位覆盖、段序、列表、来源字段与定位。此检查不判定语义。')
    ids = list(dict.fromkeys(z.upper() for z in a.ids)) or list(articles)
    if set(ids)-articles.keys():
        ap.error('未知 ID ' + ','.join(sorted(set(ids)-articles.keys())))
    if a.at is not None and (len(ids)!=1 or a.at<1 or a.at>len(articles[ids[0]]['I'])):
        ap.error('--at 需要给出一篇论文的 ID 和范围内的引言句序')
    xs=[articles[k] for k in ids if
        (not a.journal or a.journal.lower()==articles[k]['journal'].lower()) and
        (not a.group or a.group==articles[k]['src']['group']) and
        (not a.entry or a.entry==articles[k]['opening']['entry']) and
        (not a.bridge or any(a.bridge in r['transition'] for r in articles[k]['units'][1:]))]
    if not xs:
        ap.error('此筛选条件没有对应论文。')
    if a.stats or not (a.ids or a.opening or a.at or a.bridge or a.sentences):
        stats(xs)
        return
    for x in xs:
        op, seq = x['opening'], x['units']
        print('\n{id}  {journal}  {author} ({year})  {title}  https://doi.org/{doi}'.format(**x))
        print(x['src']['version'],op['basis'],op['source'])
        print(op['p_count']+' 段 ｜ '+op['entry']+'切入 ｜ '+op['reading'])
        if op['note']:
            print('核对提示',op['note'])
        want=set(range(len(seq)))
        if a.opening:
            want={0,1}
        if a.at is not None:
            j=next(i for i,u in enumerate(seq) if int(u['start'])<=a.at<=int(u['end']))
            want={j-1,j,j+1}
        if a.bridge:
            want={n for i,u in enumerate(seq) if i and a.bridge in u['transition'] for n in (i-1,i)}
        for i,u in enumerate(seq):
            if i not in want:
                continue
            at='I'+u['start']+('–I'+u['end'] if u['start']!=u['end'] else '')
            pre=seq[i-1]['unit']+' → ' if i else ''
            mark=' · 列举 '+u['items']+' 项' if int(u['items']) else ''
            print(f"{pre}{u['unit']}  {at}  {u['transition']}  [{u['anchor']}{mark}]")
            if i:
                print('   承接',u['handoff'])
            print('   段内',u['logic'])
            if a.sentences:
                for r in u['sentences']:
                    print('   I'+r['s'],roles[r['role']],r['note'],r['term'])
if __name__=='__main__':
    main()
