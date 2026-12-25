import json, math
from fractions import Fraction as F
import sympy as sp
x,n,s,r,a,c,k,p,w=sp.symbols('x n s r a c k p w')
out=[]
def mcq(q,res,method):
    t=[l for l,v in res.items() if v]
    ans=t[0] if len(t)==1 else ('none' if not t else 'multiple')
    out.append(dict(qid=f"math-m1-{q:02d}",answer=ans,choice_results={l:bool(v) for l,v in res.items()},method=method))
def grid(q,vals,method):
    vals=[str(v) for v in vals]
    ans=vals[0] if len(vals)==1 else ('none' if not vals else 'multiple')
    out.append(dict(qid=f"math-m1-{q:02d}",answer=ans,choice_results=None,all_answers=vals,method=method))
def ch(A,B,C,D): return dict(A=A,B=B,C=C,D=D)
def test(vals,pred): return {l:pred(v) for l,v in vals.items()}

mcq(1,test(ch(F('38.50'),F('35.35'),F('31.50'),F('3.50')),lambda v:v==35+F(10,100)*35),"credit = 35 + 10% of 35")
small=min(m for m in range(-1000,1001) if 9*m-14>4*m+26)
mcq(2,test(ch(3,8,9,41),lambda v:v==small),"search smallest integer satisfying inequality")
mcq(3,test(ch(1557,1539,1530,1485),lambda v:v+45-18==1512),"start+45-18=1512")
mcq(4,test(ch(68,52,34,28),lambda v:v*v==48**2+20**2),"Pythagorean theorem")
# Q5: line read from figure through (0,5),(1,3),(2,1),(3,-1)
f=lambda t:5-2*t
assert all(f(u)==v for u,v in [(0,5),(1,3),(2,1),(3,-1)])
mcq(5,test(ch((1,6),(1,5),(2,3),(2,6)),lambda P:P[1]==2*f(P[0])),"g=2f with line read from figure")
# Q6: sheet area = 25 stamps of area s^2; equation must have the same positive solution set and structure
sv=sp.Symbol('s',positive=True)
model=25*sv**2-100
eqs=ch(25+sv**2-100,25*sv**2-100,25*4*sv-100,625*sv**2-100)
mcq(6,{l:sp.solve(e,sv)==sp.solve(model,sv) and sp.expand(e-model)==0 for l,e in eqs.items()},"total area 25*s^2 = 100")
grid(7,[4*F(13,2)**2],"k = 4*6.5^2")
e=x**2-5*x-66
roots=sp.solve(e,x); pq=[-t for t in roots]; P=max(pq); Q=min(pq)
assert sp.expand((x+P)*(x+Q)-e)==0 and P>Q
mcq(8,test(ch(-11,-6,6,11),lambda v:v==P),"factor; p is the larger constant")
pts={1:12,2:10,3:16,4:14,5:20,6:14,7:24,8:26,9:26,10:30,11:28}
pred=8+F(32-8,12)*6
mcq(9,test(ch(2,6,14,20),lambda v:v==pred-pts[6]),"figure: line (0,8)-(12,32), point (6,14)")
mcq(10,test(ch(5,20,55,60),lambda v:v==12*5-(15+8*5)),"difference of costs at 5 h")
def pages(m):
    leaves=1
    for _ in range(m): leaves*=2
    return 2*leaves
fs=ch(lambda m:4*m,lambda m:2**m,lambda m:4**m,lambda m:2*2**m)
mcq(11,{l:all(g(m)==pages(m) for m in range(1,12)) for l,g in fs.items()},"2 pages per each of 2^n leaves, tested n=1..11")
slope=F(66-90,4)
grid(12,[-90/slope],"figure: 90 ft falling 6 ft/s to zero")
fx=lambda t:(t-3)*(t-11)
vals=[]
for cv in sp.solve(fx(c),c):
    g=sp.expand(fx(x+cv)); vx=sp.solve(sp.diff(g,x),x)[0]
    if g.subs(x,0)==0 and vx>0: vals.append(g.subs(x,10))
grid(13,sorted(set(vals)),"g(0)=0 gives c; keep positive vertex; evaluate g(10)")
# Q14: compare solution set of each line with the original
lines=[sp.Eq(5*(x-4)+9,2*x+10),sp.Eq(5*(x-4),2*x+1),sp.Eq(5*x-4,2*x+1),sp.Eq(3*x,5),sp.Eq(x,F(5,3))]
sols=[sp.solve(L,x) for L in lines]
first=next(i for i in range(1,5) if sols[i]!=sols[i-1])
mcq(14,test(ch(1,2,3,4),lambda v:v==first),"first line whose solution set differs from the previous line")
sol=sp.solve([k*9-7-29,k*81-7-p],[k,p],dict=True)
grid(15,[d[p] for d in sol],"solve k from (2,29), then p at x=4")
grid(16,[F(15,24)],"15 fully melted of 24 salted")
# Q17
step=sp.pi*2*18/12
dist=min((5-1)%12,(1-5)%12)*step
mcq(17,test(ch(6*sp.pi,9*sp.pi,12*sp.pi,15*sp.pi),lambda v:sp.simplify(v-dist)==0),"4 of 12 equal arcs on radius-18 circle")
d=(2*x-1)*(x+3)
mcq(18,test(ch(3*x+2,2*x**2-3,2*x**2+5*x-3,2*x**2+7*x-3),lambda v:sp.expand(v-d)==0),"distance = speed*time")
mcq(19,test(ch(F(1),F(3,2),F(2),F(3)),lambda v:(F(1,2)+v)*20==30),"(0.5+w)*20=30")
av=sp.solve(sp.Eq((a*7+9)/sp.Integer(4),11),a)
vals=[]
for A in av: vals+=sp.solve(sp.Eq((A*x+9)/(x-3),8),x)
grid(20,vals,"find a from h(7)=11, then solve h(x)=8")
H,B=sp.symbols('H B')
so=sp.solve([6*H+4*B-24,3*H+5*B-sp.Rational(33,2)],[H,B])
tot=7*so[H]+3*so[B]
mcq(21,test(ch(sp.Rational(39,2),sp.Rational(45,2),sp.Integer(24),sp.Rational(51,2)),lambda v:v==tot),"solve linear system")
grid(22,[sum(1 for d_ in range(1,100) if d_<7+12 and 7<d_+12 and 12<d_+7)],"count integers satisfying strict triangle inequality")
print(json.dumps(out,indent=1))
