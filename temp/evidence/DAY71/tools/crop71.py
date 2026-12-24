"""DAY71 crops: split at the ruled separators, stitch across pages; the site watermark images are omitted."""
import pymupdf,json
from pathlib import Path
from PIL import Image
import numpy as np
d=pymupdf.open('pdfs/621504.pdf');W={(732,72),(826,1169),(936,50)}
out=Path('work/DAY71/images');out.mkdir(parents=True,exist_ok=True)
from collections import Counter
def segs(pages):
  parts=[];cur=[]
  for n in pages:
    p=d[n-1]
    for i in p.get_images():
      c=Counter(j[2:4] for j in p.get_images())
      if i[2:4] in W: p.delete_image(i[0])
    z=1600/p.rect.width
    px=p.get_pixmap(matrix=pymupdf.Matrix(z,z));im=Image.frombytes('RGB',(px.width,px.height),px.samples)
    a=np.array(im.convert('L'))<200
    rows=[y for y in range(a.shape[0]) if a[y].mean()>.75]
    ys=[y for k,y in enumerate(rows) if k==0 or y-rows[k-1]>4]
    last=0
    for y in ys+[None]:
      e=y if y is not None else im.height
      s=im.crop((0,last,im.width,e));m=np.array(s.convert('L'))<200
      nz=np.where(m.any(1))[0]
      nz=[r for r in nz if m[r].mean()<.7]
      if len(nz): cur.append((n,s.crop((0,max(0,nz[0]-15),s.width,min(s.height,nz[-1]+15)))))
      if y is not None:
        if cur: parts.append(cur);cur=[]
        last=e+4
  if cur: parts.append(cur)
  return parts
meta={}
for q,pg,n in [('english-m1',range(1,11),27),('english-m2',range(11,22),27),('math-m1',range(22,25),22),('math-m2',range(25,28),22)]:
  s=segs(pg);print(q,len(s),n,[[x[0] for x in c] for c in s])
  if q=='english-m2': s=s[:11]+[s[11]+s[12]]+s[13:28] # item 12 has an underline mistaken for a rule; the last part is an empty rule
  assert len(s)==n
  for k,c in enumerate(s,1):
    im=Image.new('RGB',(1600,sum(x[1].height+8 for x in c)),'white');y=0
    for _,x in c: im.paste(x,(0,y));y+=x.height+8
    im.save(out/f'{q}-{k:02}.png');meta[f'{q}-{k:02}']=dict(pages=sorted({x[0] for x in c}))
json.dump(meta,open('work/DAY71/crop.json','w'))
