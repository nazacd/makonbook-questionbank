"""Driver for the original (non-PDF) tests DAY63-DAY70. Run from temp/. Shared scripts stay unchanged.
blueprint | lint FILE | prep T | merge-recheck T | finalize T"""
import sys,json,re,random,shutil,csv
from pathlib import Path
from collections import Counter
base=Path(__file__).resolve().parents[2];sys.path.insert(0,str(base))
from tools import review as r
r.ROOT=base
r.MODELS['transcribe']='opus'   # the author; nothing is transcribed
SRC='original'
RW1=['w e','w e','w m','w m','w h','p e','p m','x m','c e','c m','et m','eq e','eq m','et h','i m','i h','b e','f e','b m','f m','b m','f h','t e','t m','t m','s e','s m']
RW2=['w m','w m','w h','w h','w h','p m','p h','x h','c m','c h','et m','et h','eq m','eq h','i m','i h','i h','b m','f m','b h','f h','b h','f m','t m','t h','s m','s h']
SK=dict(w='Words in Context',p='Text Structure and Purpose',x='Cross-Text Connections',c='Central Ideas and Details',et='Command of Evidence (Textual)',eq='Command of Evidence (Quantitative)',i='Inferences',b='Boundaries',f='Form, Structure, and Sense',t='Transitions',s='Rhetorical Synthesis')
M1=['PC e','L1 e','LF e','EE e','RR e','AN e','LF m g','S2 e','NF e','OV e','NE m g','L2 m','AV m','NF m','LI m','PR m','RT m g','EE m','L2 m g','CI m','S2 h','NE h g']
M2=['LF m','EE m','PC m','NE m','S2 m','TV m','L1 m g','NF m','AV m g','LI m','AN h','OV h','NE h','NF h g','L2 h','IS m','RT h','EE h g','S2 h g','CI h','NF h','NE h g']
MS=dict(PC='Percentages',L1='Linear equations in one variable',LF='Linear functions',EE='Equivalent expressions',RR='Ratios, rates, proportional relationships, and units',AN='Lines, angles, and triangles',S2='Systems of two linear equations in two variables',NF='Nonlinear functions',OV='One-variable data: distributions and measures of center and spread',NE='Nonlinear equations in one variable and systems of equations in two variables',L2='Linear equations in two variables',AV='Area and volume',LI='Linear inequalities in one or two variables',PR='Probability and conditional probability',RT='Right triangles and trigonometry',CI='Circles',TV='Two-variable data: models and scatterplots',IS='Inference from sample statistics and margin of error')
V=dict(
PC=['percent decrease then find the original','percent of a percent','percent change between two table values','successive percent changes','what percent greater','mixture percentage','percent of a subgroup','find whole from a part'],
L1=['solve with parentheses','word problem to equation','number of solutions with a constant','value of a related expression','fractions in the equation','consecutive integers','infinitely many solutions constant','break-even'],
LF=['interpret the slope','find f(a) from two points','interpret the intercept','table to equation','fixed fee plus rate','translate the graph','unit conversion inside a linear model','intercept from slope and point','write equation from a graph','inverse input question'],
EE=['factor a difference of squares','combine like terms','rational exponents','factor by grouping','add rational expressions','match coefficients to find a constant','expand product of binomials','complete the square form','simplify a rational expression','find a factor of a polynomial'],
RR=['unit rate','density','two-step unit conversion','scale drawing','recipe ratio','square unit conversion','constant of proportionality','speed'],
AN=['triangle angle sum','parallel lines with transversal','similar triangles side','exterior angle','isosceles triangle','vertical and supplementary angles','congruence criteria','triangle inequality','similar triangle ratio with angle measures','parallel segment inside a triangle'],
S2=['solve by elimination, ask x+y','word problem two items','no solution constant','read solution from graph','mixture problem','infinitely many solutions','ask for a combination like 3x-2y','substitution','two pricing plans equal','system with parameters'],
NF=['exponential growth model','vertex and maximum height','zeros of a polynomial','evaluate a quadratic','interpret exponential constant','quadratic from graph','exponential with changed time unit','transformed function minimum','polynomial graph intercepts','rational function value','exponential from a table','radical function'],
OV=['mean of combined groups','median vs mean with outlier','compare standard deviations from dot plots','effect of adding a value','median from a frequency table','range change','box plot comparison','missing value given mean'],
NE=['factorable quadratic','discriminant one solution','line and parabola intersection','radical equation extraneous','rational equation','absolute value equation','sum or product of roots','no real solution constant','quadratic formula radical form','literal equation rearrangement','quadratic word problem','system with a circle or hyperbola'],
L2=['slope of perpendicular line','x-intercept','equation of a parallel line','interpret coefficient in ax+by=c','graph match','line through two points','y-intercept with a constant','change in y for change in x','slope from a table with constants','standard form context'],
AV=['cylinder volume','surface area of a prism','scale factor on area','cone volume','composite area','sphere in terms of pi','volume scale factor','triangular prism','pyramid volume','missing dimension'],
LI=['budget inequality','system region point test','minimum integer solution','graph shading match','compound inequality','at least/at most system','maximum from a rate','inequality from a table'],
PR=['two-way table conditional','complement','two-way table find missing count','probability from percentages','geometric region','simple probability','conditional from words','relative frequency'],
RT=['sine and cosine of complementary angles','Pythagorean theorem in context','tangent to find side','30-60-90','45-45-90 perimeter','similar right triangles share trig ratio','height by altitude','radian special angle'],
CI=['arc length','circle equation by completing the square','sector area','central vs inscribed angle','tangent line perpendicular radius','radian conversion with arc','point on, inside or outside a circle','diameter endpoints to equation'],
TV=['line of best fit prediction','interpret slope of best fit','residual at a point','choose a model type','best-fit equation from scatterplot','actual vs predicted difference','count of points above the line','average rate from scatter'],
IS=['estimate a population from a sample proportion','margin of error interval','sampling generalization limit','effect of sample size','random assignment and causation','estimate total with margin','which population can be generalized','plausible value'])
F=['marine biology','urban planning history','textile arts','volcanology','music theory and jazz','Ottoman or Central Asian architecture','behavioral economics','botany and pollination','printing and typography','polar exploration','linguistics','astronomy of exoplanets','museum curation','sports science','ancient trade routes','food chemistry','bird migration','theater design','glaciology','women in engineering','photography history','soil science','folk tales and oral tradition','robotics','river ecology','ceramics','civil rights history','insect behavior','cartography','sleep research','African literature','paleontology','bridge construction','sculpture','atmospheric science','game theory','Pacific navigation','fungi and forests','film editing','agricultural history','neuroscience of memory','mosaics and stained glass','desert ecology','history of mathematics','labor history','coral reefs','children\'s literature','renewable energy','dance','archaeology of the Andes','materials science','immigration history','seed banks','acoustics','geomorphology','poetry','public health','clockmaking','bat echolocation','South Asian painting','wetlands','radio history','library science','comets and meteorites']
def blueprint():
 rnd=random.Random(6370);cnt=Counter();fig=Counter()
 fs=F[:];rnd.shuffle(fs);p=0
 for d in range(63,71):
  bp=base/'work'/f'DAY{d}'/'blueprint'
  for sub,m,L in [('english',1,RW1),('english',2,RW2),('math',1,M1),('math',2,M2)]:
   sec=[]
   mc=[i for i,x in enumerate(L) if not x.endswith(' g')]
   ks=(list('ABCD')*8)[:len(mc)];
   while True:
    rnd.shuffle(ks)
    if all(len(set(ks[i:i+3]))>1 for i in range(len(ks)-2)):break
   kd=dict(zip(mc,ks))
   figs=set() if sub=='english' else set()
   for i,x in enumerate(L):
    a=x.split();s=dict(qid=f'{sub}-m{m}-{i+1:02}',type='grid_in' if x.endswith(' g') else 'mcq',skill=(SK if sub=='english' else MS)[a[0]],difficulty=dict(e='easy',m='medium',h='hard')[a[1]],key_target=kd.get(i))
    if sub=='math':
     s['brief']=V[a[0]][cnt[a[0]]%len(V[a[0]])];cnt[a[0]]+=1
     if re.search('graph|dot plot|box plot|scatter|figure|region|composite|parallel lines|inscribed|altitude|inside a triangle|best fit',s['brief']):s['figure']=True
    elif a[0]=='eq':s['figure']=(i==12);s['brief']='chart' if i==12 else 'pipe table'
    elif a[0] in 'pc' and i in (6,9):s['brief']='literary passage'
    sec.append(s)
   out=dict(day=f'DAY{d}',slots=sec)
   if sub=='english':
    out['fields']=[fs[(p+j)%len(fs)] for j in range(16)];p+=16
   r.write_json(bp/f'{sub}-m{m}.json',out)
