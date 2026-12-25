import json
from fractions import Fraction as F
from sympy import symbols, Rational as R, sqrt, pi, solve, simplify, expand, Eq, nsimplify, factor
x,p,t=symbols('x p t')
out=[]
def mc(q,res,method):
    ok=[k for k,v in res.items() if v]
    a=ok[0] if len(ok)==1 else ('none' if not ok else 'multiple')
    out.append({"qid":"math-m2-%02d"%q,"answer":a,"choice_results":res,"method":method})
def gi(q,sols,method):
    s=[str(v) for v in sols]
    out.append({"qid":"math-m2-%02d"%q,"answer":s[0] if len(s)==1 else ('none' if not s else 'multiple'),"choice_results":None,"all_answers":s,"method":method})
L='ABCD'
def each(vals,test): return {k:bool(test(v)) for k,v in zip(L,vals)}

# 1
pts=[(-1,17),(0,13),(1,9)]
m=F(pts[1][1]-pts[0][1],pts[1][0]-pts[0][0]); b=13
assert all(y==m*X+b for X,y in pts)
gi(1,solve(Eq(int(m)*x+b,-11),x),"fit line to table, solve y=-11")
# 2: judge meaning of 54 in P=8c-54
P=lambda c:8*c-54
import math
facts={'A':P(1)-P(0)==54,'B':min(c for c in range(100) if P(c)>0)==54,'C':False,'D':-P(0)==54}
mc(2,facts,"reasoned: per-car charge is 8, break-even needs 7 cars, profit varies with c, 54 = cost at c=0 (supplies)")
# 3
d=F(36)*F(45,60)
mc(3,each([F(1620),F(48),F(27),F(162,10)],lambda v:v==d),"distance = speed*time in hours")
# 4
leg=sqrt(37**2-12**2); V=R(1,2)*12*leg*9
mc(4,each([1890,1998,3780,3996],lambda v:simplify(v-V)==0),"other leg by Pythagoras, triangle area*height")
# 5
mc(5,each([4*x**2-2*x-42,2*x-7,2*x+7,4*x+7],lambda e:expand(e*(2*x-7)-(4*x**2-49))==0),"length*width == area identically")
# 6
mc(6,each([81*pi,36*pi,18*pi,9*pi],lambda v:v==pi*9**2),"circle area")
# 7
mc(7,each([5*x-4,5*x+4,4-5*x,-20*x],lambda e:expand(e*(2*x+9)-(5*x*(2*x+9)-4*(2*x+9)))==0),"identity check")
# 8
h=R(82)*9/sqrt(9**2+40**2)
mc(8,each([R(9),R(18),R(1845,100),R(80)],lambda v:v==h),"rise = slope length * 9/sqrt(9^2+40^2)")
# 9
gi(9,[s for s in solve(x**2-5*x-84,x) if s>0],"intersect, keep positive x (y=84>0)")
# 10
fs=[(72,R(5,4)),(60,R(3,2)),(40,R(9,4)),(90,R(3,2))]
mc(10,each(fs,lambda f:f[1]**2==1+R(125,100) and f[0]*f[1]==90),"2-year factor 2.25 and A(1)=90")
# 11
k=expand(6*(R(5,2)*x+7)-15*x); assert k.free_symbols==set()
gi(11,[k],"substitute line into 6y-15x")
# 12
T=F(100); V1=F(60); C1=T-V1; C2=T*F(125,100)-V1*F(140,100); ch=(C2-C1)/C1*100
mc(12,each([F(-15),F(8,10),F(1),F(25,10)],lambda v:v==ch),"members = total - visitors; percent change")
# 13
gi(13,[n for n in range(8,100000) if F(225,100)*(n-8)==94+F(65,100)*n],"exhaustive search on sales = cost")
# 14 figure: vertex (8,72), intercept (0,-56)
a=symbols('a'); av=solve(a*(0-8)**2+72+56,a)[0]; net=av*(p-8)**2+72
assert net.subs(p,2)==0 and net.subs(p,14)==0
cost=-net.subs(p,0); rev=expand(net+cost)
mc(14,each([2,8,14,16],lambda v:v>0 and rev.subs(p,v)==0),"revenue = net + 56 (revenue 0 at p=0); solve revenue=0")
# 15
sols=[s for s in solve((x+2)**2-(4*x+53),x) if sqrt(4*s+53)-2==s]
mc(15,each([-7,0,7,49],lambda v:v==sum(sols)),"solve squared equation, reject extraneous; solutions %s"%sols)
# 16
est=F(60-45,60)*480
mc(16,each([15,120,160,360],lambda v:v==est),"sample missed proportion * 480")
# 17: all admissible 24-crate sets have mean 42, values in [40,44], so variance<=4
def stats(l):
    mu=F(sum(l),len(l)); return mu,sum((v-mu)**2 for v in l)/len(l)
res={k:True for k in L}
for s in [[42]*24,[40]*12+[44]*12,[41]*12+[43]*12,[40]+[42]*22+[44]]:
    m0,v0=stats(s); m1,v1=stats(s+[15,69])
    for k,c in zip(L,[m1==m0 and v1>v0,m1==m0 and v1==v0,m1==m0 and v1<v0,m1>m0 and v1>v0]):
        res[k]&=c
mc(17,res,"added pair averages 42 and lies 27 from mean (>max deviation 2); checked extreme data sets")
# 18: numeric coordinates, k at y=1, m at y=0
from math import radians,tan,acos,degrees,hypot
def apb(X):
    r=190-4*X  # acute side angle at B, to the right
    if not(0<X<90 and 0<r<90): return None
    Ax,Bx=0.0,0.3; tA,tB=tan(radians(X)),tan(radians(r))
    # A=(Ax,1), B=(Bx,0): 1-(px-Ax)tA = (px-Bx)tB
    px=(1+Ax*tA+Bx*tB)/(tA+tB); py=(px-Bx)*tB
    u=(Ax-px,1-py); v=(Bx-px,-py)
    return degrees(acos((u[0]*v[0]+u[1]*v[1])/hypot(*u)/hypot(*v)))
mc(18,each([19,35,38,57],lambda X:apb(X) is not None and abs(apb(X)-85)<1e-7),"figure: coordinate model with parallel lines, compute angle APB")
# 19
c=symbols('c'); gi(19,[(-4*x+solve(-12+c-2,c)[0]).subs(x,0)],"slope -4 through (3,2)")
# 20
gi(20,solve(Eq(3-2*(4-x),5*x-17),x),"solve linear equation")
# 21
Ph=lambda h:40*R(85,100)**h; drop=Ph(1)-Ph(2)
mc(21,each([R(1110,100),R(6),R(510,100),R(434,100)],lambda v:v==drop),"P(1)-P(2)")
# 22
mc(22,each([6,5,4,3],lambda w:F(1,w)+F(1,w+3)==F(1,2)),"rates: 1/w+1/(w+3)=1/2")
print(json.dumps(out,indent=1,default=str))
