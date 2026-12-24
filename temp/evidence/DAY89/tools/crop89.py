"""Crop one PNG per question from the text-layer PDFs DAY89-91. usage: crop89.py DAY. Watermark images repeated on every page are removed."""
import sys,json,re
from pathlib import Path
import pymupdf,numpy as np
from PIL import Image
sys.path.insert(0,str(Path(__file__).parent));from wm import marks
SRC={'DAY89':621497,'DAY90':621498,'DAY91':621499};t=sys.argv[1];d=pymupdf.open(f'pdfs/{SRC[t]}.pdf');W=marks(d);out=Path(f'work/{t}/images');out.mkdir(parents=True,exist_ok=True)
for p in d:
  for i in {i[0] for i in p.get_images()}&W: p.delete_image(i)
ev=[];SEP=[]
for n,p in enumerate(d):
  L=[];SEP.append(sorted({round((g['rect'].y0+g['rect'].y1)/2,1) for g in p.get_drawings() if g['rect'].width>250 and g['rect'].height<4}))
  for b in p.get_text('dict')['blocks']:
    for l in b.get('lines',[]): L.append((l['bbox'][1],l['bbox'][0],''.join(s['text'] for s in l['spans']).strip()))
  for y,x,s in sorted(L):
    if x<110 and (g:=re.match(r'(\d{1,2})\s*\)',s)): ev.append((n,y,int(g[1])))
secs=[];i=0
for N in(27,27,22,22):
  want=1;S=[]
  while want<=N:
    assert i<len(ev),(t,len(secs),want)
    if ev[i][2]==want: S.append(ev[i]);want+=1
    else: print('skip',ev[i],'want',want)
    i+=1
  secs.append(S)
print(t,'left',ev[i:]);Z=2.6;cache={}
def pg(n):
  if n not in cache: px=d[n].get_pixmap(matrix=pymupdf.Matrix(Z,Z));cache[n]=Image.frombytes('RGB',(px.width,px.height),px.samples)
  return cache[n]
def trim(im):
  a=np.array(im.convert('L'))<215;r=np.where(a.sum(1)>0)[0];c=np.where(a.sum(0)>0)[0]
  return None if len(r)<3 else im.crop((max(0,c[0]-16),max(0,r[0]-8),min(im.width,c[-1]+16),min(im.height,r[-1]+10)))
def top(e):
  c=[y for y in SEP[e[0]] if y<e[1]]
  pv=[f for f in ev if f[0]==e[0] and f[1]<e[1]-1]
  if c and (not pv or c[-1]>pv[-1][1]): return c[-1]+4
  if pv: return e[1]-5
  t=d[e[0]].get_text(clip=(0,0,d[e[0]].rect.width,e[1]-2)).strip()
  return 0 if not t or re.match(r'(December|Section)[^\n]*$',t) or re.search(r'December US|Section \d',t) else e[1]-5
flat=[e for S in secs for e in S];meta={};k=0
ty=Path(f'work/{t}/types.json');G=set(json.load(open(ty))) if ty.exists() else set()
for sec,S in zip(('english-m1','english-m2','math-m1','math-m2'),secs):
  for e in S:
    nx=flat[k+1] if k+1<len(flat) else (len(d),0,0);k+=1;ims=[];pp=[];txt=''
    for m in range(e[0],min(nx[0],len(d)-1)+1):
      a=top(e) if m==e[0] else 0;b=top(nx)-6 if m==nx[0] and k<len(flat) else 0 if m==nx[0] else d[m].rect.height
      if b-a<6: continue
      im=trim(pg(m).crop((0,int(max(0,a)*Z),pg(m).width,int(b*Z))))
      if im is not None: ims.append(im);pp.append(m+1);txt+=d[m].get_text(clip=(0,a,d[m].rect.width,b))
    q=f'{sec}-{e[2]:02}';o=Image.new('RGB',(max(i.width for i in ims),sum(i.height+10 for i in ims)),'white');y=0
    for im in ims:o.paste(im,(0,y));y+=im.height+10
    o.save(out/(q+'.png'));mc=len(re.findall(r'(?m)^\s*[A-D]\s*[).]',txt))
    meta[q]=dict(pages=pp,answer='',type='grid_in' if q in G else 'mcq')
    if mc<4 and not ty.exists(): print(q,'choices',mc)
json.dump(meta,open(f'work/{t}/pages.json','w'),indent=0)
