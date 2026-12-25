"""sheet.py OUT DAY.. : contact sheet of the current figures, for a visual check"""
from common import *;import authored as A
from PIL import Image,ImageDraw
L=A.latest();F=[]
for k,T in L.items():
    if k.split('/')[0] in sys.argv[2:]:
        for i in A.rv.source(T,k.split('/')[1])['images'].values(): F.append((k,i['path']))
W=6;o=Image.new('RGB',(400*W,335*((len(F)+W-1)//W)),'white');d=ImageDraw.Draw(o)
for i,(k,p) in enumerate(F): o.paste(Image.open(p).convert('RGB').resize((400,314)),(400*(i%W),335*(i//W)+20));d.text((400*(i%W)+90,335*(i//W)+4),k,fill='red')
o.save(sys.argv[1]);print(len(F))
