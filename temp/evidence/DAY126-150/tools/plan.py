"""plan.py: the machine-readable blueprint of all forms. Deterministic. Writes work/batch/plan.json and the brief jobs."""
import json,random,sys,collections
from pathlib import Path
import corpus as C
sys.path.insert(0,str(C.ROOT/'tools'));import review as r
DAYS=range(126,151);ND=len(DAYS);rnd=random.Random('Asadbek|DAY126-150')
DOM={s:d for x in r.TAXONOMY.values() for d,l in x.items() for s in l};SUB={s:k for k,x in r.TAXONOMY.items() for l in x.values() for s in l}
WIC,TSP,CTC,CID,CET,CEQ,INF,BND,FSS,TRN,RS='Words in Context|Text Structure and Purpose|Cross-Text Connections|Central Ideas and Details|Command of Evidence (Textual)|Command of Evidence (Quantitative)|Inferences|Boundaries|Form, Structure, and Sense|Transitions|Rhetorical Synthesis'.split('|')
L1,LF,L2,LS,LI='Linear equations in one variable|Linear functions|Linear equations in two variables|Systems of two linear equations in two variables|Linear inequalities in one or two variables'.split('|')
NF,NE,EE='Nonlinear functions|Nonlinear equations in one variable and systems of equations in two variables|Equivalent expressions'.split('|')
RT,PC,OV,TV,PR,MO,SC=r.TAXONOMY['math']['Problem-Solving and Data Analysis'];AV,LA,TR,CI=r.TAXONOMY['math']['Geometry and Trigonometry']
AVG={'english-m1':{WIC:4.35,TSP:2.55,CTC:.35,CID:1.9,CEQ:2.15,CET:1.75,INF:1.85,BND:3.1,FSS:2.85,TRN:2.5,RS:3.65},
 'english-m2':{WIC:4.15,TSP:1.9,CTC:.95,CID:1.3,CEQ:1.35,CET:2.25,INF:2.9,BND:3.5,FSS:2.65,TRN:2.8,RS:3.25},
 'math-m1':{EE:1.3,NE:1.85,NF:3.5,L1:1.85,L2:1.55,LF:2.5,LI:.8,LS:1.45,AV:.9,CI:.85,LA:1.05,TR:1.0,SC:.08,MO:.3,OV:.55,PC:.7,PR:.4,RT:.8,TV:.57},
 'math-m2':{EE:1.65,NE:2.6,NF:3.25,L1:1.65,L2:1.2,LF:2.35,LI:.95,LS:1.2,AV:1.15,CI:.7,LA:1.15,TR:.7,SC:.12,MO:.3,OV:.75,PC:.95,PR:.2,RT:.9,TV:.38}}
DOMT={'english-m1':{'Information and Ideas':8,'Craft and Structure':7,'Expression of Ideas':6,'Standard English Conventions':6},'math-m1':{'Algebra':8,'Advanced Math':7,'Geometry and Trigonometry':4,'Problem-Solving and Data Analysis':3},'math-m2':{'Algebra':7,'Advanced Math':8,'Geometry and Trigonometry':4,'Problem-Solving and Data Analysis':3}};DOMT['english-m2']=DOMT['english-m1']
DIFF={'english-m1':(14,12,1),'english-m2':(9,14,4),'math-m1':(14,7,1),'math-m2':(10,9,3)}
# chance weights (easy, medium, hard) by skill, from the bank's tags
W={WIC:(5,4,1),TSP:(3,6,1),CTC:(1,6,3),CID:(5,4,1),CET:(3,5,2),CEQ:(5,5,.6),INF:(2,6,3),BND:(3,6,1.2),FSS:(5,4,.6),TRN:(5,4,.6),RS:(7,3,.1),
 EE:(6,3,1.2),NE:(2.5,5,3),NF:(5,4,1.5),L1:(7,2.5,.2),L2:(6,4,.3),LF:(8,2,.1),LI:(6,4,.4),LS:(4.5,4.5,.8),AV:(4.5,4.5,1),CI:(3,5.5,1.4),LA:(5.5,3.3,1.2),TR:(3,5.5,1.2),SC:(2,6,0),MO:(6,3,0),OV:(5,4.5,.5),PC:(5.5,4,.4),PR:(7,2.5,0),RT:(6,3.5,.1),TV:(6,3.5,.4)}
