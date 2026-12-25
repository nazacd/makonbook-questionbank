import json, statistics, math, itertools
from fractions import Fraction as F
import sympy as sp
out=[]
def mcq(n,res,method):
    t=[k for k,v in res.items() if v]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    out.append({"qid":f"math-m2-{n:02d}","answer":a,"choice_results":res,"method":method})
def grid(n,vals,method):
    s=[str(v) for v in vals]
    out.append({"qid":f"math-m2-{n:02d}","answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
x,y,h,s=sp.symbols('x y h s')
# 1
ks=[k for k in range(1,500) if statistics.median([5]*k+[4]*6+[3]*7+[2]*4+[1]*9)==3]
mcq(1,{c:v==max(ks) for c,v in dict(A=7,B=13,C=14,D=20).items()},"brute force k=1..499 median")
# 2
a=sp.symbols('a')
grid(2,sp.solve(sp.Poly(8*(x+5)+3*x-(a*x+40),x).coeffs(),a,dict=True)[0].values(),"match coefficients")
# 3: true for all p:q = 9:4
ts=[F(1,7),F(1,2),1,2,3,F(11,3)]
pq=[(9*t,4*t) for t in ts]
mcq(3,{"A":all(p-q==5 for p,q in pq),"B":all(p+q==13 for p,q in pq),"C":all(9*p==4*q for p,q in pq),"D":all(4*p==9*q for p,q in pq)},"test several scalings of 9:4")
# 4: vertical post direction vs line at angle theta
def acute(th):
    d=abs(90-th)%180; return min(d,180-d)
grid(4,[t for t in range(0,90) if acute(t)==54],"search slope angle whose angle with vertical is 54")
# 5
r=sp.solve((x-14)**2,x)
mcq(5,{c:r==[v] for c,v in dict(A=-14,B=14,C=28,D=196).items()},"solve")
# 6
mcq(6,{c:v*(1-F(45,100))*(1-F(60,100))==44 for c,v in dict(A=200,B=149,C=110,D=80).items()},"remaining fraction")
# 7
mcq(7,{c:60+v==5*v for c,v in dict(A=10,B=12,C=15,D=60).items()},"equal costs")
# 8
sols=sp.solveset(sp.Abs(x-4)+7,x,sp.S.Reals); empty=sols==sp.S.EmptySet
mcq(8,{"A":(not empty) and sols==sp.FiniteSet(11),"B":empty,"C":(not empty) and sols==sp.FiniteSet(-3,11),"D":(not empty) and sols.is_finite_set is False},"solve |x-4|=-7 over reals")
# 9
mcq(9,{c:F(v)==F("2.4")*F("2.5") for c,v in dict(A="2.0",B="4.9",C="6.0",D="14.4").items()},"area times height")
# 10
grid_pts=[(F(i,2),F(j,2)) for i in range(0,101) for j in range(0,101)]
truth=lambda h,s:10*h+6*s<=240 and h>=2*s
ch={"A":lambda h,s:10*h+6*s<=240 and s>=2*h,"B":lambda h,s:6*h+10*s<=240 and h>=2*s,"C":lambda h,s:10*h+6*s>=240 and h>=2*s,"D":lambda h,s:10*h+6*s<=240 and h>=2*s}
mcq(10,{c:all(f(*p)==truth(*p) for p in grid_pts) for c,f in ch.items()},"compare feasible sets on a grid")
# 11
grid(11,[(11-2)*180],"n-2 triangles times 180")
# 12
grid(12,[1500-18*50],"arithmetic")
# 13
pts=[(F(i),F(35-i)) for i in range(36)]
eqs={"A":lambda x,y:15*(x+y)==50,"B":lambda x,y:x+y==65,"C":lambda x,y:x+y==35,"D":lambda x,y:x+y==50}
mcq(13,{c:all(f(i,j)==(15+i+j==50) for i in range(0,70) for j in range(0,70)) for c,f in eqs.items()},"compare with 15+x+y=50")
# 14
q,n=sp.symbols('q n')
sol=sp.solve([6*q+3*n-60,4*q+6*n-64],[q,n])
grid(14,[sol[q]+sol[n]],"solve linear system")
# 15
ps=set()
for p in range(-200,201):
    rr=sp.roots(sp.Poly(x**2-p*x+45,x)) if False else None
    d=p*p-180
    if d>0 and math.isqrt(d)**2==d:
        r1,r2=F(p-math.isqrt(d),2),F(p+math.isqrt(d),2)
        if all(r>0 and r.denominator==1 for r in (r1,r2)): ps.add(p)
mcq(15,{c:sum(ps)==v for c,v in dict(A=78,B=64,C=45,D=32).items()},f"search p; values {sorted(ps)}")
# 16
ex={"A":lambda c,b:7*c+2*b-80,"B":lambda c,b:7*c-2*b-80,"C":lambda c,b:7*c-80,"D":lambda c,b:3*c-2*b-80}
mcq(16,{k:all(f(c,b)==5*c-2*(40-c-b) for c in range(41) for b in range(41-c)) for k,f in ex.items()},"all (c,b) cases")
# 17
side=sp.Rational(40,4); per=2*side+sp.sqrt(2*side**2)
mcq(17,{c:sp.simplify(v-per)==0 for c,v in dict(A=20,B=20+10*sp.sqrt(2),C=20+20*sp.sqrt(2),D=40+10*sp.sqrt(2)).items()},"right triangle perimeter")
# 18
bott=[5+2*(m-1) for m in range(1,200) if sum(5+2*i for i in range(m))==140]
mcq(18,{c:bott==[v] for c,v in dict(A=23,B=25,C=31,D=33).items()},"accumulate rows")
# 19
mcq(19,{c:all(sp.simplify(4**(t+v)-8*4**t)==0 for t in [-2,0,1,sp.Rational(5,3)]) for c,v in dict(A=4,B=3,C=2,D=sp.Rational(3,2)).items()},"test identity")
# 20 inscribed angles
xv=F(360,3+4+5); angs=[m*xv/2 for m in (3,4,5)]
mcq(20,{c:max(angs)==v for c,v in dict(A=45,B=60,C=75,D=150).items()},"inscribed angle is half arc (figure arcs 3x,4x,5x)")
# 21 figure: vertex (3,5), through (0,2)
a2=sp.symbols('a2'); a2v=sp.solve(a2*9+5-2,a2)[0]
f=a2v*(x-3)**2+5
ret=[r for r in sp.solve(f-2,x) if r>0]
mcq(21,{c:ret==[v] for c,v in dict(A=6,B=5,C=3,D=2).items()},"parabola vertex (3,5) through (0,2), solve height 2")
# 22
g=lambda t:1-5*(t-2)
mcq(22,{c:g(0)==v for c,v in dict(A=-9,B=1,C=6,D=11).items()},"slope -5 through (2,1)")
print(json.dumps(out,default=str,indent=1))
