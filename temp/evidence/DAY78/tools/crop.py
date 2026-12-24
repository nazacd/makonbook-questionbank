"""Crop one PNG per question from screenshot PDFs. usage: crop.py DAY. Maps and printed keys are in maps.py; site watermark images are removed before rendering."""
import sys,json
from pathlib import Path
import pymupdf
from PIL import Image
import numpy as np
from collections import Counter
sys.path.insert(0,str(Path(__file__).parent))
from maps import MAPS
t=sys.argv[1];M=MAPS[t];s=M['src'];d=pymupdf.open(f'pdfs/{s}.pdf')
c=Counter(k for p in d for k in {i[2:4] for i in p.get_images()});W={k for k,n in c.items() if n>=len(d)*.8}
bx={int(k):[b for b in v if .7<b[2]/b[3]<1.9 and b[3]>=18] for k,v in json.load(open(f'work/pages/{s}/boxes.json')).items()}
out=Path(f'work/{t}/images');out.mkdir(parents=True,exist_ok=True)
base={}
def page(n):
  if n in base: return base[n]
  p=d[n-1]
  for i in p.get_images():
    if i[2:4] in W: p.delete_image(i[0])
  z=(1600 if len(d)>40 else 1547)/max(p.rect.width,p.rect.height) if len(d)>40 else 2.6
  px=p.get_pixmap(matrix=pymupdf.Matrix(z*2,z*2));im=Image.frombytes('RGB',(px.width,px.height),px.samples)
  base[n]=(im,2);return base[n]
def cut(n,part):
  im,k=page(n)
  if part is not None:
    j,ys=part
    top=ys[j]*k;bot=ys[j+1]*k if j+1<len(ys) else im.height
    im=im.crop((0,int(top),im.width,int(bot)))
  a=np.array(im.convert('L'))<225
  r=np.where(a.sum(1)>2)[0];q=np.where(a.sum(0)>2)[0]
  if len(r): im=im.crop((max(0,q[0]-20),max(0,r[0]-20),min(im.width,q[-1]+20),min(im.height,r[-1]+20)))
  w=min(1500,im.width);return im.resize((w,max(1,round(im.height*w/im.width))),Image.LANCZOS)
def cuts(n,num):
  # y of each question's top on a page holding several questions
  hd=sorted(bx[n],key=lambda b:b[1]);a=np.array(Image.open(f'work/pages/{s}/{n:03}.png').convert('L'))<140
  xs=Counter(round(b[0]/40) for b in hd);ys=[]
  hd=[b for b in hd if a[b[1]:b[1]+b[3],b[0]:b[0]+b[2]].mean()>.6 and b[2]>=b[3]*.75]
  hd=M.get('heads',{}).get(n) or [b[1] for b in hd]
  assert len(hd)==num,(n,num,hd)
  for y in hd:
    best=None
    for r in range(y-6,max(0,y-115),-1):
      if a[r].mean()>.42: best=r;break
    ys.append(best if best is not None else max(0,y-M.get('up',38)))
  return ys
pages={}
qs=[f'{x}-m{m}-{n:02}' for x,k in(('english',27),('math',22)) for m in(1,2) for n in range(1,k+1)]
seq=iter(qs)
flat=[];meta={}
for sec in('english-m1','english-m2','math-m1','math-m2'):
  n=0
  for e in M[sec]:
    ps=e if isinstance(e,tuple) else (e,)
    if ps and isinstance(ps[0],str): # 'P2x3' = page 2 holds 3 questions
      p,k=map(int,ps[0][1:].split('x'));ys=cuts(p,k)
      for j in range(k): n+=1;meta[f'{sec}-{n:02}']=dict(pages=[p]);ims=[cut(p,(j,ys))];ims[0].save(out/f'{sec}-{n:02}.png')
      continue
    n+=1;q=f'{sec}-{n:02}';meta[q]=dict(pages=list(ps))
    if not ps: 
      meta[q]=dict(pages=M['missing'],missing=True)
      im=Image.new('RGB',(900,120),'white')
      from PIL import ImageDraw;ImageDraw.Draw(im).text((20,50),'[This question is missing from the partner PDF]',fill='black');im.save(out/f'{q}.png');continue
    pane=None
    if sec[0]=='m' and len(ps)==1:
      hd=[b for b in bx[ps[0]] if b[0]>560 and .75<b[2]/b[3]<1.6]
      if hd: pane=min(b[0] for b in hd) # drop the generic grid-in directions pane left of the question
    if pane:
      im,k=page(ps[0]);keep=im;im=im.crop((int(pane-14)*k,0,im.width,im.height));base[ps[0]]=(im,k)
    ims=[cut(p,None) for p in ps];o=Image.new('RGB',(max(i.width for i in ims),sum(i.height+12 for i in ims)),'white');y=0
    for i in ims:o.paste(i,(0,y));y+=i.height+12
    o.save(out/f'{q}.png')
assert list(meta)==qs,set(qs)^set(meta)
for sec,ks in M['keys'].items():
  ks=ks.split();l=[]
  for x in ks: l+=list(x) if x.isalpha() and x.isupper() else [x]
  assert len(l)==(27 if sec[0]=='e' else 22),(sec,len(l))
  for i,k in enumerate(l,1):
    q=f'{sec}-{i:02}';v=meta[q]
    if k=='?': v.update(answer='',type=M['types'][q])
    else: v.update(answer=k)
    if '/' in k: v['accepted']=[k]
json.dump(meta,open(f'work/{t}/pages.json','w'),indent=0);print(t,'ok')
