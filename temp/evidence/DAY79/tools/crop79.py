"""Crop DAY79 (photographed screens): flatten the uneven light, blank everything outside the lit screen (browser bars, other window names), keep one PNG per question."""
import sys,json
from pathlib import Path
import pymupdf,numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0,str(Path(__file__).parent))
from wm import marks
d=pymupdf.open(stream=open('pdfs/621531.pdf','rb').read(),filetype='pdf');W=marks(d);out=Path('work/DAY79/images')
bx=json.load(open('work/pages/621531/boxes.json')) if __name__=='__main__' else {}
R=lambda a,b:list(range(a,b+1))
M={'english-m1':R(1,27),'english-m2':R(28,37)+[38]+R(40,55),'math-m1':[56,57,59]+R(60,78),'math-m2':R(79,100)}
K={'english-m1':'CBABCACDDA AADCBACCAD BABDADC','english-m2':'AABBABCADD DDCCCAACCD BBCCCBA','math-m1':'','math-m2':'6 CBAA 5.75 B 16 DCC 34.9 36 DBDA -9 DAAB'}
GR={3,5,6,13,15,21} # math-m1 typed answers
MAN={30:(933,302),64:(480,150),57:(415,298),73:(446,235),99:(512,335),12:(947,215),13:(900,230),14:(900,215),19:(876,351),38:(900,120),39:(900,120)} # question top on the page with no visible number box
Z=1600/841.99*2
info={}
def page(n):
  p=d[n-1]
  for i in {i[0] for i in p.get_images()}&W: p.delete_image(i)
  px=p.get_pixmap(matrix=pymupdf.Matrix(Z,Z),colorspace=pymupdf.csGRAY);return np.frombuffer(px.samples,np.uint8).reshape(px.height,px.stride)[:,:px.width]
def rs(a,w,h,m=Image.BILINEAR): return np.asarray(Image.fromarray(a).resize((w,h),m))
def go(n,q):
  a=page(n);H,V=a.shape[0]//32,a.shape[1]//32
  t=np.percentile(a[:H*32,:V*32].reshape(H,32,V,32).transpose(0,2,1,3).reshape(H,V,1024),85,axis=2)
  t=nd.percentile_filter(t,75,size=(3,3)).astype(np.float32)
  bg=rs(t,a.shape[1],a.shape[0])
  h2,v2=a.shape[0]//16,a.shape[1]//16
  md=np.median(a[:h2*16,:v2*16].reshape(h2,16,v2,16).transpose(0,2,1,3).reshape(h2,v2,256),axis=2)
  lit=nd.binary_opening((md<253)&(md>np.maximum(45,.55*rs(t,v2,h2))),np.ones((3,3)))
  l,k=nd.label(lit);grow=True
  if k: z=nd.sum(lit,l,range(1,k+1));lit=nd.binary_fill_holes(l==1+int(np.argmax(z)))
  lit=nd.binary_dilation(lit,iterations=1);lit=rs(lit.astype(np.uint8),a.shape[1],a.shape[0],Image.NEAREST)>0
  f=np.clip((a/np.maximum(bg,1)-.35)/.55,0,1);f[~lit]=1
  im=Image.fromarray((f*255).astype(np.uint8));raw=rs(a,a.shape[1]//2,a.shape[0]//2);c=None
  for b in bx[str(n)]:
    x,y,bw,bh,_=b
    if bh<16 or bw/bh>1.75 or x+bw+22>raw.shape[1]: continue
    r=raw[y+2:y+bh-2,x+bw+5:x+bw+22].mean();i=np.percentile(raw[y:y+bh,x:x+bw],30)
    if r>2.2*i and r>70 and (c is None or r-i>c[2]): c=(x*2,y*2,r-i)
  if n in MAN: c=(MAN[n][0]*2,MAN[n][1]*2,0)
  if c:
    x0=c[0]-24 if q[0]=='m' else 0;y0=max(0,c[1]-(90 if q[0]=='e' else 40));im=im.crop((int(x0),int(y0),im.width,im.height))
  e=np.array(im)<120;r=np.where(e.sum(1)>3)[0];k=np.where(e.sum(0)>3)[0]
  im=im.crop((max(0,k[0]-14),max(0,r[0]-14),min(im.width,k[-1]+14),min(im.height,r[-1]+14)))
  return im,c
def run(j):
  n,q=j;ims=[go(k,q) for k in ([38,39] if n==38 else [n])]
  o=Image.new('L',(max(i.width for i,_ in ims),sum(i.height+20 for i,_ in ims)),255);y=0
  for i,_ in ims: o.paste(i,(0,y));y+=i.height+20
  o.save(out/f'{q}.png');return n,ims[0][1]
if __name__=='__main__':
  from multiprocessing import Pool
  out.mkdir(parents=True,exist_ok=True)
  jobs=[(n,f'{s}-{i:02}') for s,v in M.items() for i,n in enumerate(v,1)];assert len(jobs)==98
  with Pool(4) as P: r=P.map(run,jobs)
  print([x for x in r if not x[1]])
  meta={}
  for s,v in M.items():
    k=[]
    for x in K[s].split(): k+=list(x) if x.isalpha() else [x]
    for i,n in enumerate(v,1):
      q=f'{s}-{i:02}';meta[q]=dict(pages=[38,39] if n==38 else [58,59] if n==59 else [n],answer=k[i-1] if k else '')
      if not k: meta[q]['type']='grid_in' if i in GR else 'mcq'
  json.dump(meta,open('work/DAY79/pages.json','w'),indent=0)