GRID={EE:.2,NE:.4,NF:.25,L1:.35,L2:.32,LF:.3,LI:.12,LS:.27,AV:.38,CI:.32,LA:.27,TR:.32,SC:0,MO:0,OV:.2,PC:.42,PR:.15,RT:.42,TV:.05}
FIG={EE:0,NE:.06,NF:.13,L1:0,L2:.13,LF:.12,LI:.16,LS:.07,AV:.14,CI:.12,LA:.43,TR:.4,SC:0,MO:0,OV:.24,PC:0,PR:0,RT:0,TV:.85}
TAB={NF:.05,L2:.08,LF:.1,OV:.3,PC:.05,PR:.5,TV:.05,AV:.03}
SCENE=['plant biology','geology','architecture','theater','food distribution','sports science','materials engineering','urban planning','textiles and dyeing','ocean and coast','astronomy','music and sound','ceramics and glass','libraries and archives','railways and bridges','insects and pollination','soil and farming','photography and film','languages and writing systems','water systems','birds and migration','furniture and woodworking','public health','weather and climate','maps and surveying','dance','printing and books','mushrooms and fungi','economics of markets','board games and puzzles','archaeology','energy','museums','rivers and lakes','cognitive psychology','street art and murals','baking and cooking','forestry','satellites and sensors','law and civic life','sculpture','caves','fisheries','fashion and costume','education','bicycles and transit','fermentation','mathematics history','radio and broadcasting','mountains and glaciers']
V={ # subtype lanes per skill; every brief planner sees one lane, so two forms can only collide inside a lane that one planner controls
 WIC:['fill the blank, literary or arts context']*2+['fill the blank, science context']*3+['fill the blank, history or social-science context']*3+['"As used in the text, what does the word X most nearly mean?" with X underlined in an ORIGINAL literary passage']*2,
 TSP:['main purpose of an informational text','overall structure of an informational text','function of an underlined sentence in an informational text','main purpose or structure of an ORIGINAL poem or prose-fiction excerpt','function of an underlined portion in an ORIGINAL fiction or memoir-style excerpt','function of an underlined sentence in a humanities argument'],
 CTC:['how the author of Text 2 would respond to a specific claim in Text 1','a point on which both authors would agree','how Text 2 qualifies or explains the finding in Text 1','how a described researcher in Text 2 would view the method in Text 1'],
 CID:['main idea of an informational text','main idea of an ORIGINAL prose-fiction or poem excerpt','detail question: according to the text, what is true about X','detail question: why or how, stated in an ORIGINAL fiction excerpt or informational text'],
 CET:['which finding, if true, would most directly support the hypothesis','which finding, if true, would most directly weaken the claim','which quotation from an invented, clearly fictional original work best illustrates a stated claim about a character or speaker (quotations are choices; the work is described as an original short story or poem with an invented title and NO author named)','which statement, if true, best supports an underlined claim in a humanities or history text'],
 CEQ:['complete a statement with data from the visual','which choice best describes data that support the claim','which choice uses data to weaken or qualify the claim','use data from the visual to complete an example'],
 INF:['complete the text: resolve an apparent contradiction','complete the text: implication of a scientific mechanism','complete the text: implication for a historical or archaeological method','complete the text: limit on what a result shows (confound, sample, measurement)','complete the text: economic or social reasoning','complete the text: eliminate one of two explanations'],
 BND:['two independent clauses: period/semicolon vs comma splice','colon or dash introducing an explanation or list','nonessential element set off by paired commas/dashes/parentheses','restrictive title or name with no commas','supplement at sentence end','subordinate clause or participial phrase joined to a main clause','coordinating conjunction and comma','no punctuation between subject and verb, verb and object or preposition and object','semicolon with conjunctive adverb placed in first or second clause','items in a complex list; question vs statement; indirect question'],
 FSS:['subject-verb agreement with intervening words','verb tense and aspect in context','pronoun-antecedent agreement or pronoun case','possessive vs plural nouns','modifier placement (dangling modifier; choices are whole clauses)','finite vs nonfinite verb forms','its/their/whose/who and similar forms','agreement in inverted or compound-subject sentences'],
 TRN:['contrast or concession','cause and result','addition or similarity','example or specification','sequence or time','restatement, summary or conclusion','alternative, unexpected or intensifying relation (e.g. instead, in fact, still)'],
 RS:['emphasize a similarity','emphasize a difference','introduce a person or work to an audience unfamiliar with it','present an aim or a method of a hypothetical or generic study','present a finding or conclusion','explain an advantage or use','describe a time, place, size or order','make a generalization or give an example','introduce to an audience ALREADY familiar with the subject'],
 L1:['word problem: fee plus rate','equation with variables on both sides','distribution or fractional coefficients','value of an EXPRESSION rather than the variable','no-solution / infinitely-many-solutions parameter','word problem with a total split in unequal parts','work backwards or age/mixture setting','equation with unusual structure solved by spotting a common factor'],
 LF:['interpret slope or intercept in context','evaluate or solve for input','build equation from two data points in context','function from a table','graph reading or graph choice','function with composition such as f(x+a) or f(2x)','unit change of input','rate of change comparison or decreasing linear model','f(a)=b conditions with unknown constant'],
 L2:['parallel or perpendicular line','slope or intercept from an equation or a graph','two-quantity context equation ax+by=c: solve or interpret','equation from a graph or table','intercepts and enclosed or relational property','point on a line with an unknown coordinate','translate a line'],
 LS:['context with two unknown quantities','solve and give one coordinate or a combination','number of solutions with parameter','choose the system that models a situation','graph intersection','fraction-coefficient system','system with table or line given by points'],
 LI:['context to inequality model','largest or smallest integer value','which point satisfies a system','graph of half-plane or system','compound range in context','table of solutions','two-constraint budget and capacity'],
 NF:['exponential growth or decay model, interpret a constant','quadratic in context: maximum, height, interpretation','vertex form or minimum of a quadratic','exponential from two values or a table','function transformation','polynomial zeros, factors or graph intercepts','rational or radical function evaluation or domain','composition or evaluate with substitution','rewrite exponential for another time unit','graph reading of a nonlinear function','quadratic with an unknown constant and symmetry','percent change to exponential base','absolute value function','compare intercepts of related functions'],
 NE:['quadratic solved by factoring or formula','discriminant and number of real solutions','linear-quadratic system','radical equation with extraneous root','rational equation','absolute value equation','sum or product of roots','solve formula for a variable','quadratic in form such as substitution u=...','system by graph','quadratic context question','equation with parameter and exactly one solution','exponential equation with common base'],
 EE:['factor or expand polynomial','rational exponents and radicals','combine rational expressions','identify unknown coefficient by matching','common factor or grouping','difference of squares or perfect square structure','rewrite to reveal a feature','sum/difference of polynomials','polynomial division or remainder/factor'],
 RT:['unit conversion, one or two step','proportional scaling in context','density or concentration','rate with area or volume units','ratio parts of a whole','speed/work combined','scale map or model'],
 PC:['percent of a quantity','percent increase or decrease','successive percent changes','reverse percent: original value','percent of a percent or subgroup','percent greater than, expressed with an algebraic factor','tax/tip/discount in an unusual setting'],
 OV:['mean with a missing or changed value','median from a frequency table or list','compare standard deviation or spread of two sets','effect of outlier or added value','histogram/dot plot/box plot reading','mean of combined groups','range or quartile reasoning'],
 TV:['line of best fit: predict or read','slope interpretation of best fit','linear vs exponential model choice','equation of best fit','residual: actual minus predicted count or size','describe association'],
 PR:['two-way table conditional','simple probability with complement','probability to count','two-way table with unknown cell','geometric or list-based probability'],
 MO:['interpret margin of error interval','estimate population count from sample','effect of sample size','population to which results generalize'],
 SC:['random assignment and causation','what random sampling permits','flaw in study design or appropriate conclusion'],
 AV:['volume of cylinder/cone/sphere/prism in context','scale factor effect on area or volume','area of composite plane figure','surface area','solve for a dimension','volume difference or displacement','density with volume'],
 LA:['parallel lines and transversal','triangle angle sum with algebra','exterior angle or isosceles triangle','similar triangles length','congruence or similarity criterion','vertical/supplementary angles','polygon angles','triangle in nested or intersecting configuration'],
 TR:['Pythagorean theorem in context','sine/cosine/tangent ratio','cofunction identity','special right triangles 30-60-90/45-45-90','similar right triangles share trig ratios','trig to find a length','area or perimeter with a special triangle'],
 CI:['equation of a circle: center or radius','complete the square','arc length or sector area','radian/degree measure','inscribed or central angle','tangent line and radius','point position relative to a circle or translated circle']}