def lint(p):
 E=[];its=r.read_json(Path(p));b=r.read_json(Path(p).parent.parent/'blueprint'/Path(p).name)
 if [x['qid'] for x in its]!=[s['qid'] for s in b['slots']]:E.append('slots/order differ from blueprint')
 longest=0;n=0
 for x,s in zip(its,b['slots']):
  q=x['qid'];names={f'new/{f["name"]}' for f in x.get('figures',[])}
  for k in('type','skill','difficulty'):
   if x.get(k)!=s[k]:E.append(f'{q}: {k} differs from blueprint')
  if s.get('figure') and not names:E.append(q+': figure expected (if the brief truly needs none, draw a useful one)')
  if (x['passage'] is None)!=q.startswith('math'):E.append(q+': passage null only for math')
  T={'stem':x['stem']}
  if x['passage']:T['passage']=x['passage']
  if x['type']=='mcq':
   if set(x['choices'])!=set('ABCD'):E.append(q+': choices');continue
   T.update({'choice '+k:v for k,v in x['choices'].items()})
   if len({v.strip().lower() for v in x['choices'].values()})<4:E.append(q+': duplicate choices')
   if x['key']!=s['key_target']:E.append(f'{q}: key {x["key"]} but target {s["key_target"]}')
   if q[0]=='e':
    n+=1;ls={k:len(v) for k,v in x['choices'].items()};longest+=ls[x['key']]==max(ls.values()) and ls[x['key']]>12
  else:
   if x['choices'] is not None:E.append(q+': choices must be null')
   a=x.get('accepted') or []
   if not a or any(r.parse_num(v) is None or len(str(v).lstrip('-'))>5 for v in a) or x['key']!=a[0]:E.append(q+': accepted/key')
  used=set()
  for w,t in T.items():
   if not isinstance(t,str) or not t.strip():E.append(f'{q} {w}: empty');continue
   if '$' in t and q[0]=='m' and re.search(r'\$[^0-9]',t):E.append(f'{q} {w}: $ math')
   t=t.replace('](new:','](r2:new/');E+=[f'{q}: {e}' for e in r.content_errors(t,w,names)];used|=r.refs(t)
  if names-used:E.append(q+': figure not placed')
  for f in x.get('figures',[]):
   if f.get('kind') not in r.FIGURE_KINDS or not f.get('alt'):E.append(q+': figure kind/alt')
   E+=[q+': '+e for e in r.svg_errors(f.get('svg'))]
   if not r.svg_errors(f.get('svg')):r.render_svg(f['svg'])
 if n and longest>n*.45:E.append(f'key is the longest choice in {longest}/{n} items: shorten some')
 print('\n'.join(E) or 'lint ok');return E
