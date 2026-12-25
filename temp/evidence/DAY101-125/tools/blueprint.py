"""blueprint.py : the 25-form manifest (skill, difficulty, type, key letter, visual, context territory per slot).
Rates and positions come from the skill histogram of the 98 root DAYs that carry tags. Deterministic."""
import random
from collections import Counter,defaultdict
from common import *
from territories import ENG,MATH
R=random.Random('Ulugbek-DAY101-125')
bank=[]
for d in range(1,101):
    p=ROOT/f'DAY{d}/questions.jsonl'
    if p.exists(): bank+=[r for r in rows(p) if r.get('tags')]
nd=len(bank)//98
TARGET={'english-m1':({'Information and Ideas':8,'Craft and Structure':7,'Expression of Ideas':6,'Standard English Conventions':6},(14,12,1)),
 'english-m2':({'Information and Ideas':8,'Craft and Structure':7,'Expression of Ideas':6,'Standard English Conventions':6},(9,14,4)),
 'math-m1':({'Algebra':8,'Advanced Math':7,'Geometry and Trigonometry':4,'Problem-Solving and Data Analysis':3},(14,7,1)),
 'math-m2':({'Algebra':7,'Advanced Math':8,'Geometry and Trigonometry':4,'Problem-Solving and Data Analysis':3},(10,9,3))}
ORDER=['Words in Context','Text Structure and Purpose','Cross-Text Connections','Central Ideas and Details','Command of Evidence (Textual)','Command of Evidence (Quantitative)','Inferences','Boundaries','Form, Structure, and Sense','Transitions','Rhetorical Synthesis']
def alloc(mod):
    """per form skill counts: domain totals follow TARGET with +-1 moves, skills follow bank rates"""
    dom,_=TARGET[mod];subj,m=mod.split('-');X=[r for r in bank if r['source']['subject']==subj and r['source']['module'][-1]==m[1]]
    rate=Counter((r['tags']['domain'],r['tags']['skill']) for r in X);T={}
    for d,n in dom.items():
        ks=[k for k in rate if k[0]==d];s=sum(rate[k] for k in ks)
        ex={k:rate[k]/s*n*25 for k in ks};fl={k:max(1,int(v)) for k,v in ex.items()}
        for k in sorted(ks,key=lambda k:fl[k]-ex[k])[:max(0,n*25-sum(fl.values()))]: fl[k]+=1
        while sum(fl.values())>n*25: k=max(fl,key=lambda k:fl[k]-ex[k] if fl[k]>1 else -9);fl[k]-=1
        T.update(fl)
    size=27 if subj=='english' else 22;forms=[Counter() for _ in range(25)]
    for k,n in sorted(T.items(),key=lambda x:-x[1]):    # spread evenly with a random phase
        ph=R.random();slots=sorted({0:0});c=[int((f+1)*n/25+ph)-int(f*n/25+ph) for f in range(25)]
        o=list(range(25));R.shuffle(o)
        for f in range(25): forms[o[f]][k]+=c[f]
    for _ in range(5000):                                 # repair sizes by moving one slot at a time
        hi=max(range(25),key=lambda f:sum(forms[f].values()));lo=min(range(25),key=lambda f:sum(forms[f].values()))
        if sum(forms[hi].values())==size==sum(forms[lo].values()): break
        dh=Counter();dl=Counter()
        for k,v in forms[hi].items(): dh[k[0]]+=v
        for k,v in forms[lo].items(): dl[k[0]]+=v
        c=[k for k,v in forms[hi].items() if v>0 and v>=forms[lo][k]] or [k for k,v in forms[hi].items() if v>0]
        k=max(c,key=lambda k:(dh[k[0]]-dom[k[0]])-(dl[k[0]]-dom[k[0]])+R.random()*.5+(forms[hi][k]-forms[lo][k])*.3)
        forms[hi][k]-=1;forms[lo][k]+=1
    dc=lambda f:Counter({d:sum(v for k,v in forms[f].items() if k[0]==d) for d in dom})
    for _ in range(4000):                                 # keep every domain within 1 of its target
        bad=[(f,d) for f in range(25) for d in dom if abs(dc(f)[d]-dom[d])>1]
        if not bad: break
        f,d=R.choice(bad);s1=1 if dc(f)[d]>dom[d] else -1
        cand=[(g,e) for g in range(25) if g!=f and (dc(g)[d]-dom[d])*s1<=0 for e in dom if e!=d and (dc(f)[e]-dom[e])*s1<=0 and (dc(g)[e]-dom[e])*s1>=0]
        if not cand: cand=[(g,e) for g in range(25) if g!=f and (dc(g)[d]-dom[d])*s1<=0 for e in dom if e!=d and (dc(f)[e]-dom[e])*s1<=0]
        if not cand: continue
        g,e=R.choice(cand);hi,lo=(f,g) if s1>0 else (g,f)
        k1=[k for k in forms[hi] if k[0]==d and forms[hi][k]>0];k2=[k for k in forms[lo] if k[0]==e and forms[lo][k]>0]
        if not k1 or not k2: continue
        x=max(k1,key=lambda k:forms[hi][k]-forms[lo][k]+R.random()*.1);y=max(k2,key=lambda k:forms[lo][k]-forms[hi][k]+R.random()*.1)
        forms[hi][x]-=1;forms[lo][x]+=1;forms[lo][y]-=1;forms[hi][y]+=1
    return forms
