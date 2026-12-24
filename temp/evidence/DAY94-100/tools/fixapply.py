"""fixapply.py DAY ROUND : apply round fixes to the current text and stage a fresh review of every changed item
in work/<DAY>r<ROUND>. Round 1 reads work/<DAY>/out/fix; later rounds read work/<DAY>/fix<ROUND>.json."""
import sys,json,shutil;sys.path.insert(0,'.')
from tools import review as r
from pathlib import Path
r.ROOT=Path('.').resolve();t,n=sys.argv[1],int(sys.argv[2]);w=r.work(t);rt=f'{t}r{n}';rw=r.work(rt)
if list((rw/'out').glob('*/*.json')) and '--again' not in sys.argv: raise SystemExit(f'{rt} already has review output')
first={x['qid']:x for x in map(json.loads,open(w/'first.jsonl'))}
sf=w/f'state{n-1}.json';state=json.load(open(sf)) if n>1 else {}
if n==1:
  fixes=r.require(t,'fix')['fix']
else:
  fixes={f['qid']:f for f in json.load(open(w/f'fix{n}.json'))}
redo=[];svgd=r.ROOT/'evidence'/t/'svg';svgd.mkdir(parents=True,exist_ok=True);(r.ROOT/'figures').mkdir(exist_ok=True)
for q,f in fixes.items():
  b=state.get(q) or {k:first[q][k] for k in('passage','stem','choices','key','accepted','figures','type')}
  b=json.loads(json.dumps(b))
  if n>1:
    e=r.v_fix(f,dict(b,explanation=b.get('explanation') or first[q]['explanation']['text']))
    if e: raise SystemExit(q+' '+str(e))
  ch=dict(f['changes']);figs=[]
  for g in f.get('figures') or []:
    png=r.render_svg(g['svg']);k=r.upload_key(png);(r.ROOT/'figures'/Path(k).name).write_bytes(png)
    (svgd/f"{q}-{g['name']}.svg").write_text(g['svg'],encoding='utf-8')
    figs.append(dict(key=k,kind=g['kind'],alt=g['alt']))
    for c,v in ch.items():
      if isinstance(v,str): ch[c]=v.replace(f"](new:{g['name']})",f"](r2:{k})")
  for c,v in ch.items():
    if c.startswith('choices.'): b['choices'][c[8:]]=v
    elif c=='accepted': b['accepted']=v;b['key']=v[0]
    else: b[c]=v
  if not b['key']: b['key']=json.load(open(w/'missing.json'))[q]['key'];print('planned key',q,b['key'])  # slot missing in the PDF: the writer was given this letter
  txt=' '.join(str(x) for x in [b['passage'],b['stem'],*(b['choices'] or {}).values()]);used=r.refs(txt)
  b['figures']=[g for g in b['figures']+figs if g['key'] in used]
  left=[g['key'] for g in b['figures'] if not g['key'].startswith('mb/')]
  if left: print('NOT REDRAWN',q,left)
  old=b.get('fix') or {}
  b['fix']=dict(kinds=sorted(set(old.get('kinds',[]))|set(f['kinds'])),note=(old.get('note','')+' '+f['note']).strip(),check=f['check'],confidence=f['confidence'],by='opus')
  b['type']=first[q]['type']
  state[q]=b
  if f['kinds'] or first[q]['verdict']!='key_correct': redo.append(q);b['changed']=n
json.dump(state,open(w/f'state{n}.json','w'),ensure_ascii=False,indent=1)
if rw.exists(): shutil.rmtree(rw)
order=[q['qid'] for q in r.manifest(t)['questions']];redo=[q for q in order if q in redo];m=r.manifest(t);batches={}
for sub,size in(('english',12),('math',12)):
  qs=[q for q in redo if q.startswith(sub)]
  for j in range(0,len(qs),size): batches[f'{sub}-{j//size+1}']=qs[j:j+size]
r.write_json(rw/'manifest.json',dict(m,questions=[x for x in m['questions'] if x['qid'] in redo],batches=batches))
for b,qs in batches.items():
  tr=[]
  for q in qs:
    x=state[q];s=r.source(t,q)
    s=dict(s,passage=None,question='',choices=None,images={f'figure{i+1}':dict(key=g['key'],path=str(r.ROOT/'figures'/Path(g['key']).name),orig=str(r.ROOT/'figures'/Path(g['key']).name),upscaled=False) for i,g in enumerate(x['figures'])},bank_key=x['key'],bank_accepted=x['accepted'] or [],bank_answer_raw=x['key'],source_flags=[],flags={})
    r.write_json(rw/'src'/(q+'.json'),s)
    tr.append(dict(qid=q,passage=x['passage'],stem=x['stem'],choices=x['choices'],figures=x['figures'],confidence='high',issues=[],notes='Corrected text of the fix step.'))
  r.write_json(r.batch_paths(rt,'transcribe',b)[1],tr)
import argparse
for s in('solve','explain'): r.cmd_stage(argparse.Namespace(test=rt,step=s))
print(rt,{b:len(q) for b,q in batches.items()},'unchanged kept',[q for q in fixes if q not in redo])