def items(T):
 return [x for s in('english-m1','english-m2','math-m1','math-m2') for x in r.read_json(base/'work'/T/'authored'/(s+'.json'))]
def prep(T,only=None,to=None):
 """Render figures, write src + 'transcribe' outputs (= the authored text), stage solve and explain."""
 to=to or T;w=r.work(to);qs=[];bt={};out={}
 for n,x in enumerate(items(T),1):
  q=x['qid']
  if only and q not in only:continue
  figs=[];imgs={};mp={}
  for i,f in enumerate(x.get('figures',[])):
   png=r.render_svg(f['svg']);k=r.upload_key(png);p=base/'figures'/Path(k).name;p.parent.mkdir(exist_ok=True);p.write_bytes(png)
   sv=base/'evidence'/T/'svg'/f'{q}-{f["name"]}.svg';sv.parent.mkdir(parents=True,exist_ok=True);sv.write_text(f['svg'])
   figs.append(dict(key=k,kind=f['kind'],alt=f['alt']));imgs[f'fig{i}']=dict(key=k,path=str(p),orig=str(p));mp[f['name']]=k
  def sub(t):
   for a,k in mp.items():t=t.replace(f'](new:{a})',f'](r2:{k})')
   return t
  sb,m,num=q.split('-');mo='module_'+m[1]
  v=dict(qid=q,subject=sb,module=mo,number=int(num),csv_id=900000000+int(T[3:])*1000+n,type=x['type'])
  b=f'{sb}-{m}' if not only else 'recheck';qs.append(v);bt.setdefault(b,[]).append(q)
  ch={k:sub(c) for k,c in x['choices'].items()} if x['choices'] else None
  r.write_json(w/'src'/(q+'.json'),dict(**v,test_id=T,passage=x['passage'] and sub(x['passage']),question=sub(x['stem']),choices=ch,images=imgs,explanation_images={},bank_key=x['key'],bank_accepted=x['accepted'] if x['type']=='grid_in' else [],bank_answer_raw=x['key'],bank_explanation=None,domain_hint=None,skill_hint=x['skill'],flags={},source_flags=[]))
  out.setdefault(b,[]).append(dict(qid=q,passage=x['passage'] and sub(x['passage']),stem=sub(x['stem']),choices=ch,figures=figs,confidence='high',issues=[],notes='Original item written for this test; not transcribed from any source.'))
 r.write_json(w/'manifest.json',dict(test=to,test_ids=[T],models=r.MODELS,counts=dict(Counter(q['subject'] for q in qs)),questions=qs,batches=bt))
 for b,o in out.items():r.write_json(w/'out'/'transcribe'/f'{b}.json',o)
 import argparse
 for s in('solve','explain'):r.cmd_stage(argparse.Namespace(test=to,step=s))
