"""mkdups94.py DAY [-drop qid ...] qid=PRIOR/qid ... : dups.json from auto.json plus read-and-confirmed pairs, with a factual reason."""
import json,sys,re,os;sys.path[:0]=['.','evidence/DAY94-100/tools'];from corpus import history
from rapidfuzz import fuzz
day=sys.argv[1];a=sys.argv[2:];drop=[x[1:] for x in a if x.startswith('-')]
pairs=json.load(open(f'work/{day}/auto.json'));pairs.update(x.split('=') for x in a if '=' in x)
for d in drop: pairs.pop(d,None)
base={}
for l in open('baseline.jsonl'): r=json.loads(l);base[r['day']+'/'+r['qid']]=r
base.update({k:{**v,'key':v.get('key') or v.get('answer')} for k,v in history().items() if not k.startswith('H:'+day+'/')})
for d in [*range(63,94),*[x for x in range(94,101) if f'DAY{x}'!=day]]:
  p=f'DAY{d}/questions.jsonl' if d<94 else f'work/DAY{d}/first.jsonl'
  if os.path.exists(p):
    for l in open(p): r=json.loads(l);base[f'DAY{d}/'+r['qid']]=r
for l in open(f'work/{day}/first.jsonl' if os.path.exists(f'work/{day}/first.jsonl') else f'{day}/questions.jsonl'): r=json.loads(l);base[f'{day}/'+r['qid']]=r
ch={}
for d in range(63,101):
  p=f'work/DAY{d}/dups.json' if d>93 else f'evidence/DAY{d}/duplicates.json'
  if f'DAY{d}'!=day and os.path.exists(p):
    for q,v in json.load(open(p)).items(): ch[(f'DAY{d}/{q}' if d>93 else f'H:DAY{d}/{q}')]=v['prior'] if isinstance(v,dict) else v
for q in pairs:
  while pairs[q] in ch: pairs[q]=ch[pairs[q]]
src=f'work/{day}/first.jsonl' if os.path.exists(f'work/{day}/first.jsonl') else f'{day}/questions.jsonl'
R={r['qid']:r for r in map(json.loads,open(src))}
n=lambda s:re.sub(r'[^a-z0-9]','',re.sub(r'!\[[^]]*\]\([^)]*\)','',(s or '').lower()))
t=lambda v:n((v.get('passage') or '')+v['stem']);out={}
for q,k in sorted(pairs.items()):
  v,b=R[q],base[k];s=fuzz.ratio(t(v),t(b));c=fuzz.ratio('|'.join(sorted(n(x) for x in (v.get('choices') or {}).values())),'|'.join(sorted(n(x) for x in (b.get('choices') or {}).values()))) if v.get('choices') else None
  A=(v.get('choices') or {}).get(v['key'],v['key'])
  how='Identical text and question' if s>=99 else 'Same text and question with damaged or reworded characters' if s>=95 else 'Near-copy: same sentence frame, task and logic, only names, dates or examples swapped'
  B=(b.get('choices') or {}).get(b.get('key'),b.get('key'));same=fuzz.ratio(n(str(A)),n(str(B)))>=90
  N=lambda x:sorted(re.findall(r'\d+(?:\.\d+)?',re.sub(r'!\[[^]]*\]\([^)]*\)','',re.sub(r'(?<=\d)[,{}]+(?=\d)','',(x.get('passage') or '')+x['stem']))))
  if q.startswith('math'): how=('Identical problem with the same numbers' if s>=95 else 'Same problem and numbers, reworded or differently typeset') if N(v)==N(b) and (same or not v.get('choices')) else 'Same problem template with other numbers'
  if k.startswith(day+'/'): how+='; both stand in this test, so the later one was replaced to keep the test free of repeats'
  ch='' if c is None else '; same answer choices' if c>=99 else '; near-identical answer choices' if c>=80 else '; other or partly different choices'
  ans='same correct answer' if same else 'the correct answer is worded or valued differently: here'
  out[q]={'prior':k,'reason':f'{how}{ch}; {ans} ({re.sub(chr(10)," ",str(A))[:70]}). Text match {s:.0f}%.'}
json.dump(out,open(f'work/{day}/dups.json','w'),ensure_ascii=False,indent=0);print(len(out),[k for k in out])
