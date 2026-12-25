"""takein.py : builds the review folders from the converted items and puts the inherited evidence in place where a module is complete"""
import warnings;warnings.filterwarnings('ignore')
from common import *;import authored as A,review as rv
from collections import Counter
for d in DAYS:
    it=rj(WK/d/'takeover-items.json');ev=rj(WK/d/'takeover-evidence.json')
    if not A.build(d,it): print(d,'NOT BUILT');continue
    wj(WK/d/'draft'/'takeover.json',it);got=Counter();C=Counter()
    bad=[r['qid'] for r in it for f in r['figures'] if not any(1 for _ in [0])]
    for st in('solve_a','solve_b','explain'):
        for b,q in rv.manifest(d)['batches'].items():
            if all(x in ev[st] for x in q): rv.write_json(rv.batch_paths(d,st,b)[1],[ev[st][x] for x in q]);got[st]+=1
    (WK/d/'out/mathcheck').mkdir(parents=True,exist_ok=True)
    for b in('math-m1','math-m2'):
        q=rv.manifest(d)['batches'][b]
        if all(x in ev['mathcheck'] for x in q): wj(WK/d/'out/mathcheck'/f'{b}.json',[ev['mathcheck'][x] for x in q]);got['mathcheck']+=1
    A.quiet(lambda:0);print(d,dict(got),'missing outputs',len(A.missing(d)))
