"""critic.py: stage DAY... writes the critic inputs of the current versions; apply DAY... turns findings and difficulty shortfalls into rewrite requests."""
import sys,json,re
import finalize as F
from collections import Counter
# findings settled by code (accepted lists now carry every form the 5-character box can hold), so no rewrite is needed
SETTLED={('DAY126','math-m2-17'),('DAY129','math-m1-07')}
A=F.A;r=A.r;P=A.plan();RK={'easy':0,'medium':1,'hard':2}
def cin(d,m,k): return r.ROOT/f'work/{d}.critic/{m}-{k}.json'
def k_of(d,m):
    k=1
    while cin(d,m,f'out{k}').exists(): k+=1
    return k
def stage(days):
    jobs=[]
    for d in days:
        L=F.latest(d);seen=set();mix=[]
        for p in (r.ROOT/f'work/{d}.critic').glob('*-out*.json'): seen|={(x['qid'],x['unit']) for x in r.read_json(p.with_name(p.name.replace('-out','-in')))}
        for m in('english-m1','english-m2','math-m1','math-m2'):
            S=[]
            for q in F.order(d):
                if not q.startswith(m) or q not in L or L[q]['why'] or (q,L[q]['unit']) in seen: continue
                x=L[q]['rec'];src=r.source(L[q]['unit'],q);S.append(dict(qid=q,unit=L[q]['unit'],skill=x['tags']['skill'],type=x['type'],passage=x['passage'],stem=x['stem'],choices=x['choices'],key=x['key'],accepted=x['accepted'],explanation=x['explanation']['text'],figures={f"r2:{f['key']}":[f['alt'],next(i['path'] for i in src['images'].values() if i['key']==f['key'])] for f in x['figures']}))
            mix+=[(m,S)]
        n=sum(len(S) for _,S in mix);mix=[('mixed',[x for _,S in mix for x in S])] if n<=30 else mix
        for m,S in mix:
            if S: k=k_of(d,m);r.write_json(cin(d,m,f'in{k}'),S);jobs.append([d,m,k,len(S)])
    print(json.dumps(jobs))
def apply(days,difficulty=True):
    units=set();nfix=nd=0
    for d in days:
        L=F.latest(d);req={}
        for p in sorted((r.ROOT/f'work/{d}.critic').glob('*-out*.json')):
            V={v['qid']:v for v in r.read_json(p)};I=r.read_json(p.with_name(p.name.replace('-out','-in')));assert set(V)=={x['qid'] for x in I},p
            for x in I:
                if V[x['qid']]['verdict']=='fix' and (d,x['qid']) not in SETTLED and L[x['qid']]['unit']==x['unit']: req[x['qid']]='an adversarial editor found: '+V[x['qid']]['problem'];nfix+=1
        mark=r.ROOT/f'work/{d}.critic/difficulty-done'
        if difficulty and not mark.exists():
            mark.write_text('one pass per form\n')
            for m in('english-m1','english-m2','math-m1','math-m2'):
                Q=[q for q in F.order(d) if q.startswith(m)];tag={q:L[q]['rec']['tags']['difficulty'] for q in Q};pl={q:P[f'{d}/{q}']['difficulty'] for q in Q};want=Counter(pl.values());got=Counter(tag.values())
                over=got['easy']-want['easy']-1;hard=want['hard']-got['hard']
                for q in Q:   # hard shortfall first, then surplus easy items planned as harder
                    if len(L[q]['history'])>=3 or q in req or L[q]['why']: continue
                    if hard>0 and pl[q]=='hard' and tag[q]!='hard': lv='hard';hard-=1;over-=tag[q]=='easy'
                    elif over>0 and tag[q]=='easy' and pl[q]!='easy': lv=pl[q];over-=1
                    else: continue
                    req[q]=f"an independent reviewer rated this item {tag[q]}, but the form needs it {lv}. Keep the subject if it serves, but make the reasoning clearly {lv} on the real SAT: finer distinctions between choices, each wrong choice right about part of the text (R&W), or an extra linked step or non-obvious approach (Math). Still exactly one defensible answer.";nd+=1
        for q,w in req.items(): u=L[q]['unit'];p=A.W(u)/'rewrite.json';e=r.read_json(p) if p.exists() else {};e[q]=(e[q]+' || ' if q in e and w not in e[q] else '')+w;r.write_json(p,e);units.add(u)
    print('critic',nfix,'difficulty',nd)
def withdraw(days):
    """drop open rewrite requests that are only about difficulty"""
    keep=[]
    for d in days:
        for b in A.units(d):
            R=A.rounds(b);u=R[-1]
            if (A.W(u)/'author-out.json').exists(): continue
            a=r.read_json(A.W(u)/'author-in.json');K=[]
            for q in a['questions']:
                if all(w.startswith('an independent reviewer rated') and '||' not in w for w in q['review_findings']):
                    v=[x for x in R[:-1] if q['qid'] in {z['qid'] for z in A.authored(x)}][-1];p=A.W(v)/'rewrite.json';e=r.read_json(p);e.pop(q['qid']);r.write_json(p,e)
                else: K.append(q)
            if K: a['questions']=K;r.write_json(A.W(u)/'author-in.json',a);keep.append(u)
            else: import shutil;shutil.rmtree(A.W(u))
    print(json.dumps(keep))
def send(days): print(json.dumps([n for d in days for u in A.units(d) if (n:=A.revise(u))]))
if __name__=='__main__': stage(sys.argv[2:]) if sys.argv[1]=='stage' else send(sys.argv[2:]) if sys.argv[1]=='send' else withdraw(sys.argv[2:]) if sys.argv[1]=='withdraw' else apply([x for x in sys.argv[2:] if x!='--no-difficulty'],'--no-difficulty' not in sys.argv)
