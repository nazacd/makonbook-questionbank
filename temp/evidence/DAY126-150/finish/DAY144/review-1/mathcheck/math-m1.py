import json, math, itertools
from fractions import Fraction as F
from sympy import *
x,y,k,c,a,b,w=symbols('x y k c a b w',real=True)
out=[]
def mcq(n,res,method):
    t=[l for l,v in res.items() if v]
    out.append({"qid":"math-m1-%02d"%n,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def grid(n,sols,method):
    s=[str(v) for v in sols]
    out.append({"qid":"math-m1-%02d"%n,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
def vals(n,d,target,method): mcq(n,{l:bool(v==target) for l,v in d.items()},method)
L="ABCD"
vals(1,dict(zip(L,[6,48,60,600])),F(25,1000)*2400,"2.5% of 2400")
# angle sum by triangulating from one vertex
vals(2,dict(zip(L,[720,900,1080,1440])),(6-2)*180,"(n-2)*180 for convex hexagon")
sc=[s for g in range(241) for s in [240-g] if g*3==s*5]
assert len(sc)==1
vals(3,dict(zip(L,[30,80,90,150])),sc[0],"search g+s=240, g:s=5:3")
grid(4,solve(Eq(sqrt(81)+c,4),c),"solve g(81)=4")
grid(5,[F("63.5")-46],"water displacement")
# figure: f vertex (0,3) through (2,4); g vertex (0,-1) through (2,0)
def quad(pts):
    A,B,C=symbols('A B C'); s=solve([A*p*p+B*p+C-q for p,q in pts],[A,B,C]); return s[A]*x**2+s[B]*x+s[C]
f=quad([(0,3),(2,4),(-2,4)]); g=quad([(0,-1),(2,0),(-2,0)])
assert f.subs(x,4)==7 and g.subs(x,4)==3 and g.subs(x,6)==8
mcq(6,{l:simplify(g-f-v)==0 for l,v in zip(L,[-4,-1,3,4])},"parabolas read from figure; g-f constant")
pts=[(9,0),(7,2),(3,6),(2,7)]
m=F(pts[1][1]-pts[0][1],pts[1][0]-pts[0][0]); bb=pts[0][1]-m*pts[0][0]
assert all(m*p+bb==q for p,q in pts)
mcq(7,{l:(q==2*p+3 and q==m*p+bb) for l,(p,q) in zip(L,[(2,7),(3,6),(7,2),(9,0)])},"test pairs in both lines")
grid(8,[Rational(180,8)],"pi rad=180 deg, divided by 8")
par=-(x-35)**2+140
vals(9,dict(zip(L,[35,140,175,280])),maximum(par,x,S.Reals),"max of downward parabola is vertex y")
mcq(10,{"A":False,"B":True,"C":False,"D":False},"reasoned: x=loaves, y=total cost, so intersection (12,54) means both totals are $54 at 12 loaves")
t1=10*a**6*b**2; t2=15*a**3*b**5; G=gcd(t1,t2)
mcq(11,{l:expand(v-G)==0 for l,v in zip(L,[5*a*b,5*a**6*b**5,30*a**3*b**2,5*a**3*b**2])},"sympy gcd")
mcq(12,{"A":False,"B":False,"C":True,"D":False},"reasoned: estimate 11.8 +/- 0.9 gives plausible interval 10.9 to 12.7 for the population mean, not per character or exact")
t=solve(Eq(180+14*w,620-8*w),w)[0]; assert t>0 and 620-8*t>0
grid(13,[180+14*t],"equate volumes")
mcq(14,{l:simplify(v-(-2*x+11-5))==0 for l,v in zip(L,[-7*x+11,-2*x-5,-2*x+6,-2*x+16])},"shift down 5")
kv=solve(Eq(k*5+18,83),k)[0]
E=[(83*k+18,5),(k+5+18,83),(5*(k+18),83),(5*k+18,83)]
mcq(15,{l:bool(simplify((p-q).subs(k,kv))==0) for l,(p,q) in zip(L,E)},"f(5)=83 gives k=13; test each equation")
iv=[(9,F("11.25")),(13,16),(F("12.75"),F("15.75")),(12,15)]
grd=[F(i,400) for i in range(0,400*25+1)]
truth=[v for v in grd if 39<=4*F(3,4)+3*v<=48]
mcq(16,{l:[v for v in grd if lo<=v<=hi]==truth for l,(lo,hi) in zip(L,iv)},"width=4(0.75)+3x in [39,48]; exhaustive grid")
mcq(17,{l:F(3,4)*n+F(1,2)==8 for l,n in zip(L,[10,11,12,15])},"3/4 n + 1/2 = 8")
def quads(A,B):
    s=set(); xs=[F(i,10) for i in range(-2000,2001)]
    for p in xs:
        q=A*p+B
        if p and q: s.add((1 if q>0 else 4) if p>0 else (2 if q>0 else 3))
    return s
samp=[F(v,2) for v in range(-10,11)]
good=[(A,B) for A in samp for B in samp if quads(A,B)=={1,2,4}]
conds=[lambda A,B:A<0 and B<0,lambda A,B:A<0 and B>0,lambda A,B:A>0 and B<0,lambda A,B:A>0 and B>0]
mcq(18,{l:bool(good) and all(cd(*p) for p in good) for l,cd in zip(L,conds)},"search (a,b) giving quadrants I,II,IV only")
data=[(50,1300),(80,1900),(120,2700)]
fs=[lambda Y:20*Y+300,lambda Y:F(Y,20)-300,lambda Y:F(Y+300,20),lambda Y:F(Y-300,20)]
mcq(19,{l:all(h(Y)==X for X,Y in data) for l,h in zip(L,fs)},"test each formula on all table rows")
# area = s(26-s), 0<s<26
rng=maximum(x*(26-x),x,Interval.open(0,26))
true_set=Interval.open(rng,oo)
mcq(20,{l:Interval.open(v,oo)==true_set for l,v in zip(L,[168,169,338,676])},"max area of perimeter-52 rectangle is 169")
h=symbols('h',positive=True)
# A=(0,0), D=(25,0), B=(89,0), C=(25,h), with CA perpendicular to CB
hs=solve((0-25)*(89-25)+(-h)*(-h),h)
grid(21,[v/25 for v in hs],"coordinates; CA.CB=0 then tanA=CD/AD")
r=solve(6*x**2+35-42*x,x); assert len(r)==2 and all(v.is_real for v in r)
grid(22,[nsimplify(radsimp(together(1/r[0]+1/r[1])).simplify())],"solve quadratic, sum reciprocals")
for o in out:
    if o["qid"]=="math-m1-05":
        o["all_answers"]=[str(float(F(o["all_answers"][0])))]; o["answer"]=o["all_answers"][0]
print(json.dumps(out,indent=1))
