"""corpus.py : the deduplication corpus and the separate history index.
current = every item that is live now: DAY1-62 baseline, DAY63-93 and each finished DAY94-100.
history = source items that an earlier DAY removed (confirmed duplicates, unusable or replaced originals) or rewrote; they are not live, but recognise recycled material."""
import json,re,os
def norm(v): return ' '.join(re.findall(r'[a-z0-9]+',re.sub(r'!\[[^]]*\]\([^)]*\)','',((v.get('passage') or '')+' '+(v.get('stem') or v.get('question') or ''))).lower()))
def rows(p): return [json.loads(l) for l in open(p,encoding='utf-8')]
def current(upto=100):
  B={}
  for r in rows('baseline.jsonl'): B[r['day']+'/'+r['qid']]=r
  for d in range(63,upto+1):
    p=f'DAY{d}/questions.jsonl'
    if os.path.exists(p):
      for r in rows(p): B[f'DAY{d}/'+r['qid']]=r
  return B
def history(upto=100):
  from rapidfuzz import fuzz
  cur=current(upto);H={}
  for d in range(63,upto+1):
    p=f'DAY{d}/original.jsonl'
    if not os.path.exists(p): continue
    for r in rows(p):
      k=f"DAY{d}/{r['qid']}";a=norm(r);b=norm(cur[k]) if k in cur else ''
      if a and fuzz.ratio(a,b)<80: H['H:'+k]=dict(r,qid=r['qid'],stem=r.get('question') or r.get('stem') or '')
  return H
if __name__=='__main__':
  c=current();h=history();from collections import Counter
  print('current',len(c),'days',len({k.split('/')[0] for k in c}),'history',len(h));print(dict(Counter(k.split('/')[0][2:] for k in h)))
