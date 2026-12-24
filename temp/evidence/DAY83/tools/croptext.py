"""Crop one PNG per question from the text-layer PDFs (DAY82 cards, DAY83-85 lists). usage: croptext.py DAY. Repeated watermark images are removed first."""
import sys,json,re
from pathlib import Path
import pymupdf
from PIL import Image
import numpy as np
sys.path.insert(0,str(Path(__file__).parent))
from wm import marks
SRC={'DAY82':621561,'DAY83':621567,'DAY84':621568,'DAY85':621569}
KEY82={'math-m1':['D','156','A','D','C','21','4.25','D','A','C','7/13','B','A','C','5.5','B','A','32','C','A','768','D'],
 'math-m2':['C','D','D','10','B','B','A','C','B','D','C','B','-54','A','54','C','D','A','D','C','9216','287']}
t=sys.argv[1];s=SRC[t];d=pymupdf.open(f'pdfs/{s}.pdf');W=marks(d);out=Path(f'work/{t}/images');out.mkdir(parents=True,exist_ok=True)
for p in d:
  for i in {i[0] for i in p.get_images()}&W: p.delete_image(i)
w0,h0=d[0].rect.width,d[0].rect.height
ev=[] # (page,y,kind,label,x)
for n,p in enumerate(d):
  L={}
  for x in p.get_text('words'): L.setdefault((x[5],x[6]) if t=='DAY82' or x[0]>62 else round(x[1]*2),[]).append(x)
  lines=sorted((min(a[1] for a in v),min(a[0] for a in v),' '.join(a[4] for a in sorted(v,key=lambda a:a[0]))) for v in L.values())
  for y,x,tx in lines:
    if re.match(r'Section( \d,|: Section|\s1: Read)',tx): ev.append((n,y,'S',tx,x))
    elif t=='DAY82' and re.match(r'Question \d+$',tx): ev.append((n,y,'Q',int(tx.split()[1]),x))
    elif t!='DAY82' and x<50 and (g:=re.match(r'(\d+) ?\.$',tx)) and int(g[1])<=27: ev.append((n,y,'Q',int(re.match(r'\d+',tx)[0]),x))
ev.sort(key=lambda e:(e[0],round(e[1]),e[4]))
secs=[];title=[]
for e in ev:
  if e[2]=='S':
    if t!='DAY82' or 'Module' in e[3]: secs.append([]);title.append(e[3])
    continue
  if not secs: secs.append([])
  # a card header can sit above its section title only when it belongs to the section before
  secs[-1].append(e)
print([(a,len(b),[x[3] for x in b]) for a,b in zip(title,secs)])
Z=2.6;cache={}
def pg(n):
  if n not in cache:
    px=d[n].get_pixmap(matrix=pymupdf.Matrix(Z,Z));cache[n]=Image.frombytes('RGB',(px.width,px.height),px.samples)
  return cache[n]
def trim(im):
  a=np.array(im.convert('L'))<215;r=np.where(a.sum(1)>0)[0];c=np.where(a.sum(0)>0)[0]
  if len(r)<3: return None
  return im.crop((max(0,c[0]-16),max(0,r[0]-8),min(im.width,c[-1]+16),min(im.height,r[-1]+10)))
def region(e):
  n,y,_,_,x=e;ps=[];x0,x1=0,w0
  if t=='DAY82':
    twin=[f for f in ev if f[2]=='Q' and f[0]==n and abs(f[1]-y)<6 and f is not e]
    if twin: x0,x1=(0,w0/2+1) if x<w0/2 else (w0/2+1,w0)
  # next boundary in reading order that is not the twin
  after=[f for f in ev if f[0]>n or (f[0]==n and f[1]>y+6)]
  nx=after[0] if after else (len(d),0,'S','',0)
  m=n;top=y-8
  while m<len(d):
    if m==nx[0]:
      bot=nx[1]-10
      if m!=n and bot<45 and t=='DAY82': break
      if bot>top+4: ps.append((m,top,bot,x0,x1))
      break
    ps.append((m,top,d[m].rect.height,x0,x1));m+=1;top=0
  return ps
use=[0,1,2,3] if t=='DAY82' else [0,2,3,5]
meta={};MC={}
def save(e,q,folder):
  ims=[];pp=[]
  for m,a,b,x0,x1 in region(e):
    if t=='DAY82' and m==len(d)-1: continue
    i=trim(pg(m).crop((int(x0*Z),int(max(0,a)*Z),int(x1*Z),int(b*Z))))
    if i is not None: ims.append(i);pp.append(m+1)
  MC[q]=any(re.match(r'D\.$',w[4]) and w[0]<50 for m,a,b,*_ in region(e) for w in d[m].get_text('words') if a<=w[1]<b)
  o=Image.new('RGB',(max(i.width for i in ims),sum(i.height+10 for i in ims)),'white');y=0
  for i in ims:o.paste(i,(0,y));y+=i.height+10
  o.save(folder/f'{q}.png');return pp
for sec,k in zip(('english-m1','english-m2','math-m1','math-m2'),use):
  L=sorted(secs[k],key=lambda e:e[3]);N=27 if sec[0]=='e' else 22
  assert [e[3] for e in L]==list(range(1,N+1)),(sec,[e[3] for e in L])
  for e in L: q=f'{sec}-{e[3]:02}';meta[q]=dict(pages=save(e,q,out),answer=(KEY82.get(sec,['']*27)[e[3]-1] if t=='DAY82' else ''))
alt={}
if t!='DAY82':
  f=Path(f'work/{t}/alternatives');f.mkdir(exist_ok=True)
  for sec,k in (('english-m2-easy',1),('math-m2-easy',4)):
    for e in sorted(secs[k],key=lambda e:e[3]): q=f'{sec}-{e[3]:02}';alt[q]=dict(pages=save(e,q,f))
  json.dump(alt,open(f'work/{t}/alternatives.json','w'),indent=0)
  types=json.load(open(f'work/{t}/types.json')) if Path(f'work/{t}/types.json').exists() else {}
for q,v in meta.items():
  if not v['answer']:
    v['type']='mcq' if q[0]=='e' or MC.get(q) else 'grid_in'
json.dump(meta,open(f'work/{t}/pages.json','w'),indent=0);print(t,len(meta),len(alt))
