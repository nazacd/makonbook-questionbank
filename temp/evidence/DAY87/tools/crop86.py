"""Crop one PNG per question for DAY86-88, 92 and 93 (one or two screens per question). usage: crop86.py DAY. Overlay watermark images are removed; the base scan is kept."""
import sys,json
from pathlib import Path
import pymupdf,numpy as np
from PIL import Image
R=lambda a,b:[(i,) for i in range(a,b+1)]
M={'DAY86':(621494,R(1,27),R(28,54),R(55,76),R(77,98)),'DAY87':(621495,R(1,27),R(28,54),R(55,76),R(77,98)),'DAY88':(621496,R(1,27),R(28,54),R(55,76),R(77,98)),
'DAY92':(621501,R(1,27),R(28,54),R(55,76),R(77,98)),
'DAY93':(621503,R(2,28),R(56,66)+[(67,68)]+R(69,83),R(84,89)+[(90,91)]+R(92,106),R(107,108)+[(109,110)]+R(111,129))}
ALT={'DAY93':('english-m2-easy',R(29,55))}
KEYS={'DAY86':('CDBACDDBAADBACDDCCBCCBDBBCC','DBBCDACABDBBCDDBCBBBDCCDCBD','D A D A 7 C 27 C C 12 102 12.08 D A C 0.737 D D 50 A B A','B D B C D B C 7 D C D D B 8 A C 10/3 D C 12 A D'),
'DAY87':('ACADDDCBDDDCBCDBADACBAAAADD','BBBDDAAACADBDBCCDCDAABDDADA','B 96 A C B 66 6 D 52 B D 60 72/7 C A A A C D D A D','B D 3200 12 B C D B C 580.6 A D 12 B B A C B D 36/13 B B'),
'DAY88':('BCBDBCAAADABDDADBCACADCDAAB','AADADDDCCBACCDDDCDCBACCBCBC','D D A A C 36/5 C B 17/2 B D 18 D D B A B 13/5 A B -36 A','28.2 B 32 B -3 B A A 2353 D D D B 18.49 D 580.6 A A D A C C')}
t=sys.argv[1];m=M[t];d=pymupdf.open(f'pdfs/{m[0]}.pdf');out=Path(f'work/{t}/images');out.mkdir(parents=True,exist_ok=True)
def page(n):
  p=d[n-1]
  for i in p.get_images():
    if i[1]: p.delete_image(i[0])
  z=2900/max(p.rect.width,p.rect.height);px=p.get_pixmap(matrix=pymupdf.Matrix(z,z));im=Image.frombytes('RGB',(px.width,px.height),px.samples)
  if t in('DAY92','DAY93'):
    # drop the browser bar / section header with the timer
    a=np.array(im.convert('L'));rows=[y for y in range(int(im.height*.1),int(im.height*.45)) if (a[y]<150).mean()>.5]
    im=im.crop((0,rows[0]+12 if rows else 0,im.width,im.height)) if rows and rows[0]<im.height*.33 else im
  a=np.array(im.convert('L'))<200;r=np.where(a.sum(1)>3)[0];c=np.where(a.sum(0)>3)[0]
  im=im.crop((max(0,c[0]-20),max(0,r[0]-20),min(im.width,c[-1]+20),min(im.height,r[-1]+20)))
  w=min(1700,im.width);return im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
def save(ps,f):
  ims=[page(n) for n in ps];o=Image.new('RGB',(max(i.width for i in ims),sum(i.height+12 for i in ims)),'white');y=0
  for i in ims:o.paste(i,(0,y));y+=i.height+12
  o.save(f)
meta={}
for k,sec in enumerate(('english-m1','english-m2','math-m1','math-m2')):
  L=m[k+1];ks=KEYS.get(t,('',)*4)[k];ks=ks.split() if ' ' in ks else list(ks)
  assert len(L)==(27 if k<2 else 22) and (not ks or len(ks)==len(L)),(sec,len(L),len(ks))
  for i,ps in enumerate(L):
    q=f'{sec}-{i+1:02}';save(ps,out/(q+'.png'));a=ks[i] if ks else '';v=meta[q]=dict(pages=list(ps),answer='' if a=='?' else a)
    if a in('','?'): v['type']='mcq'
    if '/' in a: v['accepted']=[a]
if t in ALT:
  f=Path(f'work/{t}/alternatives');f.mkdir(exist_ok=True);alt={}
  for i,ps in enumerate(ALT[t][1]): q=f'{ALT[t][0]}-{i+1:02}';save(ps,f/(q+'.png'));alt[q]=dict(pages=list(ps))
  json.dump(alt,open(f'work/{t}/alternatives.json','w'),indent=0)
ty=Path(f'work/{t}/types.json')
if ty.exists():
  for q in json.load(open(ty)): meta[q]['type']='grid_in'
json.dump(meta,open(f'work/{t}/pages.json','w'),indent=0);print(t,len(meta))
