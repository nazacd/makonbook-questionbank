"""stage_full.py : stage a fresh blind solve of the final text of all 98 questions of each DAY in work/<DAY>r9 (batches as in the first review)."""
import sys,json,argparse;sys.path.insert(0,'.')
from tools import review as r
from pathlib import Path
r.ROOT=Path('.').resolve()
for d in range(94,101):
  t=f'DAY{d}';rt=t+'r9';rw=r.work(rt);w=r.work(t)
  if list((rw/'out').glob('solve*/*.json')): raise SystemExit(rt+' already solved')
  n=max(int(p.stem[5:]) for p in w.glob('state*.json'));st=json.load(open(w/f'state{n}.json'));m=r.manifest(t)
  F={x['qid']:x for x in map(json.loads,open(f'{t}/questions.jsonl'))}
  for q in F: F[q]={**F[q],**{k:v for k,v in st.get(q,{}).items() if k in('passage','stem','choices','key','accepted','figures')}}
  r.write_json(rw/'manifest.json',m)
  for b,qs in m['batches'].items():
    tr=[]
    for q in qs:
      x=F[q];s=r.source(t,q);r.write_json(rw/'src'/(q+'.json'),dict(s,passage=None,question='',choices=None,images={f'figure{i+1}':dict(key=g['key'],path=str(r.ROOT/'figures'/Path(g['key']).name),orig=str(r.ROOT/'figures'/Path(g['key']).name),upscaled=False) for i,g in enumerate(x['figures'])},bank_key=x['key'],bank_accepted=x['accepted'] or [],bank_answer_raw=x['key'],source_flags=[],flags={}))
      tr.append(dict(qid=q,passage=x['passage'],stem=x['stem'],choices=x['choices'],figures=x['figures'],confidence='high',issues=[],notes=''))
    r.write_json(r.batch_paths(rt,'transcribe',b)[1],tr)
  r.cmd_stage(argparse.Namespace(test=rt,step='solve'))
