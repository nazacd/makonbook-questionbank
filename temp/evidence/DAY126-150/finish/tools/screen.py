"""screen.py : similarity of authored items with the corpus (DAY1-100, live + replaced originals) and with each other.
Library for lint.py and final screening. Hits carry a level: BLOCK (repeat), FLAG (must be inspected)."""
from collections import defaultdict,Counter
from common import *
from rapidfuzz import fuzz,process
import numpy as np
STOP=re.compile(r'while researching a topic a student has taken the following notes|the following text is from an? (original )?\w+( \w+)?|which choice.*$')
def body(v): return STOP.sub(' ',norm(full(v)))
def subj(k): return 'math' if 'math' in k else 'english'
def grams(s,n):
    w=s.split();return {' '.join(w[i:i+n]) for i in range(len(w)-n+1)}
SQ=lambda v:re.sub(r'\s+','',full(v).lower())
def eqs(v):
    """canonical forms of simple equations and functions: algebraic equivalence up to scaling and variable names"""
    import sympy as sp
    out=set()
    for m in re.findall(r'\\\((.+?)\\\)|\\\[(.+?)\\\]',full(v),re.S):
        t=(m[0] or m[1]).strip()
        if t.count('=')!=1 or len(t)>70 or not re.search(r'\d',t) or re.search(r'\\(le|ge|sqrt|sin|cos|tan|text|begin|overline|angle|left|pi)|[<>|]',t): continue
        for _ in range(3): t=re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)/(\2))',t)
        t=re.sub(r'\b([a-z])\(([a-z])\)',r'y',t).replace('\\cdot','*').replace('{','(').replace('}',')').replace('^','**').replace('\\','').replace(',','')
        t=re.sub(r'(\d)\s*([a-z(])',r'\1*\2',t);t=re.sub(r'([a-z)])\s*([a-z(])',r'\1*\2',t);t=re.sub(r'([a-z)])\s*([a-z(])',r'\1*\2',t)
        if re.search(r'[^0-9a-z+\-*/(). =]',t) or re.search(r'\*\*\s*\(?[^)]{8,}',t) or re.search(r'\*\*\s*\(?\s*\d{3}',t): continue
        try:
            a,b=t.split('=');loc={c:sp.Symbol(c) for c in 'abcdefghijklmnopqrstuvwxyz'}
            e=sp.expand(sp.sympify(a,locals=loc)-sp.sympify(b,locals=loc));fs=sorted(e.free_symbols,key=str)
            if not fs or len(fs)>3 or not e.is_polynomial(*fs): continue
            e=e.subs({s:sp.Symbol(f'v{i}') for i,s in enumerate(fs)},simultaneous=True);p=sp.Poly(e,*[sp.Symbol(f'v{i}') for i in range(len(fs))])
            c=p.primitive()[1];c=-c if c.LC()<0 else c;out.add(str(c.as_expr()))
        except Exception: pass
    return sorted(x for x in out if len(x)>6)
class Index:
    def __init__(s,items):          # {id: record}
        s.items=items;s.ids={x:[k for k in items if subj(k)==x] for x in('english','math')}
        s.body={k:body(v) for k,v in items.items()};s.g=defaultdict(list)
        for k in s.ids['english']:
            for t in grams(s.body[k],5): s.g[t].append(k)
        s.sq=[SQ(items[k]) for k in s.ids['math']];s.mk=[mask(x) for x in s.sq]
        s.ch=defaultdict(list)
        for k,v in items.items():
            c=choices(v)
            if len(c)==4: s.ch[(subj(k),'|'.join(c))].append(k)
        s.eq=defaultdict(list)
    def add_eq(s,cache): 
        for k in s.ids['math']:
            for e in cache.get(k,[]): s.eq[e].append(k)
    def hits(s,k,v,skip=()):
        out=[];sj=subj(k);b=body(v);c=choices(v);ck='|'.join(c)
        same=[o for o in s.ch.get((sj,ck),[]) if o!=k and o not in skip] if len(c)==4 else []
        if sj=='english':
            g=grams(b,5);cnt=Counter(o for t in g if len(s.g.get(t,()))<=30 for o in s.g.get(t,()) if o!=k and o not in skip)
            cand={o for o,_ in cnt.most_common(8)}|set(same[:5])
            for o in cand:
                share=cnt[o]/max(1,min(len(g),len(grams(s.body[o],5))));r=fuzz.token_sort_ratio(b,s.body[o]);cr=fuzz.ratio(ck,'|'.join(choices(s.items[o])))
                if share>=.5 or r>=88 and cr>=60: out.append(('BLOCK',o,f'shared 5-word runs {share:.0%}, text {r:.0f}, choices {cr:.0f}'))
                elif share>=.16 or cnt[o]>=9 or r>=80: out.append(('FLAG',o,f'shared 5-word runs {cnt[o]} ({share:.0%}), text {r:.0f}, choices {cr:.0f}'))
                elif o in same and not re.search(r'which choice completes the text with the most logical transition',norm(v.get('stem') or '')): out.append(('FLAG',o,'identical choice set'))
        else:
            q=SQ(v);mq=mask(q);n=s.ids['math'];L=len(q)
            for t,sc,i in process.extract(q,s.sq,scorer=fuzz.ratio,limit=4,score_cutoff=84):
                if n[i]!=k and n[i] not in skip: out.append(('BLOCK' if sc>=96 else 'FLAG',n[i],f'text {sc:.0f}'))
            for t,sc,i in process.extract(mq,s.mk,scorer=fuzz.ratio,limit=4,score_cutoff=90 if L>90 else 95):
                if n[i]!=k and n[i] not in skip and not any(h[1]==n[i] for h in out): out.append(('FLAG',n[i],f'number-masked template {sc:.0f}'))
            for o in same[:4]:
                r=fuzz.token_set_ratio(b,s.body[o])
                if r>=75: out.append(('FLAG',o,f'identical choices, text {r:.0f}'))
        return sorted(out)[:6]
def load_corpus():
    return {r['id']:r for n in('corpus','corpus-original') for r in rows(WK/f'{n}.jsonl')}
def drafts(exclude=None):
    """latest authored version of every slot of this batch"""
    X={}
    for d in DAYS:
        for p in sorted((WK/d/'draft').glob('*.json')) if (WK/d/'draft').exists() else []:
            if exclude and p.resolve()==Path(exclude).resolve(): continue
            try:
                for r in rj(p): X[f"{d}/{r['qid']}"]=r
            except Exception: pass
        for n in range(1,9):
            p=WK/f'{d}r{n}'/'draft.json'
            if p.exists():
                for r in rj(p): X[f"{d}/{r['qid']}"]=r
    cur=WK/'revise'/'current'                    # rewrites of the running round that are finished but not yet staged
    if cur.exists():
        for p in sorted((WK/'revise'/'out').glob(cur.read_text().strip()+'-*.json')):
            if exclude and p.resolve()==Path(exclude).resolve(): continue
            try:
                for r in rj(p): X[f"{r['day']}/{r['qid']}"]=r
            except Exception: pass
    return X