def fixes(T):
 """After `fix` agents: apply their changes to the authored items and stage only changed items for a fresh recheck."""
 ch={}
 its={s:r.read_json(base/'work'/T/'authored'/(s+'.json')) for s in('english-m1','english-m2','math-m1','math-m2')}
 fx,errs,_=r.load_step(T,'fix')
 if errs:sys.exit('\n'.join(errs))
 store=base/'work'/T/'fixlog.json';log=r.read_json(store) if store.exists() else {}
 for s,L in its.items():
  for x in L:
   f=fx.get(x['qid'])
   if not f:continue
   log.setdefault(x['qid'],[]).append({k:v for k,v in f.items() if k!='figures'})
   c={k:v for k,v in f['changes'].items() if k!='explanation'}
   if not c and not f.get('figures'):continue
   back={r.upload_key(r.render_svg(g['svg'])):g['name'] for g in x.get('figures',[])}
   def un(t):
    for k,nm in back.items():t=t.replace(f'](r2:{k})',f'](new:{nm})')
    return t
   for k,v in c.items():
    if k.startswith('choices.'):x['choices'][k[8:]]=un(v)
    elif k=='accepted':x['accepted']=v;x['key']=v[0]
    else:x[k]=un(v) if isinstance(v,str) else v
   txt=json.dumps([x['passage'],x['stem'],x['choices']])
   new={g['name']:g for g in x.get('figures',[])};new.update({g['name']:g for g in f.get('figures') or []})
   x['figures']=[g for n,g in new.items() if f'(new:{n})' in txt];ch[x['qid']]=1
 fr=base/'evidence'/T/'first-review';
 if not fr.exists():
  fr.mkdir(parents=True);shutil.copy(base/T/'questions.jsonl',fr/'questions.jsonl');shutil.copy(base/T/'original.jsonl',fr/'original.jsonl')
 for s,L in its.items():r.write_json(base/'work'/T/'authored'/(s+'.json'),L)
 r.write_json(store,log)
 print('changed:',list(ch))
 rc=base/'work'/(T+'R');shutil.rmtree(rc,ignore_errors=True)
 if ch:prep(T,set(ch),T+'R')
