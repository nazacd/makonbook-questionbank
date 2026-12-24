"""screen_qa.py OUT.csv : compares every DAY94-100 question with all live questions and the replaced originals, five ways:
exact  : normalised passage+stem+sorted choices are equal
fuzzy  : rapidfuzz ratio of normalised passage+stem, and of the sorted choices
stem   : stem-only ratio (used for grid-in questions)
template: the same ratios after every number is replaced by # and names/variables by placeholders, choices sorted
relation: same set of content words (order-free), which catches reworded copies
One row per question: its closest live match (an item is never compared with itself or its own original). Thresholds only pick what a reader must look at."""
import json,re,sys,csv,os
from multiprocessing import Pool
from rapidfuzz import fuzz,process
import numpy as np
sys.path[:0]=['.','evidence/DAY94-100/tools'];from corpus import current,history
DAYS={f'DAY{d}' for d in range(94,101)}
def base(s):
  s=re.sub(r'!\[([^]]*)\]\([^)]*\)',' ',s or '');s=s.replace('\\frac',' / ').replace('\\dfrac',' / ').replace('\\left','').replace('\\right','').replace('\\le ','<=').replace('\\leq','<=').replace('\\ge ','>=').replace('\\geq','>=').replace('\\cdot','*').replace('\\%','%').replace('{,}','')
  s=re.sub(r'(?<=\d),(?=\d{3})','',s);s=re.sub(r'\\text\w*|\\math\w*|\\[a-zA-Z]+',lambda m:m[0][1:]+' ',s);s=re.sub(r'\\[()\[\]]|[\\${}*_"“”‘’\'`]','',s);return s.lower()
def alt(s): return ' '.join(re.findall(r'!\[([^]]*)\]',s or ''))
def norm(s): return re.sub(r'\s+',' ',re.sub(r'[^\w+\-=/<>.%^|]',' ',base(s))).strip()
def tmpl(s):
  raw=re.sub(r'(?<![.!?:\n] )(?<!^)\b[A-Z][a-z]{2,}\b',' NAME ',re.sub(r'!\[([^]]*)\]\([^)]*\)',' ',s or ''))
  t=norm(raw);t=re.sub(r'\d+(\.\d+)?|\.\d+','#',t);t=re.sub(r'\b(one|two|three|four|five|six|seven|eight|nine|ten|twelve|hundred)\b','#',t);return re.sub(r'\b[b-hj-z]\b','v',t)
def ch(v):
  c=v.get('choices') or {};return list(c.values()) if isinstance(c,dict) else list(c)
def rec(v):
  full=(v.get('passage') or '')+' '+(v.get('stem') or v.get('question') or '');st=v.get('stem') or v.get('question') or ''
  return dict(n=norm(full),s=norm(st),c=' | '.join(sorted(norm(x) for x in ch(v))),t=tmpl(full),tc=' | '.join(sorted(tmpl(x) for x in ch(v))),mcq=bool(ch(v)),key=norm((v.get('choices') or {}).get(v.get('key') or v.get('answer') or '','') if isinstance(v.get('choices'),dict) else str(v.get('key') or v.get('answer') or '')),fig=alt(full))
def run():
  C=current();H=history();A={k:rec(v) for k,v in {**C,**H}.items()};A={k:v for k,v in A.items() if v['n'] and 'missing from the partner pdf' not in v['n']}
  out=[]
  for sub in('english','math'):
    ks=[k for k in A if k.split('/')[1].startswith(sub)];q=[k for k in ks if k.split('/')[0] in DAYS];g=lambda f:[A[k][f] for k in ks]
    M={f:process.cdist([A[k][f] for k in q],g(f),scorer=fuzz.ratio,dtype=np.float32,workers=4) for f in('n','c','s','t','tc')}
    M['w']=process.cdist([A[k]['n'] for k in q],g('n'),scorer=fuzz.token_set_ratio,dtype=np.float32,workers=4) if sub=='math' else M['n']
    mc=np.array([A[k]['mcq'] for k in ks])
    for i,k in enumerate(q):
      bad=np.array([o in(k,'H:'+k) for o in ks]);m=A[k]['mcq']
      if m: f=np.where(mc,.6*M['n'][i]+.4*M['c'][i],.8*M['n'][i]);t=np.where(mc,.6*M['t'][i]+.4*M['tc'][i],.8*M['t'][i])
      else: f=M['s'][i]*np.where(mc,.9,1);t=M['t'][i]*np.where(mc,.9,1)
      f=np.where(bad,-1,f);t=np.where(bad,-1,t);live=np.array([o[:2]!='H:' for o in ks])
      best=np.maximum(f,t-5)
      for tag,mask in(('live',live),('replaced original',~live)):
        b=np.where(mask,best,-1);j=int(b.argmax());o=ks[j];y=A[o];x=A[k]
        out.append(dict(target=k,corpus=tag,closest=o,exact='yes' if x['n']==y['n'] and x['c']==y['c'] and x['fig']==y['fig'] else 'no',fuzzy=round(float(f[j]),2),text=round(float(M['n'][i][j]),2),choices=round(float(M['c'][i][j]),2) if m and y['mcq'] else '',stem_only=round(float(M['s'][i][j]),2),template=round(float(t[j]),2),template_text=round(float(M['t'][i][j]),2),words=round(float(M['w'][i][j]),2),same_answer='yes' if x['key'] and x['key']==y['key'] else 'no',
          flag='exact' if x['n']==y['n'] and x['c']==y['c'] and x['fig']==y['fig'] else 'fuzzy' if f[j]>=88 else 'template' if t[j]>=93 else ''))
  return out,len(C),len(H)
if __name__=='__main__':
  o,c,h=run()
  with open(sys.argv[1],'w',newline='') as f: w=csv.DictWriter(f,o[0].keys());w.writeheader();w.writerows(o)
  print('live corpus',c,'replaced originals',h,'rows',len(o));from collections import Counter;print(Counter((r['corpus'],r['flag'] or 'none') for r in o))
