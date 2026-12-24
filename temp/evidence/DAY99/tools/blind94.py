"""blind94.py DAY '{"qid":[top,bottom],...}' : graphic-only copies of the scans for the blind solvers and the explainer.
top, bottom (and optionally left, right) are fractions of the image WIDTH. Choices and typed answers (which can carry a test taker's mark) are cut away.
Every figure item must be listed; the staged inputs are pointed to the copies. Cuts are kept in work/DAY/blind.json."""
import sys,json,glob
from pathlib import Path
from PIL import Image
t=sys.argv[1];o=Path(f'work/{t}/blind');o.mkdir(exist_ok=True);B=json.loads(sys.argv[2]);R=str(Path('.').resolve())
for q,v in B.items():
  a,b,l,r=(list(v)+[0,1])[:4] if len(v)<4 else v
  im=Image.open(f'work/{t}/images/{q}.png');im.crop((int(l*im.width),int(a*im.width),int(r*im.width),min(im.height,int(b*im.width)))).save(o/f'{q}.png')
json.dump(B,open(f'work/{t}/blind.json','w'))
need=set()
for f in glob.glob(f'work/{t}/in/solve/*.json')+glob.glob(f'work/{t}/in/explain/*.json'):
  s=open(f).read()
  for q in B: s=s.replace(f'{R}/work/{t}/images/{q}.png',f'{R}/work/{t}/blind/{q}.png')
  open(f,'w').write(s)
  need|={x.split('.png')[0] for x in s.split(f'/work/{t}/images/')[1:]}
print('still full scans:',sorted(need))
