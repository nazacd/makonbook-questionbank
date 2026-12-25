import json, itertools
from fractions import Fraction as F
from sympy import symbols, sqrt, Rational as R, solve, simplify, expand, Eq, Matrix, Polygon, Point, pi, cos, sin
out=[]
def q(n): return f"math-m2-{n:02d}"
def mcq(n,ch,test,method):
    res={k:bool(test(v)) for k,v in ch.items()}
    t=[k for k in res if res[k]]
    out.append({"qid":q(n),"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def grid(n,sols,method):
    s=[str(v) for v in sols]
    out.append({"qid":q(n),"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
def num(a,b,c,d): return dict(A=a,B=b,C=c,D=d)

h=lambda d:F(7,10)*d+11
mcq(1,num(25,18,11,7),lambda v:h(20)-h(10)==v,"exact h(20)-h(10)")

a,b,c,x=symbols('a b c x')
data=[(2,4),(5,31),(11,31),(13,15)]
s=solve([a*X*X+b*X+c-Y for X,Y in data],[a,b,c],dict=True)[0]
g=expand((s[a]*x**2+s[b]*x+s[c]).subs(x,x+3))
mcq(2,num(11,8,5,2),lambda v:g.diff(x).subs(x,v)==0,"fit quadratic to all 4 points, derivative of f(x+3)")

mcq(3,num(14,42,98,196),lambda v:v>0 and 3*v*v==588,"3s^2=588")
mcq(4,num(28,12,7,-7),lambda v:10-4*v==38,"substitute")

ks=[k for k in range(-1000,1001) if 3*6-k>-4 and k>7-2*6]
grid(5,[max(ks)],"integer search over both strict inequalities")

mcq(6,num(88,84,12,8),lambda v:11+7*v==95,"11+7n=95")
grid(7,[-3*(-6)+17],"evaluate f(-6)")

t=symbols('t')
ferry={'A':lambda t:F(3,10)+F(54,10)*t,'B':lambda t:F(54,10)+F(3,10)*t,'C':lambda t:F(54,10)-F(3,10)*t,'D':lambda t:F(3,10)-F(54,10)*t}
mcq(8,{k:k for k in "ABCD"},lambda k:all(ferry[k](F(i,4))==F(54,10)-F(3,10)*F(i,4) for i in range(73)),"compare each equation with remaining distance on 0..18")

# figure: regular hexagon, 12 cm between opposite (leftmost/rightmost) vertices
r=6
V=[Point(r*cos(pi*k/3),r*sin(pi*k/3)) for k in range(6)]
assert simplify(V[0].distance(V[3]))==12
area=abs(Polygon(*V).area)
mcq(9,num(54*sqrt(3),108,108*sqrt(3),216*sqrt(3)),lambda v:simplify(area-v)==0,"polygon area with circumradius 6")

# figure: marked points (4,50),(16,20)
m=F(20-50,16-4)
grid(10,[50+m*(-6-4)],"line through figure points (4,50),(16,20) at -6")

def nosol(cv):
    M=Matrix([[5,-3],[-cv,2]]); Mb=M.row_join(Matrix([8,14]))
    return Mb.rank()>M.rank()
mcq(11,num(R(5),R(10,3),R(5,3),R(-10,3)),nosol,"rank test for inconsistency")

diff=F(20*14+30*19,50)-14
mcq(12,num(F(2),F(5,2),F(3),F(5)),lambda v:v==diff,"weighted mean minus 14")
w=symbols('w')
grid(13,solve(Eq(R(15,100)*w,12),w),"0.15w=12")

def strip(W):
    L=W+9
    # wall along one long side (y=L-direction top); strip 2 m on the other long side and both short ends
    veg=(L-4)*(W-2)
    return W*L-veg
mcq(14,{'A':lambda W:6*W+10,'B':lambda W:6*W+18,'C':lambda W:8*W+20,'D':lambda W:W*W+3*W-10},lambda f:all(f(F(i,2))==strip(F(i,2)) for i in range(5,60)),"garden area minus vegetable rectangle (L-4)(W-2)")

def big(v):
    sm=200-v
    return sm<v and F(sm,v)==F(3,5)
mcq(15,num(160,125,120,75),big,"ratio and sum")

def q16(f):
    return all(abs((lambda X:(X*(X-2*P)-Q))(f(P,Q)))<1e-9 if not isinstance(f(P,Q),complex) else False for P,Q in [(1,1),(2,3),(3,2),(5,7),(0.5,4),(4,1)])
def solves(f):
    for P,Q in [(1,1),(2,3),(3,2),(5,7),(R(1,2),4),(4,1)]:
        X=f(P,Q)
        if simplify(expand(X*(X-2*P)-Q))!=0: return False
    return True
mcq(16,{'A':lambda p,q:p+sqrt(p*p-q),'B':lambda p,q:p+sqrt(p*p+q),'C':lambda p,q:p+sqrt(4*p*p+4*q),'D':lambda p,q:-p+sqrt(p*p+q)},solves,"substitute exactly for several positive p,q")

inc=sqrt(25**2-(15-8)**2)-sqrt(25**2-15**2)
mcq(17,num(24,20,8,4),lambda v:inc==v,"Pythagorean theorem at both tides")

# SSA-type search: fix AB=1 and angle A, vary AC=t; count distinct t matching each extra datum
import math
def third(A,t):
    Bp=(1.0,0.0);C=(t*math.cos(A),t*math.sin(A))
    BC=math.dist(Bp,C)
    angB=math.acos(max(-1,min(1,(1+BC*BC-t*t)/(2*BC))))
    angC=math.pi-A-angB
    return {'A':t,'B':angB,'C':math.pi-angC,'D':BC}
def not_sufficient(k):
    for Ad in (20,30,45,60,100,130):
        A=math.radians(Ad)
        for t0 in (0.55,0.7,0.9,1.3,2.0):
            target=third(A,t0)[k]
            grid_t=[0.001+i*0.002 for i in range(5000)]
            vals=[third(A,t)[k]-target for t in grid_t]
            roots=[]
            for i in range(len(vals)-1):
                if vals[i]==0 or vals[i]*vals[i+1]<0:
                    if not roots or grid_t[i]-roots[-1]>0.01: roots.append(grid_t[i])
            # also include t0 itself
            if all(abs(r_-t0)>0.01 for r_ in roots): roots.append(t0)
            if len(roots)>1: return True
    return False
mcq(18,{k:k for k in "ABCD"},not_sufficient,"numeric search for non-congruent triangles sharing A, AB and the extra datum")

mount=R(2,5)*60; valley=60-mount
prob=(R(3,4)*mount+R(1,3)*valley)/60
mcq(19,num(R(3,10),R(1,2),R(13,24),R(3,5)),lambda v:v==prob,"count snow stations / 60")

p=3
for _ in range(4): p*=2
assert p==3*2**4
grid(20,[p],"double 3 pieces four times")

cs=[cv for cv in range(-2000,2001) if 24**2-4*3*cv>0]
grid(21,[max(cs)],"largest integer c with positive discriminant")

rev=lambda fee:fee*(60-2*F(fee-80,4))
cands=[F(i,4) for i in range(0,801)]
best=max(rev(v) for v in cands)
mcq(22,num(100,120,140,200),lambda v:rev(v)==best,"maximize revenue over fee grid 0..200")
print(json.dumps(out,indent=1))
