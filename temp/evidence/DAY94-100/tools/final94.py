"""final94.py : last cross-check. Compares the FINAL text of all seven DAYs with each other, DAY1-93 and the replaced originals,
checks counts, colours and figures, and that no path outside this task changed since the base commit."""
import json,re,sys,os,subprocess
from collections import Counter,defaultdict
from pathlib import Path
from rapidfuzz import fuzz
sys.path[:0]=['.','evidence/DAY94-100/tools'];from corpus import current,history
BASE='ade92db038f041aaadeaa3e8d3336a626e663047';DAYS=[f'DAY{d}' for d in range(94,101)];bad=0
READ={('DAY98/math-m1-16','DAY49/math-m2-09'):'read, not a duplicate: 4x^2-5x-5=0 against 4x^2+5x-5=0, other answer'}
C=current();H=history();B={**C,**{k:{**v,'key':v.get('key') or v.get('answer')} for k,v in H.items()}}
print('corpus',len(C),'live questions,',len(H),'replaced originals')
cl=lambda s:re.sub(r'!\[[^]]*\]\([^)]*\)','',s or '')
full=lambda v:cl((v.get('passage') or '')+' '+(v.get('stem') or v.get('question') or ''))
W=lambda v:re.findall(r'[a-z0-9]+',full(v).lower());tri=lambda w:{tuple(w[i:i+3]) for i in range(len(w)-2)}
cnt=Counter(t for v in B.values() for t in tri(W(v)));common={t for t,c in cnt.items() if c>40}
T={k:tri(W(v))-common for k,v in B.items()};ix=defaultdict(set)
for k,t in T.items():
  for x in t: ix[x].add(k)
nums=lambda v:sorted(re.findall(r'\d+(?:\.\d+)?',re.sub(r'(?<=\d)[,{}]+(?=\d)','',full(v))))
nn=lambda s:re.sub(r'[^a-z0-9./+\-=^]','',str(s).lower())
def ch(v):
  c=v.get('choices') or {};return c if isinstance(c,dict) else dict(zip('ABCD',c))
def A(v): k=v.get('key');return ch(v).get(k,str(k)) if k else ''
CH=lambda v:'|'.join(sorted(nn(c) for c in ch(v).values()))
fullm={k:nn(full(v)) for k,v in B.items() if '/math' in k}
hit=0
for k in C:
  d,q=k.split('/')
  if d not in DAYS: continue
  v=C[k];own=k,'H:'+k
  if 'english' in q:
    c=Counter(o for t in T[k] for o in ix[t] if o not in own and 'english' in o)
    r=[(2*n/max(1,len(T[k])+len(T[o])),o) for o,n in c.most_common(5)]
  else: r=sorted(((fuzz.ratio(fullm[k],m)/100,o) for o,m in fullm.items() if o not in own and nums(B[o])==nums(v)),reverse=True)[:3]
  for j,o in r:
    b=B[o];an=fuzz.ratio(nn(A(v)),nn(A(b)));cc=fuzz.ratio(CH(v),CH(b));st=fuzz.ratio(v['stem'],b.get('stem') or b.get('question') or '')
    dup=(j>=.6 and an>=88 and cc>=80 and st>=85) if 'english' in q else (an>=95 and cc>=90 and j>=.9)
    near=(j>=.75 and (an>=85 or cc>=85)) if 'english' in q else j>=.85
    twin=o[2:].split('/')[0] in DAYS if o.startswith('H:') else False   # the copy in the other new DAY was the one replaced
    if dup or near: why=READ.get((k,o));hit+=dup and not twin and not why;print((why or ('kept, its twin was replaced' if twin else 'DUPLICATE')) if dup else 'near',k,o,round(j,2),round(an),round(cc),round(st),'|',nn(A(v))[:40],'|',nn(A(b))[:40]);break
print('confirmed-rule duplicates in final texts:',hit);bad+=bool(hit)
tot=Counter()
for d in DAYS:
  R=[json.loads(l) for l in open(f'{d}/questions.jsonl')];s=Counter(x['qid'][:-3] for x in R);risk=Counter(x['risk'] for x in R)
  ok=s==Counter({'english-m1':27,'english-m2':27,'math-m1':22,'math-m2':22}) and len({x['qid'] for x in R})==98 and not risk['red'];f=[g['key'] for x in R for g in x['figures']]
  miss=[g for g in f if not (Path('figures')/Path(g).name).exists() or not g.startswith('mb/')];c=subprocess.run([sys.executable,'tools/review.py','check',d],capture_output=True,text=True)
  ok=ok and not miss and c.returncode==0;bad+=not ok;tot.update(risk);tot['n']+=len(R);tot['fig']+=len(f);print(d,len(R),dict(risk),'figures',len(f),'missing',miss,'check exit',c.returncode,'OK' if ok else 'FAIL')
print('total',dict(tot));bad+=tot['n']!=686
P=subprocess.run(['git','diff','--name-status',BASE,'--',':/'],capture_output=True,text=True).stdout.split('\n')
odd=[l for l in P if l and not re.search(r'\ttemp/(DAY(9[4-9]|100)|evidence/DAY(9[4-9]|100|94-100))/',l) and not re.match(r'A\ttemp/figures/',l)]
print('changed outside this task:',odd or 'none');bad+=bool(odd)
print('FINAL','OK' if not bad else 'FAIL')
