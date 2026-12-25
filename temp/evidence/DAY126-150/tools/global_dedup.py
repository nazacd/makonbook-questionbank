"""global_dedup.py: compare every current item with the corpus and with every other item of this batch.
  screen DAY...  -> work/batch/near.json and work/batch/pairs/pNN.json (pairs to be read)
  apply          -> confirmed repeats become rewrite requests on the later slot; decisions kept in work/batch/judged.json"""
import sys,json,re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
import corpus as C,dedup as D,finalize as F
A=F.A;r=A.r;B=C.W
def items(days):
    out=[]
    for d in days:
        for q,v in F.latest(d).items():
            x=v['rec'];out.append(dict(id=f'{d}/{q}',passage=x['passage'],stem=x['stem'],choices=x['choices'],key=x['key'],unit=v['unit'],figures=[f['alt'] for f in x['figures']],skill=x['tags']['skill']))
    return out
def screen(days):
    I=items(days);bank=D.bank_index();a=bank.near(I,3);b=D.Index(I,bank.v).near(I,3);near={};pairs=[]
    done={tuple(k.split('~')) for k in (r.read_json(B/'judged.json') if (B/'judged.json').exists() else {})}
    corp={x['id']:x for x in C.load()} ;hist={}
    for x in C.load(): hist.setdefault(x['id'],[]).append(x)
    me={x['id']:x for x in I}
    # semantic pass: latent topics over question plus answer text, to catch repeats in other words
    from sklearn.decomposition import TruncatedSVD
    for sub in('english','math'):
        S=[x for x in I if sub in x['id']];K=[x for x in C.load() if sub in x['id'] and x['kind']=='live'];tx=lambda x:(D.eng(x) if sub=='english' else D.mathmask(x))+' '+str((x.get('choices') or {}).get(x.get('key'),'') if sub=='english' else ' '.join(x.get('figures') or []))
        v=TfidfVectorizer(sublinear_tf=True,ngram_range=(1,1) if sub=='english' else (1,3),stop_words='english' if sub=='english' else None,min_df=2);M=v.fit_transform([tx(x) for x in S+K]);Z=TruncatedSVD(200,random_state=0).fit_transform(M);Z/=np.linalg.norm(Z,axis=1,keepdims=True)+1e-9
        n=len(S);G=Z[:n]@Z.T
        for i,x in enumerate(S):
            G[i,i]=-1;j=int(np.argmax(G[i]));o=(S+K)[j];g=float(G[i,j])
            if g>=(.86 if sub=='english' else .93): b[x['id']].append(dict(prior=o['id'],text=round(g,3),choices=0,template=0,flags=['semantic']))
    for x in I:
        L=[dict(h,where='bank') for h in a[x['id']]]+[dict(h,where='batch') for h in b[x['id']]];eng='english' in x['id']
        for h in L:
            t=h['text'];read=bool(h['flags']) or (t>=.34 if eng else t>=.86)
            if eng and h['prior'].startswith(x['id'].split('/')[0]+'/') and t<.5 and h['flags'] in([],['choices']): read=False
            if read and not h['flags']: h['flags']=['near threshold']
            if read:
                k=tuple(sorted((x['id'],h['prior']))) if h['prior'] in me else (x['id'],h['prior'])
                if (k[0]+'@'+me[k[0]]['unit'],k[1]) not in done and k not in [p['k'] for p in pairs[-40:]]: pairs.append(dict(k=k,flags=h['flags'],x=x,o=me.get(h['prior']) or next((z for z in hist[h['prior']] if D.fuzz.ratio(D.mathmask(z),D.mathmask(x))>=0),None)))
        near[x['id']]=L
    r.write_json(B/'near.json',near);s=lambda z:{k:z[k] for k in('id','passage','stem','choices','key','figures')};u={}
    for p in pairs: u.setdefault(p['k'],p)
    P=[dict(later=max(p['x'],p['o'],key=lambda z:(z['id'] in me,int(re.search(r'\d+',z['id'])[0]),z['id']))['id'],flags=p['flags'],new=s(p['x']),other=s(p['o'])) for p in u.values()]
    d=B/'pairs';d.mkdir(exist_ok=True);[q.unlink() for q in d.glob('*.json')]
    for i in range(0,len(P),30): r.write_json(d/f'p{i//30+1:02d}.json',P[i:i+30])
    print(len(I),'items;',len(P),'pairs to read in',-(-len(P)//30),'files; math',sum('math' in p['later'] for p in P))
def apply():
    J=r.read_json(B/'judged.json') if (B/'judged.json').exists() else {};todo={};n=0
    for p in sorted((B/'pairs').glob('p*.json')):
        v=p.with_name(p.stem.replace('p','v')+'.json');V=r.read_json(v);P=r.read_json(p)
        assert len(V)==len(P),v
        for a,b in zip(P,V):
            assert b['new']==a['new']['id'] and b['other']==a['other']['id'],(v,b);u=F.latest_unit(a['new']['id']);J[f"{a['new']['id']}@{u}~{a['other']['id']}"]=dict(decision=b['decision'],reason=b['reason'],flags=a['flags'])
            if b['decision']=='repeat': todo[a['later']]=f"repeats {a['other']['id'] if a['later']==a['new']['id'] else a['new']['id']}: {b['reason']}";n+=1
    r.write_json(B/'judged.json',J);U=set()
    for i,why in todo.items():
        u=F.latest_unit(i);U.add(u);p=A.W(u)/'rewrite.json';e=r.read_json(p) if p.exists() else {};e[i.split('/')[1]]='similarity check: '+why;r.write_json(p,e)
    for u in sorted(U): A.revise(u)
    [q.unlink() for q in (B/'pairs').glob('*.json')];print(n,'repeats on',len(todo),'slots; units',json.dumps(sorted(A.nxt(u) for u in U)))
if __name__=='__main__': screen(sys.argv[2:]) if sys.argv[1]=='screen' else apply()
