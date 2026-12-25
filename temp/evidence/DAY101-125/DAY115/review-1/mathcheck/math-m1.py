import json, itertools, math
from fractions import Fraction as F
import sympy as sp

out=[]
def mcq(n, res, method):
    t=[k for k,v in res.items() if v]
    ans=t[0] if len(t)==1 else ("none" if not t else "multiple")
    out.append({"qid":"math-m1-%02d"%n,"answer":ans,"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def grid(n, vals, method):
    vals=sorted(set(vals))
    ans=str(vals[0]) if len(vals)==1 else ("none" if not vals else "multiple")
    out.append({"qid":"math-m1-%02d"%n,"answer":ans,"choice_results":None,"all_answers":[str(v) for v in vals],"method":method})
x,p,c,a,m=sp.symbols('x p c a m')
eq=lambda e,f: sp.simplify(e-f)==0

yes=F(64,100)*350; d=yes-(350-yes)
mcq(1,{k:v==d for k,v in dict(A=28,B=49,C=98,D=126).items()},"yes minus no from 64% of 350")

faces=[x*x,x*x]+[x*3]*4
mcq(2,{k:eq(v,sum(faces)) for k,v in dict(A=3*x**2,B=x**2+12*x,C=2*x**2+12*x,D=2*x**2+6*x).items()},"sum of six faces")

fs=dict(A=-7-5*x+3*x**2,B=-12*x+x**2+4,C=x**2/2-9,D=11+6*x-2*x**2)
mcq(3,{k:sp.Poly(v,x).LC()<0 for k,v in fs.items()},"negative leading coefficient")

U=120-(174-18*(sp.Rational(7,2)+c/100))
ch=dict(A=9+sp.Rational(18,100)*c,B=9-sp.Rational(18,100)*c,C=9+18*c,D=111-sp.Rational(18,100)*c)
mcq(4,{k:eq(v,U) for k,v in ch.items()},"120 minus model sales at price 3.5+c/100")

# 5: term 2.4v = M(v)-M(0)
M=lambda v: F(12,5)*v+13
vs=[F(i,2) for i in range(1,21)]
term=[F(12,5)*v for v in vs]
mcq(5,dict(A=all(t==M(0) for t in term),
           B=all(t==M(v)-M(0) for t,v in zip(term,vs)),
           C=all(t==M(v+1)-M(v) for t,v in zip(term,vs)),
           D=all(t==M(v) for t,v in zip(term,vs))),"reasoned: 2.4v = M(v)-M(0), the concrete's mass")

sm=min(n for n in range(-1000,1000) if 9*n-14>60)
mcq(6,{k:v==sm for k,v in dict(A=9,B=8,C=6,D=5).items()},"search smallest integer with 9n-14>60")

f=lambda t:4*t+9
mcq(7,{k:eq(v,f(a+2)) for k,v in dict(A=4*a+9,B=4*a+11,C=4*a+17,D=8*a+9).items()},"expand f(a+2)")

dep=F(40,8*2); assert dep<=3
mcq(8,{k:v==dep for k,v in dict(A=20,B=5,C=4,D=F(5,2)).items()},"depth = volume / floor area (<=3 m wall)")

AB,BC=11,14; AC=43-AB-BC
assert AB+BC>AC and AB+AC>BC and BC+AC>AB
grid(9,[AC],"DF corresponds to AC = 43-11-14")

# 10: search for counterexample datasets with the given five-number summary
import random
random.seed(1)
def quart(s):
    n=len(s); h=n//2
    med=lambda l: F(l[len(l)//2]) if len(l)%2 else F(l[len(l)//2-1]+l[len(l)//2],2)
    return (s[0],med(s[:h]),med(s),med(s[n-h:]),s[-1])
target=(45,75,90,150,240)
sets=[]
vals=[45,75,76,89,90,91,100,149,150,151,240]
for n in range(5,13):
    for s in itertools.combinations_with_replacement(vals,n):
        if s[0]==45 and s[-1]==240 and quart(s)==target: sets.append(s)
mcq(10,dict(A=all(F(sum(s),len(s))==90 for s in sets),
            B=all(2*sum(v>=90 for v in s)>=len(s) for s in sets),
            C=all(2*sum(v>=150 for v in s)>=len(s) for s in sets),
            D=all(sum(90<v<150 for v in s)>sum(75<v<90 for v in s) for s in sets)),
    "reasoned: exhaustive counterexample search over %d datasets with this summary; median property"%len(sets))

# 11: graph passes (0,0),(12,72),(24,0) => A=b(24-b)/2
area=lambda b:b*(24-b)/2
assert [area(F(b)) for b in (4,8,12,16,20)]==[40,64,72,64,40]
grid_b=[F(i,100) for i in range(1,2400)]
truth=[area(b)>=40 and b<=24-b for b in grid_b]
ch=dict(A=lambda b:4<=b<=12,B=lambda b:4<=b<=20,C=lambda b:12<=b<=20,D=lambda b:0<b<=4)
mcq(11,{k:[g(b) for b in grid_b]==truth for k,g in ch.items()},"area b(24-b)/2 from graph; area>=40 and b<=24-b")

pts={0:480,10:510,20:540}
ch=dict(A=lambda t:480+3*t,B=lambda t:480+30*t,C=lambda t:510+3*t,D=lambda t:30*t)
mcq(12,{k:all(g(t)==v for t,v in pts.items()) for k,g in ch.items()},"check all three data points")

r=sp.solve(3*x**2-17*x+10,x); dist=abs(r[0]-r[1])
mcq(13,{k:v==dist for k,v in dict(A=3,B=sp.Rational(10,3),C=sp.Rational(13,3),D=sp.Rational(17,3)).items()},"difference of roots")

s=F(900,15**2)
mcq(14,{k:v==s for k,v in dict(A=F(1,4),B=4,C=30,D=60).items()},"S(15)")

# 15: line read from figure through (0,5),(10,0)
ch=dict(A=(F(0),F(5)),B=(F(3),F(7,2)),C=(F(7,2),F(3)),D=(F(5),F(15,2)))
mcq(15,{k:(Y==5-X/2 and 4*X-2*Y==5) for k,(X,Y) in ch.items()},"line y=5-x/2 from figure and 4x-2y=5")

t={1:8,2:22,3:14,4:6}; assert sum(t.values())==50
grid(16,[F(sum(v for k,v in t.items() if k>=3),50)],"boards with >=3 coats over 50")

data=[(1,4.9),(2,2.8),(3,1.8),(4,1),(5,.6),(6,.4),(7,.2)]
ch=dict(A=(.6,8),B=(4.8,.6),C=(8,.8),D=(8,.6))
sse={k:sum((A*B**X-Y)**2 for X,Y in data) for k,(A,B) in ch.items()}
mcq(17,{k:sse[k]==min(sse.values()) for k in ch},"least squared error on points read from figure: "+str({k:round(v,3) for k,v in sse.items()}))

h=sp.symbols('h')
sols=[r for r in sp.solve((h-9)**2+(h-8)**2-h**2,h) if r-9>0 and r-8>0]
grid(18,[r+(r-9)+(r-8) for r in sols],"Pythagorean theorem with hypotenuse h, positive sides")

w=sp.symbols('w')
grid(19,sp.solve(sp.Rational(14,100)*18-sp.Rational(9,100)*(18+w),w),"conserve dye volume")

sols=set(sp.solve(5*x**2-35*x,x))
mcq(20,{k:v==sols for k,v in dict(A={7},B={-7,0},C={-7,7},D={0,7}).items()},"solve 5x^2=35x")

grid(21,[n+4 for n in range(-999,1000,2) if 3*n+6==27+2*(n+4)],"search consecutive odd integers")

# 22: square inscribed in circle radius 13 has diagonal = diameter
side2=F(26**2,2)
grid(22,[side2],"largest inscribed square: diagonal 26, area 26^2/2")
print(json.dumps(out,indent=1))
