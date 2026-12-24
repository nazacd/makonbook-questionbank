"""Render partner pages with the repeated site-watermark images removed. usage: render.py SOURCE..."""
import pymupdf as fitz
from pathlib import Path
from PIL import Image,ImageDraw
import sys
from collections import Counter
for s in sys.argv[1:]:
  d=fitz.open(f'pdfs/{s}.pdf'); o=Path(f'work/pages/{s}'); o.mkdir(parents=True,exist_ok=True)
  c=Counter(k for p in d for k in {i[2:4] for i in p.get_images()}); W={k for k,n in c.items() if n>=len(d)*.8}
  for i,p in enumerate(d,1):
    for im in p.get_images():
      if im[2:4] in W: p.delete_image(im[0])
    z=(2.6 if len(d)<40 else 1600/max(p.rect.width,p.rect.height))
    p.get_pixmap(matrix=fitz.Matrix(z,z)).save(o/f'{i:03}.png')
  n=len(d); per=15; print(s,W)
  if n>=40:
   for k in range(0,n,per):
    sh=Image.new('RGB',(1950,1560),'white');dr=ImageDraw.Draw(sh)
    for j in range(k,min(n,k+per)):
      im=Image.open(o/f'{j+1:03}.png').convert('RGB');im.thumbnail((645,295))
      x=(j-k)%3*650;y=(j-k)//3*312;sh.paste(im,(x,y+14));dr.text((x+4,y+1),f'PAGE {j+1}',fill='red')
    sh.save(o/f'sheet{k//per+1:02}.png')