def revise(T,f):
 """Coordinator edits to drafts. FILE: {qid:{changes:{field:value,...,figures?,topic?},note,check,confidence}}. Old text goes to revisions.json."""
 ed=r.read_json(Path(f));w=base/'work'/T;ev=base/'evidence'/T/'revisions.json';old=r.read_json(ev) if ev.exists() else {}
 store=w/'fixlog.json';log=r.read_json(store) if store.exists() else {}
 for s in('english-m1','english-m2','math-m1','math-m2'):
  p=w/'authored'/(s+'.json');L=r.read_json(p)
  for x in L:
   if x['qid'] not in ed:continue
   e=ed[x['qid']];old.setdefault(x['qid'],[]).append(dict(reason=e['note'],before={k:v for k,v in x.items()}))
   log.setdefault(x['qid'],[]).append(dict(kinds=['corrected'],changes={k:v for k,v in e['changes'].items() if k!='figures'},needs_person=None,note=e['note'],check=e['check'],confidence=e.get('confidence','high')))
   for k,v in e['changes'].items():
    if k.startswith('choices.'):x['choices'][k[8:]]=v
    elif k=='accepted':x['accepted']=v;x['key']=v[0]
    else:x[k]=v
  r.write_json(p,L);lint(p)
 r.write_json(store,log);r.write_json(ev,old)
 if (w/'out'/'solve_a').exists() and any((w/'out'/'solve_a').iterdir()):
  shutil.rmtree(base/'work'/(T+'R'),ignore_errors=True);prep(T,set(ed),T+'R')
 else:prep(T)
def mergerecheck(T):
 """Put the recheck outputs in place of the old ones, then adjudicate/finish run again on the full test."""
 got=r.require(T+'R','transcribe','solve_a','solve_b','explain')
 m=r.manifest(T)
 for q in got['transcribe']:shutil.copy(base/'work'/(T+'R')/'src'/(q+'.json'),base/'work'/T/'src'/(q+'.json'))
 for st,rec in got.items():
  for b in m['batches']:
   p=r.batch_paths(T,st,b)[1];r.write_json(p,[rec.get(x['qid'],x) for x in r.read_json(p)])
