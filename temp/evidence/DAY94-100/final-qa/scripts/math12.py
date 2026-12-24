"""math12.py : exact checks (sympy/fractions) of the 12 replacements. Every choice is tested by itself; writes mathematical-verification.md."""
import sys,json
from fractions import Fraction as F
import sympy as sp
x,y,n,m,a,b,c=sp.symbols('x y n m a b c',real=True);P=lambda q:json.loads(next(l for l in open(q.split('/')[0]+'/questions.jsonl') if json.loads(l)['qid']==q.split('/')[1]))
R={}
def t(q,rows): R[q]=rows
t('DAY95/math-m1-02',[(L,v,f'({v}-4)^3 = {(v-4)**3}',(v-4)**3==27) for L,v in zip('ABCD',(1,3,5,7))]);assert sp.solveset((x-4)**3-27,x,sp.S.Reals)=={7}
f=(40+n)*(600-8*n);t('DAY95/math-m1-07',[('A','pears per tree',f'P(n)/(40+n) = {sp.cancel(f/(40+n))}',sp.simplify(f/(40+n)-(600-8*n))==0),('B','total',f'P(n) = {sp.expand(f)}',sp.simplify(f-(600-8*n))==0),('C','pears of the n new trees',f'n(600-8n) = {sp.expand(n*(600-8*n))}',sp.simplify(n*(600-8*n)-(600-8*n))==0),('D','decrease per tree','600-(600-8n) = 8n',sp.simplify(8*n-(600-8*n))==0)])
def kind(s): 
  d={s[i+1]-s[i] for i in range(len(s)-1)};r={F(s[i+1])/F(s[i]) for i in range(len(s)-1)} if 0 not in s else set()
  return 'linear' if len(d)==1 else 'exponential, ratio '+str(r.pop()) if len(r)==1 else 'neither'
S=dict(A=[100-3*i for i in range(6)],B=[20+2*i for i in range(6)],C=[F(3125)*F(3,5)**i for i in range(6)],D=[25*i-5*i*i for i in range(1,5)]);t('DAY96/math-m1-13',[(L,', '.join(map(str,v)),kind(v)+(', decreasing' if v[-1]<v[0] and all(v[i+1]<v[i] for i in range(len(v)-1)) else ', not decreasing'),kind(v).startswith('exp') and v[1]<v[0]) for L,v in S.items()])
h=lambda p:F(240,p);t('DAY96/math-m2-04',[('A','8 pumps, 30 h',f'curve at 8 pumps: {h(8)} h',h(8)==30),('B','30 pumps, 8 h','describes (30, 8), not (8, 30)',(30,8)==(8,30)),('C','one pump alone, 30 h',f'one pump alone: {h(1)} h',h(1)==30),('D','8 more pumps save 30 h',f'4 to 12 pumps: {h(4)-h(12)} h; 8 to 16: {h(8)-h(16)} h (no constant change)',h(4)-h(12)==30==h(8)-h(16))])
r3=sp.sqrt(sp.Rational(27,12));v=27*r3;t('DAY97/math-m2-20',[(L,s,f'f(11) = {v}',sp.Rational(s)==v) for L,s in zip('ABCD',('18','34.5','36','40.5'))])
I=lambda k:37<=k<=43 and 40<=k<=52;t('DAY98/math-m1-15',[(L,k,f'in 37-43: {37<=k<=43}; in 40-52: {40<=k<=52}',I(k)) for L,k in zip('ABCD',(41,44,46,50))])
s=sp.solve([a*x+(sp.Rational(1,3)-a)*y-14,(sp.Rational(1,3)-a)*x+a*y-22],[x,y],dict=True)[0];v=sp.simplify(s[x]+s[y]);t('DAY98/math-m2-21',[(L,k,f'x+y = {v} for every a',k==v) for L,k in zip('ABCD',(12,24,36,108))])
T=lambda k:640-F(7,2)*(k-20);t('DAY99/math-m1-05',[('A','temperature at m = 20',f'T(20) = {T(20)}',T(20)==640),('B','temperature at m = 0',f'the rule would give {T(0)} (outside the domain)',T(0)==640),('C','drop in the first 20 minutes','640 is a value of T, and the rule gives no drop before m = 20',False),('D','temperature at m = 120',f'T(120) = {T(120)}',T(120)==640)])
v=F(9)+F(-3,4)*(0-10);t('DAY100/math-m1-19',[(L,k,f'f(0) = 9 + (-3/4)(-10) = {float(v)}',F(k)==v) for L,k in zip('ABCD',('16.5','19','22','39'))])
z=sorted(sp.solve((x-3)**2+2-27,x));t('DAY100/math-m1-21',[(L,k,f'x = {z[0]}, {z[1]}; distance {z[1]-z[0]}',k==z[1]-z[0]) for L,k in zip('ABCD',(5,6,8,10))])
k_=sp.symbols('k',positive=True);g=-k_*(x-a)*(x-a-2*k_);z=sp.solve(sp.diff(g,x),x)[0];v=sp.simplify(g.subs(x,z));t('DAY100/math-m2-18',[(L,str(k),f'vertex x = {sp.expand(z)}, g = {v}',sp.simplify(k-v)==0) for L,k in zip('ABCD',(k_,k_**2,k_**3,4*k_**3))])
r_=sp.solve(3*x-5-x-3,x)[0];assert r_==4 and 3*r_-5==7
u=lambda k:sp.linsolve([3*x-5-y,sp.Rational(k.numerator,k.denominator)*x-2*y-2],[x,y])   # whole system for each choice, so a coincident line is caught
t('DAY100/math-m2-21',[(L,str(k),f'the lines meet at {u(k)}; needed exactly one point with s = r + 3',u(k).is_empty is False and len(u(k))==1 and not list(u(k))[0][0].free_symbols and list(u(k))[0][1]==list(u(k))[0][0]+3) for L,k in zip('ABCD',(F(-3),F(-1),F(5,2),F(4)))])
bad=0;L=['# Mathematical verification of the 12 replacements','','Exact arithmetic with Python fractions and sympy (`scripts/math12.py`). Each choice is tested by itself against the question. Where a choice is a sentence, the quantity it names is computed and compared; the one non-numeric case (DAY99/math-m1-05, choice C) is judged from the rule itself.','']
for q,rows in R.items():
  k=P(q);ok=[r[0] for r in rows if r[3]]==[k['key']];bad+=not ok
  assert len(set(k['choices'].values()))==4
  L+=[f'## {q} (stored key {k["key"]})','','| Choice | Text | Computed | Correct |','|---|---|---|---|']+[f"| {r[0]} | {k['choices'][r[0]]} | {r[2]} | {'**yes**' if r[3] else 'no'} |" for r in rows]+['',f"Exactly one correct choice, equal to the stored key: {'yes' if ok else 'NO'}.",'']
open(sys.argv[1],'w').write('\n'.join(L));print(len(R),'checked, failures',bad);sys.exit(bool(bad))
