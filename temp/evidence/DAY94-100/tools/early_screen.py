"""early_screen.py SRC... : rough duplicate estimate of a whole PDF from its OCR text, before any transcription. Not a duplicate decision."""
import sys,json,re
sys.path.insert(0,'evidence/DAY94-100/tools');from corpus import *
from collections import Counter,defaultdict
C=current();C.update(history())
def tri(s): w=s.replace(' ','');return {w[i:i+9] for i in range(0,len(w)-8)}
T={k:tri(norm(v)) for k,v in C.items()};df=Counter(g for t in T.values() for g in t);bad={g for g,c in df.items() if c>60}
idx=defaultdict(list)
for k,t in T.items():
  T[k]=t-bad
  for g in T[k]: idx[g].append(k)
for s in sys.argv[1:]:
  O=json.load(open(f'work/pages/{s}.ocr.json'));pages={}
  for n,x in O.items(): pages[n]=tri(' '.join(re.findall('[a-z0-9]+',' '.join(y[2] for y in x).lower())))-bad
  hit=Counter();out=[]
  for n,t in pages.items():
    c=Counter(k for g in t for k in idx.get(g,()));b=sorted(((v/max(12,len(T[k])),k) for k,v in c.most_common(30)),reverse=True)[:1]
    sc,k=b[0] if b else (0,'-');out.append((n,round(sc,2),k));hit['strong' if sc>=.6 else 'some' if sc>=.4 else 'no']+=1
  print(s,dict(hit));print('  '+' '.join(f'{n}:{sc}:{k}' for n,sc,k in out if sc>=.4))
  print('   days',Counter(k.replace('H:','').split('/')[0] for n,sc,k in out if sc>=.6).most_common(8))