def counts(mod,f):
    e,m,h=TARGET[mod][1];j=[(0,0,0),(1,-1,0),(-1,1,0),(0,0,0),(-1,0,1) if h<4 else (0,1,-1)][f%5];return [e+j[0],m+j[1],h+j[2]]
def wsample(items,w,n):
    out=[]
    items=list(items)
    for _ in range(n):
        x=R.choices(items,[w(i)+.01 for i in items])[0];out.append(x);items.remove(x)
    return out
man={}
FIGSK={'Linear functions':'graph','Nonlinear functions':'graph','Linear equations in two variables':'graph','Systems of two linear equations in two variables':'graph','Linear inequalities in one or two variables':'graph',
 'Lines, angles, and triangles':'geometry','Right triangles and trigonometry':'geometry','Area and volume':'geometry','Circles':'geometry','Two-variable data: models and scatterplots':'scatterplot',
 'One-variable data: distributions and measures of center and spread':'chart','Probability and conditional probability':'table'}
for mod in TARGET:
    subj,m=mod.split('-');X=[r for r in bank if r['source']['subject']==subj and r['source']['module'][-1]==m[1]]
    pos=defaultdict(Counter);dif=defaultdict(Counter);sd=defaultdict(Counter);gr=Counter();gs=Counter();tot=Counter()
    for r in X:
        n=r['source']['number'];s=r['tags']['skill'];pos[s][n]+=1;dif[n][r['tags']['difficulty']]+=1;sd[s][r['tags']['difficulty']]+=1;tot[s]+=1
        if r['type']=='grid_in': gr[n]+=1;gs[s]+=1
    size=27 if subj=='english' else 22
    for f,al in enumerate(alloc(mod)):
        sk=[k for k,v in al.items() for _ in range(v)];day=DAYS[f]
        if subj=='english': sk.sort(key=lambda k:ORDER.index(k[1]));
        else:
            best=None
            for _ in range(60):
                o=[None]*size;left=sk[:];R.shuffle(left)
                for n in range(1,size+1):
                    c=[k for k in left if n==1 or k[1]!=o[n-2][1]] or left
                    k=R.choices(c,[pos[k[1]][n]/tot[k[1]]+.004 for k in c])[0];o[n-1]=k;left.remove(k)
                sc=sum(pos[k[1]][n+1]/tot[k[1]] for n,k in enumerate(o))-sum(o[i][1]==o[i+1][1] for i in range(size-1))
                if best is None or sc>best[0]: best=(sc,o)
            sk=best[1]
        if subj=='english':       # boundaries and form questions are interleaved
            a=[i for i,k in enumerate(sk) if k[0]=='Standard English Conventions'];v=[sk[i] for i in a];R.shuffle(v)
            for i,k in zip(a,v): sk[i]=k
        e,md,h=counts(mod,f);N=list(range(1,size+1))
        W=lambda n,D:(dif[n][D]/nd+.02)*(sd[sk[n-1][1]][D]/tot[sk[n-1][1]]+.05)
        hs=wsample(N,lambda n:W(n,'hard')**1.3,h);es=wsample([n for n in N if n not in hs],lambda n:(W(n,'easy')/W(n,'medium'))**1.2,e)
        D={n:'hard' if n in hs else 'easy' if n in es else 'medium' for n in N}
        g=set() if subj=='english' else set(wsample([n for n in N],lambda n:gr[n]/nd*(gs[sk[n-1][1]]/tot[sk[n-1][1]]+.05),6+(f%5==1)-(f%5==3)))
        mc=[n for n in N if n not in g];base='ABCD'*7
        ls=R.sample('ABCD',4);keys=[ls[i%4] for i in range(len(mc))]
        for _ in range(500):
            R.shuffle(keys)
            if not any(keys[i]==keys[i+1]==keys[i+2] for i in range(len(keys)-2)): break
        K=dict(zip(mc,keys));vis={}
        if subj=='math':
            want=3 if m=='m1' else (3 if f%5<2 else 2)
            for n in N:
                if sk[n-1][1]=='Two-variable data: models and scatterplots': vis[n]='scatterplot' if R.random()<.8 else 'table'
            c=[n for n in N if n not in vis and sk[n-1][1] in FIGSK and FIGSK[sk[n-1][1]]!='table'];R.shuffle(c)
            c.sort(key=lambda n:-({'graph':1.0,'geometry':1.1,'chart':.8}[FIGSK[sk[n-1][1]]]*R.random()))
            while sum(v!='table' for v in vis.values())<want and c:
                n=c.pop(0);vis[n]=FIGSK[sk[n-1][1]]
            for n in N:
                if n not in vis and sk[n-1][1]=='Probability and conditional probability' and R.random()<.7: vis[n]='table'
            t=[n for n in N if n not in vis and sk[n-1][1] in('Linear functions','Nonlinear functions','One-variable data: distributions and measures of center and spread')]
            if not any(v=='table' for v in vis.values()) and t: vis[R.choice(t)]='table'
        else:
            q=[n for n in N if sk[n-1][1]=='Command of Evidence (Quantitative)']
            for n in q: vis[n]=R.choices(['table','bar chart','line graph'],[.68,.22,.10])[0]
        for n in N:
            qid=f'{mod}-{n:02d}'
            man[f'{day}/{qid}']=dict(day=day,qid=qid,number=n,module=mod,domain=sk[n-1][0],skill=sk[n-1][1],difficulty=D[n],type='grid_in' if n in g else 'mcq',key_letter=K.get(n),visual=vis.get(n),
             csv_id=910000000+int(day[3:])*1000+n+{'english-m1':0,'english-m2':27,'math-m1':54,'math-m2':76}[mod],design_seed=f'Ulugbek/{day}/{mod}/{n:02d}')
