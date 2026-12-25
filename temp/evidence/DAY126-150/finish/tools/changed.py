"""changed.py : after split: editor inputs for the items of every round not yet solved, and the workflow arguments"""
import contextlib,io;from common import *;import authored as A
R=[];ed=[]
for d in DAYS:
    if not (WK/d/'manifest.json').exists(): continue
    T=A.rounds(d)[-1]
    if T==d or (WK/T/'out/solve_a/all.json').exists(): continue
    c=rj(WK/T/'manifest.json')['counts'];R.append((T,sum(c.values()),bool(c.get('math'))));o=[]
    for x in A.rv.manifest(T)['questions']:
        v=A.view(T,x['qid']);o.append(dict(qid=x['qid'],skill=A.MAN[f"{d}/{x['qid']}"]['skill'],passage=v['passage'],stem=v['stem'],choices=v['choices'],key=v['key'],accepted=v['accepted'],figures={'r2:'+i['key']:i['path'] for i in A.rv.source(T,x['qid'])['images'].values()}))
    wj(WK/'edit'/f'{d}-changed.json',o);(WK/'edit'/f'{d}-changed.out.json').unlink(missing_ok=True);ed.append(f'{d}-changed')
g=[];c=[];n=0
for T,k,_ in R:
    if c and n+k>45: g.append(c);c=[];n=0
    c.append(T);n+=k
if c: g.append(c)
print(json.dumps(dict(rounds=g,math=[T for T,_,m in R if m],editGroups=[ed[i:i+12] for i in range(0,len(ed),12)])))
