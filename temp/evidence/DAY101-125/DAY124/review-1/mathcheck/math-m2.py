import json, math
from fractions import Fraction as F
import sympy as sp
x,y,k,t,d,n = sp.symbols('x y k t d n', real=True)
out=[]
def mcq(q, res, method):
    good=[c for c,v in res.items() if v]
    ans=good[0] if len(good)==1 else ('none' if not good else 'multiple')
    out.append({"qid":"math-m2-%02d"%q,"answer":ans,"choice_results":{c:bool(v) for c,v in res.items()},"method":method})
def grid(q, vals, method):
    s=[str(v) for v in vals]
    out.append({"qid":"math-m2-%02d"%q,"answer":s[0] if len(s)==1 else ('none' if not s else 'multiple'),"choice_results":None,"all_answers":s,"method":method})
def dec(v):
    v=F(v)
    return str(v.numerator) if v.denominator==1 else repr(float(v))
# 1: graph read: segment (0,12)-(3,60), cumulative total
f=lambda h:12+F(60-12,3)*h
assert f(2)==44
mcq(1,{"A":f(2)==44,"B":F(48,3)==44,"C":False,"D":f(44)==2},"reasoned: point (t,total)=(2,44) means 44 total signed in 2 h after opening; rate is 16/h; departures not modeled (figure read)")
s=sp.sin(sp.rad(sp.Rational('28.4')))
mcq(2,{c:abs(sp.N(sp.cos(sp.rad(sp.Rational(v)))-s,50))<1e-40 for c,v in zip("ABCD",['16.6','28.4','61.6','151.6'])},"50-digit numeric comparison")
g=max(sp.solve(2*x*(x+3)-1,x),key=lambda r:r.evalf())
mcq(3,{c:sp.simplify(g-(-3+sp.sqrt(v))/2)==0 for c,v in zip("ABCD",[11,22,28,44])},"solve quadratic, compare greater root")
base=sp.expand((4*x+y-57).subs(y,x+7))
mcq(4,{c:sp.expand(e-base)==0 for c,e in {"A":4*x+7-57,"B":11*x-57,"C":5*x-7-57,"D":5*x+7-57}.items()},"substitute and compare equations")
m=F(150,4); assert m==F(300,8)==F(375,10)
grid(5,[dec(m)],"slope from graph points (4,150),(8,300)")
loss=F(186000-144000,6)
mcq(6,{c:v==loss for c,v in zip("ABCD",[6000,7000,24000,31000])},"(186000-144000)/6")
a,b=sp.symbols('a b'); sol=sp.solve([-3*a+b-8,6*a+b-8],[a,b])
lf=sol[a]*x+sol[b]
mcq(7,{c:sp.simplify(e-lf)==0 for c,e in {"A":sp.Integer(8),"B":8*x,"C":x+8,"D":sp.Rational(8,9)*x}.items()},"fit line through (-3,8),(6,8)")
av=(1200+85*d)/d
mcq(8,{c:sp.simplify(e-av)==0 for c,e in {"A":1200+85/d,"B":1200/d+85,"C":1285/d,"D":sp.Integer(1285)}.items()},"symbolic equivalence")
tab={0:150,1:600,2:2400}
mcq(9,{c:all(fn(i)==v for i,v in tab.items()) for c,fn in {"A":lambda i:4*150**i,"B":lambda i:150+450*i,"C":lambda i:600*4**i,"D":lambda i:150*4**i}.items()},"test all table rows")
truth=lambda T:T>0 and 120<=F(960-60)/T<=150
grid_t=[F(i,100) for i in range(1,2001)]
mcq(10,{c:all(truth(T)==p(T) for T in grid_t) for c,p in {"A":lambda T:T<=F(15,2),"B":lambda T:T>=6,"C":lambda T:6<=T<=F(15,2),"D":lambda T:F(32,5)<=T<=8}.items()},"rate 900/t in [120,150], sampled t at 0.01 step")
sides=F(360,36); L=sides*45
mcq(11,{c:v==L for c,v in zip("ABCD",[225,360,405,450])},"exterior angle 36 gives n=10")
tot=F(34,100)+F(27,100)
mcq(12,{c:F(v)==tot for c,v in zip("ABCD",['0.07','0.0918','0.305','0.61'])},"0.34+0.27")
# 13: f=a(x-4)^2+c; f(0)>f(11) fixes sign of a
A=[F(i,7) for i in range(-70,71) if i]
valid=[(aa,cc) for aa in A for cc in (-5,0,9) if aa*16+cc>aa*49+cc]
res={}
for c,order in {"A":(-5,1,10),"B":(-5,10,1),"C":(1,10,-5),"D":(10,1,-5)}.items():
    res[c]=all((lambda v:v[0]<v[1]<v[2])([aa*(z-4)**2+cc for z in order]) for aa,cc in valid)
mcq(13,res,"axis x=4 from f(-3)=f(11); all admissible (a,c) tested")
r=sp.sqrt(sp.Rational(7225,10000)); assert r.is_rational
grid(14,[dec(F(int(((1-r)*100).p),int(((1-r)*100).q)))],"hourly factor sqrt(0.7225)")
T=lambda v:F(72,v); s1,s2=T(3)-T(4),T(9)-T(12)
mcq(15,{c:(s1,s2)==v for c,v in zip("ABCD",[(1,3),(2,6),(6,2),(6,6)])},"evaluate T differences")
ratio=sp.sqrt(sp.Rational(198,352))**3
mcq(16,{c:v-v*ratio==259 for c,v in zip("ABCD",[189,448,592,1036])},"similar solids: volume ratio = (area ratio)^(3/2)")
gr=F(6,3)*7*4
mcq(17,{c:v==gr for c,v in zip("ABCD",[14,28,56,168])},"6 red -> 14 blue -> 56 green")
grid(18,[dec(F(27,300**2)*400**2)],"size = k*res^2")
legs=[z for z in sp.solve(x*(x+7)/2-60,x) if z>0]; assert len(legs)==1
h=sp.sqrt(legs[0]**2+(legs[0]+7)**2)
mcq(19,{c:h==v for c,v in zip("ABCD",[17,15,13,8])},"solve legs from area, hypotenuse")
xs=sp.solve((x-4)**2+(8-1)**2-25**2,x)
grid(20,[str(max(xs)-min(xs))],"chord of circle r=25 at y=8")
sols=[h for h in range(13) if 60*h+36*(12-h)==552]
assert len(sols)==1
mcq(21,{c:v in sols for c,v in zip("ABCD",[2,5,6,7])},"exhaustive hours search")
# 22
cands=sp.solve(sp.Eq((3*k/4)/((k-6)/4),5),k)
good=[]
for kv in cands:
    rs=sp.solve(4*x**2-3*kv*x+(kv-6),x)
    if len(rs)==2 and all(z.is_real and z!=0 for z in rs) and sp.simplify(1/rs[0]+1/rs[1]-5)==0: good.append(kv)
grid(22,good,"Vieta, then verify roots real, distinct, nonzero")
print(json.dumps(out,indent=1))
