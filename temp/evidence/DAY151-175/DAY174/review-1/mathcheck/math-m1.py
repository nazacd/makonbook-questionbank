import json
from fractions import Fraction as F
from sympy import symbols, Rational as R, solve, simplify, expand, real_root, sqrt, pi, log, Matrix, cancel, pi, cos, nsimplify
x,y,m,r,a,k=symbols('x y m r a k')
out=[]
def mc(n,ch,method):
    t=[c for c,v in ch.items() if v]
    out.append({"qid":f"math-m1-{n:02d}","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":{c:bool(v) for c,v in ch.items()},"method":method})
def gi(n,vals,method):
    s=[str(v) for v in vals]
    out.append({"qid":f"math-m1-{n:02d}","answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
def ev(d,f): return {c:f(v) for c,v in d.items()}

fall=F(13,2)*F(2000,1000)
mc(1,ev(dict(A=F(13,4),B=F(13,2),C=F(17,2),D=F(13)),lambda v:v==fall),"6.5 C/km times 2 km")
mc(2,ev(dict(A=(6,8),B=(5,7),C=(7,9),D=(4,10)),lambda p:all(t+9>14 and 3*t<27 for t in p)),"test both inequalities for both values")
gi(3,[F(95-15,10)],"(95-15)/10")
mc(4,ev(dict(A=(0,1),B=(0,0),C=(0,-1),D=(0,-3)),lambda p:p[0]==0 and p[1]==-(F(3)**p[0])),"point on graph with x=0")
gi(5,[12*s+1 for s in solve(4*x-7,x)],"solve 4n=7, compute 12n+1")
ang=F((6-2)*180,6)
mc(6,ev(dict(A=60,B=72,C=108,D=120),lambda v:v==ang),"(n-2)180/n, n=6")
pts=[(1,14),(2,16),(3,18),(4,20)]  # read from figure
mc(7,ev(dict(A=lambda t:2*t+12,B=lambda t:2*t+14,C=lambda t:14*t,D=lambda t:F(t,2)+12),lambda f:all(f(p)==q for p,q in pts)),"each function tested at the 4 plotted points (figure)")
tot=x**2+11*x+24
mc(8,ev(dict(A=x+3,B=x+8,C=x+11,D=x+21),lambda e:expand(e*(x+3)-tot)==0),"expression*(x+3) equals total identically")
data=[(1,3),(2,6),(4,10),(5,12),(6,13),(7,12),(8,16),(9,15)]  # figure
line=lambda t:3+F(18-3,10)*t
mc(9,ev(dict(A=2,B=3,C=4,D=6),lambda v:any(p==v and q==line(p) for p,q in data)),"data point on line y=3+1.5x (figure)")
tab=[(2,40),(4,20),(8,10)]
mc(10,ev(dict(A=20*x,B=80/x,C=60-10*x,D=80*R(1,2)**(x/2)),lambda e:all(simplify(e.subs(x,p)-q)==0 for p,q in tab)),"all three rows tested")
pct=F(1)/F(80,100)*100
mc(11,ev(dict(A=125,B=120,C=80,D=20),lambda v:v==pct),"y/x=1/0.8")
area=pi*(r+2)**2-pi*r**2
mc(12,ev(dict(A=4*pi,B=pi*(2*r+4),C=pi*(r**2+4*r+4),D=pi*(4*r+4)),lambda e:expand(e-area)==0),"symbolic equivalence")
mc(13,ev(dict(A=-221,B=-32,C=4,D=22),lambda v:simplify(2*real_root(v+5,3)+13-7)==0),"substitute with real cube root")
# 25x+40y = 480-30 ; choice equivalent iff proportional
def same(p,q):
    return Matrix([p,q]).rank()==1
mc(14,ev(dict(A=(8,5,90),B=(8,5,96),C=(5,8,90),D=(5,8,96)),lambda c:same(list(c),[25,40,8*60-30])),"proportional to 25x+40y=450")
gi(15,[(F(29,2)-F(5,2))/8*60],"(14.5-2.5)/8 h in minutes")
def one(mv): return Matrix([[mv,-10],[9,-15]]).det()!=0
mc(16,ev(dict(A=R(63,4),B=R(27,2),C=R(6),D=R(-6)),lambda v:not one(v)),"choice that cannot be m: determinant zero")
mc(17,ev(dict(A=R(8),B=R(12),C=R(27),D=R(81,2)),lambda v:set(solve(v*x**2-18,x))=={R(-3,2),R(3,2)}),"solution set of v x^2-4=14")
s=solve([y-4*x,y-x-21],[x,y],dict=True)
gi(18,[d[y] for d in s],"intersection y-coordinate")
# right angle at Q: PQ adjacent to P, PR hypotenuse
PQ,QR,PR=symbols('PQ QR PR',positive=True)
s=solve([PQ**2+QR**2-PR**2,5*PQ-3*PR,PQ+QR+PR-84],[PQ,QR,PR],dict=True)
gi(19,[d[PQ] for d in s],"solve cos, Pythagorean, perimeter")
lin=sqrt(R(216,96)); vol=40*lin**3
mc(20,ev(dict(A=R(90),B=R(135),C=R(160),D=R(405,2)),lambda v:simplify(v-vol)==0),"scale sqrt(216/96), cubed")
u=symbols('u',positive=True)
sols=solve(4*(u+1/u)-12,u)
vals={simplify(4*(s**2+s**-2)) for s in sols}
assert len(vals)==1
g2=vals.pop()
mc(21,ev(dict(A=144,B=44,C=36,D=28),lambda v:simplify(v-g2)==0),"u=5^a, u+1/u=3, g(2a)=4(u^2+u^-2)")
sa=F(5-0,20); sb=F(4-1,20)  # figure
mc(22,ev(dict(A=F(25,100),B=F(15,100),C=F(10,100),D=F(5,100)),lambda v:v==sa-sb),"slope difference from figure")
def fix(o):
    return o
print(json.dumps(out,indent=1))
