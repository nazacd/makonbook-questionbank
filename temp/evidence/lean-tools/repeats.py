"""repeats.py : repeats found by script. English: same subject (TF-IDF cosine of the texts); Math: same numbers, answer and skill, or same text apart from numbers.
  repeats.py            compare all drafts of the batch with DAY101 and later and with each other; write the later one of each pair to work/edit/DAYxxx-{repeat,math}.out.json for the repair round
Library: near(items) used by lint.py on one writer's file."""
from collections import defaultdict
from common import *
import screen
EN_CUT=.45   # calibrated on DAY176-200: from here on pairs share their subject
def words(v): return screen.body(v)+' '+' '.join((v.get('choices') or {}).values())
def day(k): return int(re.match(r'DAY(\d+)',k)[1])
def sig(v,skill):
    n=sorted(re.findall(r'\d+(?:\.\d+)?',full(v,alt=True).replace('{,}','').replace(',','')))
    return (tuple(n),screen.nn((v.get('choices') or {}).get(v.get('key'),v.get('key'))),skill) if len(n)>=3 else None
def old():
    import glob
    return {k:v for f in glob.glob(str(ROOT/'DAY*/questions.jsonl')) if int(Path(f).parent.name[3:])>100 and Path(f).parent.name not in DAYS for r in rows(f) for k,v in [(Path(f).parent.name+'/'+r['qid'],dict({z:r.get(z) for z in('passage','stem','question','choices')},key=r['bank_key'],skill=(r.get('tags') or {}).get('skill')))]}
def pairs(new,past,cut=EN_CUT):
    """[(new id, other id, reason)]; within the batch only the later item is listed"""
    from sklearn.feature_extraction.text import TfidfVectorizer
    out=[];E=[k for k in new if 'english' in k];P=[k for k in past if 'english' in k]
    if E:
        V=TfidfVectorizer(stop_words='english',sublinear_tf=True,token_pattern=r'[a-z]{4,}',max_df=.02 if len(P)>500 else 1.0);X=V.fit_transform([words(past[k]) for k in P]+[words(new[k]) for k in E]);N=len(P)
        S=(X[N:]@X.T).tocsr()
        for i,k in enumerate(E):
            r=S.getrow(i);best=max(((c,j) for c,j in zip(r.data,r.indices) if j<N+i),default=(0,0))
            if best[0]>=cut: out.append((k,(P+E)[best[1]],f'same subject ({best[0]:.2f})'))
    D={}
    for Q,isnew in((past,0),(new,1)):
        for k,v in Q.items():
            if 'math' not in k: continue
            s=sig(v,v.get('skill'))
            if not s: continue
            if isnew and s in D: out.append((k,D[s],'same numbers, answer and skill'))
            D.setdefault(s,k)
    return out
if __name__=='__main__':
    new=screen.drafts();new={k:dict(v,key=v.get('key')) for k,v in new.items()};by=defaultdict(list);ps=pairs(new,old())
    for k,o,why in ps: by[(k.split('/')[0],'math' if 'math' in k else 'repeat')].append(dict(qid=k.split('/')[1],kind='twin',detail=f'{why} as {o}.',fix='Keep the skill and the key letter. Math: change the numbers (figure included) so that the data and the answer differ. Reading and Writing: move the text to another subject in the same area.'))
    for (d,t),x in by.items(): wj(WK/'edit'/f'{d}-{t}.out.json',x)
    print(len(new),'drafts;',len(ps),'repeats');[print('  ',*p) for p in ps]