def finalize(T):
 """Fix records for yellow and figure items, original.jsonl, audit.csv, evidence."""
 recs=r.records_of(T);w=base/'work'/T;log=r.read_json(w/'fixlog.json') if (w/'fixlog.json').exists() else {}
 last,e,_=r.load_step(T,'fix') if (w/'fix.json').exists() else ({},[],0)
 fc=base/'evidence'/T/'figure-checks.json';fc=r.read_json(fc) if fc.exists() else {}
 for x in recs:
  q=x['qid'];x['source']['images']={}
  if x['risk']=='green' and not x['figures']:x.pop('fix',None);continue
  f=last.get(q) or (log.get(q) or [None])[-1]
  if x['risk']!='green':
   if not f:sys.exit(q+' yellow without a fix review')
   note,chk,conf=f['note'],f['check'],f['confidence']
  else:
   if not fc.get(q):sys.exit(q+' has a figure but no figure check')
   note,chk,conf='Original figure drawn for this item; no change needed.',fc[q],'high'
  if x['figures'] and fc.get(q) and fc[q] not in chk:chk+=' Figure: '+fc[q]
  x['fix']=dict(kinds=['redrawn'] if x['figures'] else [],changes={},figures=x['figures'],needs_person=None,note=note,check=chk,confidence=conf,by='opus')
 r.write_records(T,recs)
 od=base/T
 (od/'report.md').write_text(f'# {T}: original practice test\n\nEvery item was written from scratch by AI to the public SAT format and skill list. No item was extracted or adapted from the PDFs in `pdfs/`. All keys are AI-derived and checked by two blind solves; there is no partner key.\n\n'+r.report(T,r.manifest(T),recs).split('\n## Fixes\n')[0].rstrip()+'\n\n'+r.fix_report(recs))
 (od/'preview.html').write_text(r.preview(T,recs))
 fr=base/'evidence'/T/'first-review'/'questions.jsonl'
 first={json.loads(l)['qid']:json.loads(l) for l in fr.open()} if fr.exists() else {}
 rv=base/'evidence'/T/'revisions.json'
 if rv.exists():
  for q,l in r.read_json(rv).items():first[q]=l[0]['before']
 (od/'original.jsonl').write_text(''.join(json.dumps({k:first.get(x['qid'],x)[k] for k in('qid','type','passage','stem','choices','key','accepted')},ensure_ascii=False)+'\n' for x in recs))
 top={}
 for row in csv.DictReader((od/'overlap.csv').open()):
  if row['rank']=='1':top[row['qid']]=row
 dup=r.read_json(base/'evidence'/T/'duplicates.json') if (base/'evidence'/T/'duplicates.json').exists() else {}
 with (od/'audit.csv').open('w',newline='') as g:
  c=csv.writer(g);c.writerow('qid,source,source_page,partner_answer,final_answer,opus,opus_conf,sonnet,sonnet_conf,risk,nearest_prior,nearest_score,duplicate_replaced,edits,bulk_eligible'.split(','))
  for x in recs:
   q=x['qid'];a,b=x['blind_solves'];ed=sorted({k for f in log.get(q,[]) for k in f['changes']})
   ok=x['risk'] in('green','yellow') and x['verdict']=='key_correct' and (x['risk']=='green' or bool(x.get('fix')))
   c.writerow([q,SRC,'n/a','none',x['key'],a['answer'],a['confidence'],b['answer'],b['confidence'],x['risk'],top[q]['prior'],top[q]['combined'],dup.get(q,''),' '.join(ed),'yes' if ok else 'no'])
 ev=base/'evidence'/T;ev.mkdir(exist_ok=True)
 for n in('blueprint','authored'):shutil.copytree(w/n,ev/n,dirs_exist_ok=True)
 shutil.copytree(w/'out',ev/'model-outputs',dirs_exist_ok=True)
 if (w/'fixlog.json').exists():shutil.copy(w/'fixlog.json',ev/'fixlog.json')
 e=r.check_records(recs,r.manifest(T));print(r.summary_line(recs));print('\n'.join(e) or 'check ok')
def sheet(T):
 """Contact sheet of figures for a visual check."""
 from PIL import Image,ImageDraw
 L=[(x['qid'],f,x['stem']) for x in items(T) for f in x.get('figures',[])];C=4;h=360;W=440
 im=Image.new('RGB',(C*W,h*((len(L)+C-1)//C)),'white');d=ImageDraw.Draw(im);import io
 for i,(q,f,_) in enumerate(L):
  p=Image.open(io.BytesIO(r.render_svg(f['svg']))).convert('RGB');p.thumbnail((W-10,h-30));im.paste(p,(i%C*W,i//C*h+22));d.text((i%C*W+4,i//C*h+4),q+' '+f['name'],fill='red')
 im.save(base/'work'/T/'sheet.png')
 for x in items(T):
  if x.get('figures'):print(x['qid'],x['key'],'|',(x['passage'] or '')[-500:],x['stem'][:600],x['choices'] if x['choices'] else '','\n')
if __name__=='__main__':
 op,*a=sys.argv[1:]
 r1={'blueprint':blueprint,'lint':lint,'prep':prep,'fixes':fixes,'revise':revise,'merge-recheck':mergerecheck,'finalize':finalize,'sheet':sheet,'finish':lambda T:r.cmd_finish(__import__('argparse').Namespace(test=T)),'adj':lambda T:r.cmd_stage(__import__('argparse').Namespace(test=T,step='adjudicate'))}[op](*a)
 if op=='lint' and r1:sys.exit(1)
