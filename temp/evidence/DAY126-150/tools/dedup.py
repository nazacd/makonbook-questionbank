"""dedup.py: text, choice, number-masked and algebraic-template similarity against the corpus and this batch."""
import json,re,pickle,sys
import numpy as np
from collections import defaultdict
from rapidfuzz import process,fuzz
from sklearn.feature_extraction.text import TfidfVectorizer
import corpus as C
def strip(t): return re.sub(r'!\[[^\]]*\]\([^)]*\)',' ',t or '')
def mathmask(r):
    """number- and letter-masked template: two items that differ only in constants or variable names get the same string"""
    t=strip((r.get('passage') or '')+' '+r['stem']).replace('{,}','').replace('\\left','').replace('\\right','')
    t=re.sub(r'(?<=\d),(?=\d{3})','',t);t=re.sub(r'\\\(\s*([a-zA-Z])\s*\\\)','v',t)
    t=re.sub(r'\d+(\.\d+)?','#',t);t=re.sub(r'\s+',' ',re.sub(r'\\[()\[\]]','',t.lower()));return t.strip()
def cset(r): return tuple(sorted(re.sub(r'[\s\\$,]','',str(c)).lower() for c in (r.get('choices') or {}).values()))
def cmask(r): return '|'.join(sorted(re.sub(r'\d+(\.\d+)?','#',c) for c in cset(r)))
def nums(r): return tuple(sorted(re.findall(r'\d+(?:\.\d+)?',re.sub(r'(?<=\d)[,{}]+(?=\d{3})','',strip((r.get('passage') or '')+' '+r['stem'])))))
def eng(r):
    p=strip(r.get('passage')).replace('While researching a topic, a student has taken the following notes:','').replace('The following text is from an original','')
    return p if len(p.split())>18 else p+' '+strip(r['stem'])   # standard SAT stems would make unrelated items look alike
class Index:
    def __init__(s,items,v=None):
        s.i={'english':[],'math':[]}
        for r in items: s.i[r['id'].split('/')[1].split('-')[0]].append(r)
        s.v=v or TfidfVectorizer(sublinear_tf=True,ngram_range=(1,2),min_df=2,stop_words='english',token_pattern=r'[A-Za-z][A-Za-z\'’-]+')
        T=[eng(r) for r in s.i['english']];s.E=(s.v.transform(T) if v else s.v.fit_transform(T))
        s.M=[mathmask(r) for r in s.i['math']];s.CM=[cmask(r) for r in s.i['math']];s.cs=defaultdict(list)
        for r in items:
            if r.get('choices'): s.cs[cset(r)].append(r['id'])
        s.ex={C.norm(C.text(r)):r['id'] for r in items if len(C.norm(C.text(r)))>25}
    def near(s,rows,k=3,skip_same=True):
        """per row: list of dict(prior, text, choices, numbers, flags)"""
        out=[];E=[r for r in rows if 'english' in r['id']];M=[r for r in rows if 'math' in r['id']];res={}
        if E:
            S=(s.v.transform([eng(r) for r in E])@s.E.T).toarray()
            for r,row in zip(E,S):
                L=[]
                for j in np.argsort(-row)[:k+6]:
                    b=s.i['english'][j]
                    if skip_same and b['id']==r['id']: continue
                    f=[];t=float(row[j]);c=fuzz.token_sort_ratio(' '.join(cset(r)),' '.join(cset(b)))/100;p=fuzz.token_set_ratio(eng(r).lower(),eng(b).lower())/100
                    if t>=.42: f.append('passage')
                    if c>=.85 and len(' '.join(cset(r)))>25 and t>.12: f.append('choices')
                    L.append(dict(prior=b['id'],text=round(t,3),choices=round(c,3),template=round(p,3),flags=f))
                res[r['id']]=L[:k]
        if M:
            S=process.cdist([mathmask(r) for r in M],s.M,scorer=fuzz.ratio,workers=-1);S2=process.cdist([cmask(r) for r in M],s.CM,scorer=fuzz.ratio,workers=-1)
            for r,row,row2 in zip(M,S,S2):
                L=[];sc=row+np.where(row>70,row2*.08,0)
                for j in np.argsort(-sc)[:k+6]:
                    b=s.i['math'][j]
                    if skip_same and b['id']==r['id']: continue
                    f=[];t=float(row[j])/100;c=float(row2[j])/100 if r.get('choices') and b.get('choices') else 0;m=mathmask(r)
                    if t>=(.90 if len(m)>90 else .955): f.append('number-masked template')
                    if t>=.75 and nums(r)==nums(b) and len(nums(r))>1: f.append('same numbers')
                    if r.get('choices') and cset(r)==cset(b) and t>.55: f.append('identical choices')
                    L.append(dict(prior=b['id'],text=round(t,3),choices=round(c,3),template=round(t,3),flags=f))
                res[r['id']]=L[:k]
        for r in rows:
            L=res[r['id']];x=s.ex.get(C.norm(C.text(r)))
            if x and x!=r['id']: L.insert(0,dict(prior=x,text=1,choices=0,template=1,flags=['exact text']))
            for p in s.cs.get(cset(r),[]) if r.get('choices') else []:
                if p!=r['id'] and len(' '.join(cset(r)))>(60 if 'english' in r['id'] else 30): L.insert(0,dict(prior=p,text=0,choices=1,template=0,flags=['identical choices']));break
        return res
P=C.W/'index.pkl'
def bank_index():
    if P.exists() and P.stat().st_mtime>C.OUT.stat().st_mtime: return pickle.loads(P.read_bytes())
    x=Index(C.load());t=P.with_suffix(f'.{__import__("os").getpid()}');t.write_bytes(pickle.dumps(x));t.replace(P);return x
