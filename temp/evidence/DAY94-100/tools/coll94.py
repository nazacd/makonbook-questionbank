"""coll.py : replacements of DAY94-100 against each other, the baseline and DAY63-93: shared 6-word runs and close math"""
import json,re,glob,os
from rapidfuzz import fuzz,process
cl=lambda s:re.sub(r'!\[[^]]*\]\([^)]*\)','',s or '')
N={};O={}
for l in open('baseline.jsonl'): x=json.loads(l);O[x['day']+'/'+x['qid']]=x
for d in range(63,94):
  for l in open(f'DAY{d}/questions.jsonl'): x=json.loads(l);O[f'DAY{d}/'+x['qid']]=x
for d in [x for x in range(94,101) if glob.glob(f'work/DAY{x}/state*.json')]:
  st=json.load(open(sorted(glob.glob(f'work/DAY{d}/state*.json'))[-1]))
  for l in open(f'work/DAY{d}/first.jsonl'):
    x=json.loads(l);q=x['qid'];k=f'DAY{d}/{q}'
    if q in st:
      x={**x,**st[q]}
      if 'invented' in st[q]['fix']['kinds'] and ('eplaced' in st[q]['fix']['note']): N[k]=x;continue
    O[k]=x
print(len(N),'new',len(O),'other')
f=lambda x:cl((x.get('passage') or '')+' '+x['stem'])
body=lambda x:re.sub(r'[^a-z0-9 ]',' ',f(x).lower().replace('while researching a topic a student has taken the following notes','').split('which choice')[0])
from collections import Counter,defaultdict
def g(x,n=7): w=body(x).split();return {tuple(w[i:i+n]) for i in range(len(w)-n+1)}
ix=defaultdict(list)
for k,x in {**O,**N}.items():
  for t in g(x): ix[t].append(k)
for k,x in N.items():
  if 'math' in k: continue
  c=Counter(o for t in g(x) if len(ix[t])<=25 for o in ix[t] if o!=k)
  for o,n in c.most_common(1):
    if n>=4 and not(o in N and o<k and n<4): print('RUN',k,o,n,'|',body(x)[:110],'|',body(({**O,**N})[o])[:110])
mk=[k for k in {**O,**N} if 'math' in k];A={**O,**N};mt=[re.sub(r'\s+','',f(A[k])) for k in mk]
for k,x in N.items():
  if 'math' not in k: continue
  for t,s,i in process.extract(re.sub(r'\s+','',f(x)),mt,scorer=fuzz.ratio,limit=3):
    if mk[i]!=k and s>78: print('MATH',k,mk[i],round(s),'|',f(x)[:150].replace('\n',' '),'|',f(A[mk[i]])[:150].replace('\n',' '));break
