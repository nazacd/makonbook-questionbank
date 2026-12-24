"""crop94.py DAY : one PNG per question for DAY94-100. Maps, printed keys and grid-in slots were read by eye from the pages.
Overlay watermarks, headers with timers, name bars, taskbars and the grid-in directions panel are cut off. Needs work/pages/SRC.ocr.json (ocr.py) for screenshot pages."""
import sys,json,re,hashlib
from collections import Counter
from pathlib import Path
import pymupdf,numpy as np
from PIL import Image,ImageDraw,ImageFont
R=lambda a,b:[(i,) for i in range(a,b+1)]
P=lambda *a:[x if isinstance(x,tuple) or x is None else (x,) for x in a]
M={
621540:(R(1,6)+P(None)+R(7,26),R(27,53),R(54,57)+P((58,59),60,None,61,62,63,(64,65))+R(66,74)+P(76,(77,75)),R(78,99)),
621555:(R(1,10)+P(11,(13,29))+R(14,28),P(55,54,53,52,51,50,49,48,(47,46),45,44,43,42,41,None,40,39,38,37,36,35,34,33,None,32,31,30),
  P(58,59,79,60,80,61,81,62,82,63,83,64,84,65,85,66,86,87,67,88,68,89),P(69,(90,70),91,71,56,92,93,72,73,94,95,74,75,96,76,97,98,77,99,78,100,57)),
621564:('text','text',R(12,33),R(34,55)),
621546:(R(1,27),R(28,54),P(None)+R(55,63)+P((64,65))+R(66,76),R(77,95)+P(97,98,99)),
621551:(R(1,6)+R(8,28),P(29,30,31,54)+R(32,40)+P(55)+R(41,53),R(56,59)+P(None)+R(60,66)+P(None,None)+R(68,75),R(76,86)+P(91,87)+R(88,89)+R(92,98)),
621528:(R(1,27),R(28,48)+P(None)+R(49,53),R(54,75),R(76,97)),
621563:('text','text',R(12,33),R(34,55)),
621562:(R(1,27),R(28,54),R(55,76),R(77,89)+P(None)+R(90,97))}
M[621502]=(R(1,27),R(28,50)+R(73,76),R(51,57)+P(None)+R(58,66)+P((67,68))+R(69,72),R(77,94)+P(None)+R(95,97))   # page 57 carries no number: it is question 7 or 8
M[621551][2][12:14]=[(67,),None]   # one of Q13/Q14 is absent; the number of the page-67 screen is hidden (see report)
KEYS={621540:('ABDBAC?CABCBCAABAAADBCBBABA','CA?AAABCACAABDCBBCBBDAABDAC','D C 18 A A C B A 8 28 B 16 B 10.5 5 C B D A D D D','C A D B D C A B D B 9600 C C A A 5/9 C C 1456 372 D -35/4'),   # read from p.100 at full size
621564:('DCDDBBBACBCCDCDDDCBBCCABCCD','BDADCDDBCBBBABCBACBBCABBBAC','',''),
621546:('DAAACBCCCBBDDDADCBCBADBBCDB','ABDCAABCACCADDADBBCCAABBCCC','',''),
621528:('CABDADDDCDDCAAADBAABAADABCC','CDADBBDBCDCBBBDAACBDD?CCDAD','C D C B B A 118 D 15 B 0.038 C A C C D 4 -49 A -314 B 0.866','A ? D D A A 3 C 28/3 A D B A 14100 B 630 A D D C D 113/2'),
621563:('?ABAAABBBDAAADCBBACABBCBDCD','DCCADBACAAABDBDABDDDDACCCBB','','')}
GRID={621540:([3,9,10,12,14,15],[11,16,19,20,22]),621555:([5,10,14,15,16,19,21],[12,15,20,22]),621564:([3,5,8,11,12],[5]),621546:([4,6,12,18,21,22],[10,13,19,20,21,22]),621551:([2,9,11,19,21,22],[9,14,18,21,22]),
621528:([7,9,11,17,18,20,22],[2,7,9,14,16,22]),621563:([6,7,11,17,18],[16,20,22]),621502:([3,9,11,20],[2,9,12,18,20,22]),621562:([11,16,18,19,20],[3,4,8,11,16])}
SRC={k:int(v) for k,v in json.load(open(Path(__file__).resolve().parent/'sources.json')).items()}
SECS=('english-m1','english-m2','math-m1','math-m2')
def main(t):
  src=SRC[t];m=M[src];d=pymupdf.open(f'pdfs/{src}.pdf');out=Path(f'work/{t}/images');out.mkdir(parents=True,exist_ok=True)
  o=Path(f'work/pages/{src}.ocr.json');O=json.load(open(o)) if o.exists() else {}
  c=Counter();dig={}
  for p in d:
    for i in {i[0] for i in p.get_images()}: dig.setdefault(i,hashlib.md5(d.xref_stream_raw(i)).hexdigest())
    for h in {dig[i[0]] for i in p.get_images()}: c[h]+=1
  for p in d:
    for x in {i[0] for i in p.get_images() if i[1] and c[dig[i[0]]]>=6 or c[dig[i[0]]]>=len(d)*.4}: p.delete_image(x)
  def ink(im,th=205):
    a=np.array(im.convert('L'))<th;r=np.where(a.sum(1)>2)[0];q=np.where(a.sum(0)>2)[0]
    return im if len(r)<3 else im.crop((max(0,q[0]-18),max(0,r[0]-14),min(im.width,q[-1]+18),min(im.height,r[-1]+16)))
  def page(n):
    p=d[n-1];z=2400/max(p.rect.width,p.rect.height);px=p.get_pixmap(matrix=pymupdf.Matrix(z,z));im=Image.frombytes('RGB',(px.width,px.height),px.samples)
    L=O.get(f'{n:03}',[]);W=Image.open(f'work/pages/{src}/{n:03}.png').width;f=im.width/min(1500,W)
    x0,y0,x1,y1=0,0,im.width,im.height
    if L and src not in(621563,621564) and not(src==621562 and n>54):
      hd=[y for x,y,s in L if y*f<im.height*.4 and re.search(r'irections|Hide$|Highl|^Calculator|Reference$|Section.?[12],?.?Mod|^\d\d?:\d\d$',s) and 'esponse' not in s]
      if hd: y0=max(hd)*f+30*f*(im.width/2400)
      ft=[y for x,y,s in L if y*f>im.height*.6 and re.search(r'^Haotian|^Meng|Question ?\d+ ?of',s)]
      if ft: y1=min(ft)*f-8*f
      if any(re.search(r'tudent.?prod|Acceptable|enter answer|fraction that',s) for x,y,s in L):
        mk=[x for x,y,s in L if re.search('Mark ?for|for ?Review',s)]
        if mk: x0=max(0,min(mk)*f-75*f)
    im=im.crop((int(x0),int(y0),int(x1),int(y1)))
    if src!=621555:im=ink(im)
    w=min(1700,im.width);return im.resize((w,round(im.height*w/im.width)),Image.LANCZOS) if im.width>w else im
  def stack(ims):
    a=Image.new('RGB',(max(i.width for i in ims),sum(i.height+12 for i in ims)),'white');y=0
    for i in ims:a.paste(i,(0,y));y+=i.height+12
    return a
  text={}
  if m[0]=='text':
    ev=[]
    for n,p in enumerate(d):
      if n>10: break
      for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
          s=''.join(x['text'] for x in l['spans']).replace('\u200b','').strip();g=re.match(r'(\d{1,2})\s*\)',s)
          if g: ev.append((n,l['bbox'][1],int(g[1])))
    ev.sort();secs=[];i=0
    for N in(27,27):
      S=[];w=1
      while w<=N:
        if ev[i][2]==w:S.append(ev[i]);w+=1
        else: print('skip',ev[i],'want',w)
        i+=1
      secs.append(S)
    fl=secs[0]+secs[1];SEP=[sorted({round((g['rect'].y0+g['rect'].y1)/2,1) for g in p.get_drawings() if g['rect'].width>250 and g['rect'].height<4}) for p in d]
    def top(e):
      pv=max([f[1] for f in fl if f[0]==e[0] and f[1]<e[1]-1],default=None);c=[y for y in SEP[e[0]] if y<e[1] and (pv is None or y>pv)]
      if c: return c[-1]+4
      return e[1]-5 if pv is not None else 60
    for k,e in enumerate(fl):
      nx=fl[k+1] if k<53 else (10,d[10].rect.height,0);ims=[];pp=[]
      for q in range(e[0],nx[0]+1):
        a=top(e) if q==e[0] else 60;b=(top(nx)-6 if nx[2] else nx[1]) if q==nx[0] else d[q].rect.height
        if b-a<8: continue
        Z=2.6;px=d[q].get_pixmap(matrix=pymupdf.Matrix(Z,Z),clip=(0,a,d[q].rect.width,b));im=Image.frombytes('RGB',(px.width,px.height),px.samples)
        if (np.array(im.convert('L'))<200).sum()<40: continue
        ims.append(ink(im));pp.append(q+1)
      text[SECS[k//27]+f'-{e[2]:02}']=(stack(ims),pp)
  meta={};miss={}
  for k,sec in enumerate(SECS):
    N=27 if k<2 else 22;L=m[k];ks=KEYS.get(src,('',)*4)[k];ks=ks.split() if ' ' in ks else list(ks);assert not ks or len(ks)==N,(sec,len(ks));assert L=='text' or len(L)==N,(sec,len(L))
    for i in range(N):
      q=f'{sec}-{i+1:02}';a=ks[i] if ks else '';a='' if a=='?' else a
      ps=text[q][1] if L=='text' else L[i]
      if ps is None or (src,q)==(621563,'english-m1-01'):
        im=Image.new('RGB',(1000,160),'white');ImageDraw.Draw(im).text((30,60),'This question is missing from the partner PDF.',fill='black',font=ImageFont.load_default(28));im.save(out/(q+'.png'))
        meta[q]=dict(pages=list(ps or []),answer='',type='mcq');miss[q]='not in the partner PDF';continue
      (text[q][0] if L=='text' else stack([page(n) for n in ps])).save(out/(q+'.png'))
      v=meta[q]=dict(pages=list(ps),answer=a);g=k>1 and i+1 in GRID[src][k-2]
      if g or not a: v['type']='grid_in' if g else 'mcq'
      if '/' in a: v['accepted']=[a]
  K=list(meta)   # a missing slot points to the pages around the gap
  for q in miss:
    if not meta[q]['pages']:
      i=K.index(q);meta[q]['pages']=sorted({x for j in(i-1,i+1) if 0<=j<len(K) and K[j][:-2]==q[:-2] for x in meta[K[j]]['pages']})
  json.dump(meta,open(f'work/{t}/pages.json','w'),indent=0);json.dump(miss,open(f'work/{t}/missing.json','w'),indent=0);print(t,src,len(meta),'missing',list(miss))
if __name__=='__main__': main(sys.argv[1])
