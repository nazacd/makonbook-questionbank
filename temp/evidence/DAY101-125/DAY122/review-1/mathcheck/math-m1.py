import json
from fractions import Fraction as F
import sympy as sp
out=[]
x,y,k,r,w,n=sp.symbols('x y k r w n',real=True)
R=sp.Rational
def mc(q,ch,test,method):
    res={l:bool(test(v)) for l,v in ch.items()}
    t=[l for l in res if res[l]]
    out.append(dict(qid="math-m1-%02d"%q,answer=t[0] if len(t)==1 else ("none" if not t else "multiple"),choice_results=res,method=method))
def gr(q,sols,method):
    s=sorted(set(sols))
    out.append(dict(qid="math-m1-%02d"%q,answer=str(s[0]) if len(s)==1 else ("none" if not s else "multiple"),choice_results=None,all_answers=[str(v) for v in s],method=method))

mc(1,dict(A=22,B=94,C=100,D=112),lambda v:v==118-6*4,"evaluate L(4)")

# figure 2: boundary lines read through (-6,-6),(6,0) and (-3,6),(6,-3); region above rising, below falling, solid
def line(p,q):
    m=F(q[1]-p[1],q[0]-p[0]); return lambda t:p[1]+m*(t-p[0])
lo=line((-6,-6),(6,0)); hi=line((-3,6),(6,-3))
assert lo(4)==hi(4)==-1 and lo(-2)==-4 and lo(0)==-3 and hi(0)==3 and hi(3)==0
mc(2,dict(A=(2,-3),B=(4,3),C=(-3,2),D=(-2,-5)),lambda p:lo(p[0])<=p[1]<=hi(p[0]),"test each point against both inequalities read from figure")

f=line((0,5),(16,45)); assert f(2)==10 and f(10)==30
mc(3,dict(A=F(2,5),B=1,C=F(5,2),D=5),lambda v:all(f(a+1)-f(a)==v for a in range(16)),"slope of best-fit line from figure")

mc(4,dict(A=R('2.25'),B=R('4.5'),C=R('6.75'),D=9),lambda v:v==R(54*4,4**2+8),"evaluate C(4)")

p=lambda t:F(7,4)*t
ws=[F(i,7) for i in range(1,200)]
mc(5,dict(A=lambda t:p(t)+3,B=lambda t:p(t)*3,C=lambda t:p(t)/3,D=lambda t:p(t)*9),lambda g:all(p(3*t)==g(t) for t in ws),"compare p(3w) with each described change for many positive w")

gr(6,[max(sp.solve((x+11)*(x-2)*(2*x-9),x))],"largest root")
gr(7,[c for c in range(1,5000) if F(45,100)*c==234],"search capacity with 45% = 234")
gr(8,[L for L in range(27) if 90*L+20*(26-L)==1150],"search long count")

sq=[v for v in sp.solve(sp.Eq(64/x**2,49),x)]
assert len(sq)==2
mc(9,dict(A=R(7,8),B=R(8,7),C=R(64,49),D=R(64,7)),lambda v:v==max(sq),"solve 64/x^2=49, take greater")
mc(10,dict(A=15,B=20,C=21,D=28),lambda v:F(v+v+5+v+13,3)==21,"mean equals 21")

a,b,c=sp.symbols('a b c')
pts=[(-2,23),(0,9),(2,3),(4,5),(6,15)]
s=sp.solve([a*X*X+b*X+c-Y for X,Y in pts],[a,b,c],dict=True)
assert len(s)==1
q=a*x**2+b*x+c
gr(11,[q.subs(s[0]).subs(x,-2)+q.subs(s[0]).subs(x,4)],"fit quadratic to all five points, f(-2)+f(4)")

rp=sp.symbols('rp',positive=True)
inc=sp.pi*(rp+3)**2-sp.pi*rp**2
mc(12,dict(A=9*sp.pi,B=6*sp.pi*rp,C=sp.pi*(3*rp+9),D=sp.pi*(6*rp+9)),lambda v:sp.expand(v-inc)==0,"area difference identity")

gr(13,[v for v in sp.solve(2*x**2-(x+28),x) if v>0],"positive root of 2x^2=x+28")

m=R(1,6)
mc(14,dict(A=R(1,6),B=-R(1,6),C=-6,D=6),lambda s_:s_*m==-1,"product of slopes is -1")

wp=[v for v in sp.solve(x*(x+5)-84,x) if v>0]; assert len(wp)==1
mc(15,dict(A=38,B=28,C=19,D=12),lambda v:v==2*(wp[0]+wp[0]+5),"solve w(w+5)=84, perimeter")

l1=line((-5,0),(0,5)); l2=line((0,1),(1,0))
sol=sp.solve([y-(x+l1(0)),y-(l2(0)-x)],[x,y]); assert l1(1)-l1(0)==1 and l2(1)-l2(0)==-1
mc(16,dict(A=11,B=10,C=3,D=-5),lambda v:4*sol[x]+sol[y]==v,"intersection from figure, substitute into 4x+y")

gr(17,[sp.solve(sp.Eq(x/40,R(6,15)),x)[0]],"proportion")

# circle: (x+5)^2+(y-2)^2 = 29 - k/2 must be positive (a circle, not a point)
rad2=lambda K: R(25+4)-R(K)/2
assert sp.expand(2*((x+5)**2+(y-2)**2-(29-k/2))-(2*x**2+2*y**2+20*x-8*y+k))==0
ks=[F(i,2) for i in range(-400,401)]
mc(18,dict(A=lambda K:K<58,B=lambda K:K<=58,C=lambda K:K<29,D=lambda K:0<K<58),lambda cond:all(cond(K)==(rad2(sp.Rational(K.numerator,K.denominator))>0) for K in ks),"complete square; radius^2>0 tested on many k")

# right angle at R: legs QR=5, PR=2
tP=F(5,2); tQ=F(2,5)
gr(19,[tP+tQ],"tan Q is reciprocal of tan P")

C=lambda t:F(5,2)*t+5
mc(20,dict(A=4,B=6,C=25,D=30),lambda d:all(C(t+d)-C(t)==10 for t in range(1,20)),"weight difference giving $10 difference")

xs=sp.solve(sp.Eq(4*x-3*k,5*k+20),x)[0]
mc(21,dict(A=k/2+5,B=2*k+20,C=2*k+5,D=8*k+5),lambda e:sp.simplify(e-xs)==0,"solve for x")

# AB=AC: base angles B=C=180-118
base=180-118
mc(22,dict(A=118,B=62,C=59,D=56),lambda A:A+2*base==180,"base angles from exterior angle, angle sum")
print(json.dumps(out,indent=1))