# context territories: every English slot owns one territory (at most ~13 uses in the batch, never twice in a form)
def assign(slots,terr):
    use=Counter();inform=defaultdict(set);bysk=defaultdict(Counter)
    for k in slots:
        s=man[k];c=[t for t in terr if t not in inform[s['day']]]
        t=min(c,key=lambda t:(bysk[s['skill']][t],use[t],R.random()));s['territory']=t;use[t]+=1;inform[s['day']].add(t);bysk[s['skill']][t]+=1
    return use
en=[k for k in man if 'english' in k];R.shuffle(en);u=assign(en,ENG)
ma=[k for k in man if 'math' in k];R.shuffle(ma);u2=assign(ma,MATH)
used={}
for d in(1,):
    ids={r['source'].get('csv_id') for r in bank};assert not ids&{s['csv_id'] for s in man.values()} and len({s['csv_id'] for s in man.values()})==2450
order=sorted(man,key=lambda k:man[k]['csv_id']);wj(EV/'manifest.json',{k:man[k] for k in order})
for mod in TARGET:
    S=[s for s in man.values() if s['module']==mod];print(mod,len(S)/25,{k:round(v/25,2) for k,v in Counter(s['domain'] for s in S).items()},{k:round(v/25,2) for k,v in Counter(s['difficulty'] for s in S).items()},Counter(s['type'] for s in S),Counter(s['key_letter'] for s in S),Counter(s['visual'] for s in S))
    print('   per-form domain range',{d:(min(c),max(c)) for d in TARGET[mod][0] for c in [[sum(s['domain']==d and s['day']==y for s in S) for y in DAYS]]})
    print('   ',Counter(s['skill'] for s in S).most_common())
print('territory use',min(u.values()),max(u.values()),min(u2.values()),max(u2.values()),len(ENG),len(MATH))
