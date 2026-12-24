"""dup94.py DAY : compares with the DAY1-62 baseline, DAY63-93, every new DAY already screened and the replaced originals (H:...). Uses DAY/questions.jsonl (first pass, with final keys) or work/prov. Prints AUTO duplicates and MID pairs to read."""
import json,re,sys,os,glob
from rapidfuzz import fuzz
sys.path[:0]=['.','evidence/DAY94-100/tools'];import parallel;from corpus import history
day=sys.argv[1];quiet='-q' in sys.argv
def load(p,d): return {f'{d}/'+r['qid']:r for r in map(json.loads,open(p))}
base={}
for l in open('baseline.jsonl'): r=json.loads(l);base[r['day']+'/'+r['qid']]=r
NEW=[f'DAY{d}' for d in range(94,101) if f'DAY{d}'!=day and os.path.exists(f'work/DAY{d}/dups.json')]
base.update({k:{**v,'key':v.get('key') or v.get('answer')} for k,v in history().items() if not k.startswith('H:'+day+'/')})
for d in [*range(63,94),*[int(x[3:]) for x in NEW]]:
    for p in(f'work/DAY{d}/first.jsonl',f'DAY{d}/questions.jsonl') if d>93 else (f'DAY{d}/questions.jsonl',):
        if os.path.exists(p): base.update(load(p,f'DAY{d}'));break
src=next(p for p in(f'work/{day}/first.jsonl',f'{day}/questions.jsonl',f'work/prov/{day}/questions.jsonl') if os.path.exists(p))
def cl(s): return re.sub(r'!\[[^]]*\]\([^)]*\)','',s or '')
def full(v): return cl((v.get('passage') or '')+' '+v['stem'])
def W(v): return re.findall(r'[a-z0-9]+',full(v).lower())
def tri(w): return {tuple(w[i:i+3]) for i in range(len(w)-2)}
from collections import Counter
cnt=Counter(t for v in base.values() for t in tri(W(v)));common={t for t,c in cnt.items() if c>40}
T={k:tri(W(v))-common for k,v in base.items()}
nums=lambda v:sorted(re.findall(r'\d+(?:\.\d+)?',re.sub(r'(?<=\d)[,{}]+(?=\d)','',full(v))))
def nn(s): return re.sub(r'[^a-z0-9./+\-=^]','',str(s).lower().replace('\\frac','').replace('\\le ','≤').replace('\\leq','≤'))
def A(v): k=v.get('key');return (v.get('choices') or {}).get(k,str(k)) if k else ''
def C(v): return '|'.join(sorted(nn(c) for c in (v.get('choices') or {}).values()))
auto={};mid=[]
for q in map(json.loads,open(src)):
    sub=q['qid'].split('-')[0];t=tri(W(q))-common;c=[]
    for k,b in base.items():
        if k.split('/')[1].split('-')[0]!=sub: continue
        u=T[k]
        if sub=='english':
            j=2*len(t&u)/max(1,len(t)+len(u))
            if j<.3: continue
        else:
            j=fuzz.ratio(nn(full(q)),nn(full(b)))/100
            if j<.8 or nums(q)!=nums(b): continue
        an=fuzz.ratio(nn(A(q)),nn(A(b)));ch=fuzz.ratio(C(q),C(b));st=fuzz.ratio(q['stem'],b['stem'])
        c.append((j*50+an*.3+ch*.2+(0 if st>85 or sub=='math' else -20),round(j,2),round(an),round(ch),round(st),k))
    if not c: continue
    s,j,an,ch,st,k=max(c)
    ok=(j>=.6 and an>=88 and ch>=80 and st>=85) if sub=='english' else (an>=95 and ch>=90 and j>=.9)
    if ok: auto[q['qid']]=k;print('AUTO',q['qid'],k,j,an,ch,'|',A(q)[:70],'|',A(base[k])[:70])
    else: mid.append((q,k,j,an,ch,st))
json.dump(auto,open(f'work/{day}/auto.json','w'))
for q,k,j,an,ch,st in mid:
    if quiet or (sub:=q['qid'].split('-')[0])=='english' and j<.45 and an<88: continue
    b=base[k];print('\nMID',q['qid'],k,j,an,ch,st)
    for v in(q,b): print('  -',(full(v)[:430]).replace('\n',' '),'||',' / '.join(f'{x}' [:60]for x in (v.get('choices') or {}).values()),'=>',str(A(v))[:60])