def counts(mod):
    A=AVG[mod];N=27 if mod[0]=='e' else 22;best=None
    tot={s:round(v*ND) for s,v in A.items()};d=N*ND-sum(tot.values());ks=sorted(A,key=lambda s:-A[s]);i=0
    while d: tot[ks[i%len(ks)]]+=1 if d>0 else -1;d-=1 if d>0 else -1;i+=1
    # start from near-even spreads, then swap between forms until each form has N items and domains stay within 1-2 of target
    F=[collections.Counter() for _ in DAYS]
    for s,t in tot.items():
        o=list(range(ND));rnd.shuffle(o)
        for j in range(t): F[o[j%ND]][s]+=1
    def cost():
        c=0
        for f in F:
            c+=20*abs(sum(f.values())-N)
            for d,t in DOMT[mod].items(): c+=max(0,abs(sum(v for s,v in f.items() if DOM[s]==d)-t)-1)*4+abs(sum(v for s,v in f.items() if DOM[s]==d)-t)*.3
        for s in A:
            for f in F: c+=max(0,abs(f[s]-A[s])-1.01)*3
        return c
    cur=cost()
    for _ in range(9000):
        s=rnd.choice(ks);a,b=rnd.sample(range(ND),2)
        if not F[a][s]: continue
        F[a][s]-=1;F[b][s]+=1;c=cost()
        if c<=cur: cur=c
        else: F[a][s]+=1;F[b][s]-=1
    assert all(sum(f.values())==N for f in F),mod
    return F
def pick_diff(skills,mod):
    e,m,h=DIFF[mod];j=rnd.choice([-1,0,0,1]);k=rnd.choice([0,0,0,1]) if mod in('english-m1','math-m1') else rnd.choice([-1,0,0,1]);e+=j;h+=k;m=len(skills)-e-h
    out={};left=list(range(len(skills)))
    for name,x,c in(('hard',h,2),('easy',e,0)):
        for _ in range(x):
            i=rnd.choices(left,[W[skills[z]][c]/sum(W[skills[z]])+1e-3 for z in left])[0];out[i]=name;left.remove(i)
    for i in left: out[i]='medium'
    return [out[i] for i in range(len(skills))]
def letters(k):
    base=(list('ABCD')*(k//4+1));x=list('ABCD');rnd.shuffle(x);L=base[:k//4*4]+x[:k%4]
    while True:
        rnd.shuffle(L)
        if not any(L[i]==L[i+1]==L[i+2] for i in range(k-2)): return L[:]
P=[]
ORD=[WIC,TSP,CTC,CID,CEQ,CET,INF,'SEC',TRN,RS]
for mod in AVG:
    F=counts(mod);eng=mod[0]=='e'
    for di,d in enumerate(DAYS):
        sk=[s for s,c in F[di].items() for _ in range(c)];rnd.shuffle(sk);df=pick_diff(sk,mod);rank={'easy':0,'medium':1,'hard':2}
        it=list(zip(sk,df))
        if eng:
            pos=lambda s:ORD.index('SEC' if s in(BND,FSS) else s)+(rnd.choice([0,0,1]) if s==CEQ else 0)
            it=[x for _,_,_,x in sorted((pos(s),rank[q]*.6+rnd.random() if s!=CTC else 0,i,(s,q)) for i,(s,q) in enumerate(it))]
        else: it=[x for _,_,x in sorted((rank[q]*.75+rnd.random()*1.0,i,(s,q)) for i,(s,q) in enumerate(it))]
        n=len(it);types=['mcq']*n;vis=['none']*n
        if not eng:
            g=6+rnd.choice([-1,0,0,1]);left=[i for i in range(n)]
            for _ in range(g): i=rnd.choices(left,[GRID[it[z][0]]*(1.25 if z>n/2 else .85)+1e-9 for z in left])[0];types[i]='grid_in';left.remove(i)
            for i,(s,q) in enumerate(it):
                u=rnd.random();vis[i]='figure' if u<FIG[s] else 'table' if u<FIG[s]+TAB.get(s,0) else 'none'
        else:
            for i,(s,q) in enumerate(it):
                if s==CEQ: vis[i]='figure' if rnd.random()<.42 else 'table'
        L=iter(letters(types.count('mcq')));h=(n+1)//2
        for i,(s,q) in enumerate(it):
            num=i+1;P.append(dict(id=f'DAY{d}/{mod}-{num:02d}',day=f'DAY{d}',qid=f'{mod}-{num:02d}',module=mod,number=num,batch=f'{mod}-{"a" if i<h else "b"}',seed=f'Asadbek|DAY{d}|{mod}|{num:02d}',domain=DOM[s],skill=s,difficulty=q,type=types[i],key_letter=next(L) if types[i]=='mcq' else None,visual=vis[i]))
by=collections.defaultdict(list)
for p in P: by[p['skill']].append(p)
jobs=[]
for s,l in by.items():
    rnd.shuffle(l);lanes=V[s];sc=SCENE[:];rnd.shuffle(sc);sc=sorted(sc,key=lambda x:rnd.random()-(1.2 if x in SCENE[:8] else 0))
    for i,p in enumerate(l): p['lane']=lanes[i%len(lanes)];p['context']=sc[(i*7+i//50)%len(sc)]
    if s in(TV,): 
        for p in l:
            if p['lane'] in('line of best fit: predict or read','equation of best fit','residual: actual minus predicted count or size','describe association') and p['visual']=='none': p['visual']='figure'
    if s==LI:
        for p in l:
            if p['lane']=='graph of half-plane or system' and p['visual']=='none': p['visual']='figure'
    k=max(1,round(len(l)/42));eng=SUB[s]=='english'
    l.sort(key=lambda p:((p['context'],p['id']) if eng else (p['lane'],p['id'])));size=-(-len(l)//k)
    for j in range(k): jobs.append(dict(skill=s,part=j+1,of=k,slots=l[j*size:(j+1)*size]))
B=C.W;(B/'brief-in').mkdir(parents=True,exist_ok=True);(B/'briefs').mkdir(exist_ok=True)
import re
bank=collections.defaultdict(collections.Counter)
for x in C.load():
    if x['skill'] and SUB.get(x['skill'])=='math': bank[x['skill']][re.sub(r'\d+(\.\d+)?','#',re.sub(r'\s+',' ',C.text(x)))[:150]]+=1
names=[]
for i,j in enumerate(jobs):
    n=f'b{i+1:02d}';names.append(n);sl=[{k:p[k] for k in('id','difficulty','type','visual','lane','context')} for p in j['slots']]
    (B/'brief-in'/f'{n}.json').write_text(json.dumps(dict(skill=j['skill'],part=f"{j['part']} of {j['of']}",overused_in_bank=[t for t,c in bank[j['skill']].most_common(45) if c>1],slots=sl),ensure_ascii=False,indent=0))
    for p in j['slots']: p['brief_job']=n
P.sort(key=lambda p:(p['day'],p['module'],p['number']));(B/'plan.json').write_text(json.dumps(P,ensure_ascii=False,indent=0))
print(len(P),len(names),[(j['skill'][:18],len(j['slots'])) for j in jobs])
for m in AVG:
    x=[p for p in P if p['module']==m];print(m,{k:round(v/ND,2) for k,v in collections.Counter(p['difficulty'] for p in x).items()},{k:round(v/ND,2) for k,v in collections.Counter(p['type'] for p in x).items()},{k:round(v/ND,2) for k,v in collections.Counter(p['visual'] for p in x).items()},{k[:12]:round(v/ND,2) for k,v in collections.Counter(p['domain'] for p in x).items()},collections.Counter(p['key_letter'] for p in x))
