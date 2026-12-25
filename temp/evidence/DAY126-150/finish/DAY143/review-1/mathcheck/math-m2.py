import json
from fractions import Fraction as F
import sympy as sp
x,y,h,C,E,R,P,a,b,k,d,n=sp.symbols('x y h C E R P a b k d n')
out=[]
def mcq(q,res,method):
    t=[c for c,v in res.items() if v]
    ans=t[0] if len(t)==1 else ('none' if not t else 'multiple')
    out.append(dict(qid="math-m2-%02d"%q,answer=ans,choice_results={c:bool(v) for c,v in res.items()},method=method))
def grid(q,vals,method):
    vals=[str(v) for v in vals]
    ans=vals[0] if len(vals)==1 else ('none' if not vals else 'multiple')
    out.append(dict(qid="math-m2-%02d"%q,answer=ans,choice_results=None,all_answers=vals,method=method))

# 1 translate two points of a line of slope -5/3
p=[(F(0),F(0)),(F(3),F(-5))]; q=[(u-6,v-2) for u,v in p]
s=(q[1][1]-q[0][1])/(q[1][0]-q[0][0])
mcq(1,{c:s==v for c,v in zip('ABCD',[F(-5,3),F(-3,5),F(1,3),F(3,5)])},"slope of translated points")
# 2 per-day increase
fs=dict(A=6*x+95,B=94+8*x,C=25+11*x,D=91-12*x)
inc={c:f.subs(x,1)-f.subs(x,0) for c,f in fs.items()}
mcq(2,{c:v==max(inc.values()) for c,v in inc.items()},"largest signed daily increase")
grid(3,[35*48],"35*48")
# 4 box plot read from figure
box=dict(mn=4,q1=8,med=10,q3=20,mx=32)
mcq(4,{c:v==box['med'] for c,v in zip('ABCD',[10,14,18,20])},"median line of box plot read from figure")
mcq(5,{c:(py==0 and (px+3)*(px-7)==py) for c,(px,py) in zip('ABCD',[(-7,0),(7,0),(3,0),(0,7)])},"on both graphs")
sol=sp.solve(8*x-17-6*x-25,x)[0]
mcq(6,{c:2*sol==v for c,v in zip('ABCD',[6,8,21,42])},"solve linear")
# 7
S=lambda dd:500*sp.Integer(3)**dd
ch=dict(A=500*3**(24*h),B=500*sp.Integer(3)**(h/24),C=sp.Rational(500,24)*3**h,D=500*sp.Rational(3,24)**h)
mcq(7,{c:all(sp.simplify(f.subs(h,H)-S(sp.Rational(H,24)))==0 for H in [0,1,12,24,48,144]) for c,f in ch.items()},"P(h)=S(h/24)")
u=3*x+2
g=sp.solve(9*u-4*u+u-84,x)
mcq(8,{c:sp.solve(m*u-84,x)==g for c,m in zip('ABCD',[4,5,14,6])},"same solution set")
pts=[(F(r),F(pp,10)) for r in (2,3,7) for pp in (1,5,9)]
ch=dict(A=lambda e,r:e/r,B=lambda e,r:e*r,C=lambda e,r:r-e,D=lambda e,r:r/e)
mcq(9,{c:all(f(r/pp,r)==pp for r,pp in pts) for c,f in ch.items()},"test on sample R,P with E=R/P")
pines=F(100); oaks=pines*(1+F(150,100))
grid(10,[(oaks-pines)/oaks*100],"percent less")
L,M=sp.symbols('L M')
s=sp.solve([8*L+12*M-120,16*L+9*M-120],[L,M])
true=[(8,12),(16,9)]
eqs=dict(A=(3,8,120),B=(8,3,120),C=(8,12,120),D=(3,8,240))
def same(c):
    A,B,T=eqs[c]
    # proportional to L x + M y = 120
    return sp.Rational(A,T)==s[L]/120 and sp.Rational(B,T)==s[M]/120
mcq(11,{c:same(c) for c in eqs},"solve lengths; compare line "+str(s))
r=sp.real_roots(sp.Poly((x**2+9)*(x**2-16)*(x**2+4*x),x))
nr=len(set(r))
mcq(12,{c:nr==v for c,v in zip('ABCD',[1,2,3,4])},"distinct real roots")
lo,hi=[sp.solve(sp.Rational(9,5)*C+32-t,C)[0] for t in (59,68)]
iv=dict(A=(15,20),B=(15,36),C=(27,36),D=(sp.Rational(486,10),sp.Rational(648,10)))
mcq(13,{c:(l==lo and r_==hi) for c,(l,r_) in iv.items()},"convert bounds")
# 14 vertices from figure
V=[(0,0),(100,0),(100,52),(76,70),(0,70)]
ar=F(abs(sum(V[i][0]*V[(i+1)%5][1]-V[(i+1)%5][0]*V[i][1] for i in range(5))),2)
mcq(14,{c:ar==v for c,v in zip('ABCD',[5024,6568,6784,7000])},"shoelace on figure vertices")
# 15
t=sp.rad(28)
O=sp.Matrix([0,0]);T=sp.Matrix([0,1]);Pt=sp.Matrix([1/sp.tan(t),1])
# tangent at T is horizontal; angle at P between PT and PO
Q=Pt/Pt.norm()
v1=Pt-T; v2=Q-T
ang=sp.N(sp.acos(v1.dot(v2)/(v1.norm()*v2.norm()))*180/sp.pi,40)
assert abs(ang-round(ang))<1e-30
grid(15,[int(round(ang))],"coordinate model of tangent and circle")
s=sp.solve(sp.Poly(a*(x+1)+b*(x-4)-10*x+5,x).coeffs(),[a,b])
mcq(16,{c:s[a]*s[b]==v for c,v in zip('ABCD',[-75,7,10,21])},"match coefficients")
angA=180-74-48
grid(17,[180-angA-59],"angle sum in ADE then ABC (values from figure)")
data={20:44,30:52,40:50,50:72,60:68,70:86,80:93,90:92,100:109}
res=data[40]-(F(8,10)*40+26)
mcq(18,{c:res==v for c,v in zip('ABCD',[-18,-10,-8,8])},"actual minus predicted; point read from figure")
Fv=sp.symbols('Fv')
eq=sp.Poly(sp.Rational(240,100)+sp.Rational(35,100)*n-(Fv+sp.Rational(35,100)*(n-12)),n)
grid(19,[sp.solve(c_,Fv)[0] for c_ in eq.coeffs()],"equal cost for all n>=12")
# 20
disc=sp.discriminant((2*x-a)*(2*x-a-14)-k,x)
kv=sp.solve(disc,k)
assert len(kv)==1
ch=dict(A=-196,B=-49,C=(a+7)/sp.Integer(2),D=a**2+14*a)
mcq(20,{c:sp.simplify(kv[0]-v)==0 for c,v in ch.items()},"zero discriminant gives k="+str(kv[0]))
c2,c1,c0=sp.symbols('c2 c1 c0')
f=c2*n**2+c1*n+c0
s=sp.solve([f.subs(n,0),f.subs(n,40)-2800,f.subs(n,100)-2800],[c2,c1,c0])
g=f.subs(s); vx=sp.solve(sp.diff(g,n),n)[0]; mx=g.subs(n,vx); assert s[c2]<0
mcq(21,{c:mx==v for c,v in zip('ABCD',[2800,3430,4000,4900])},"fit quadratic, vertex value")
side=sp.symbols('side',positive=True)
sd=sp.solve(3*sp.pi*side/2-120*sp.pi,side)[0]
area=sp.expand(sp.sqrt(3)/4*sd**2+3*sp.pi*(sd/2)**2/2)
A_=area.coeff(sp.sqrt(3)); B_=area.coeff(sp.pi)
assert sp.simplify(area-A_*sp.sqrt(3)-B_*sp.pi)==0 and A_.is_integer and B_.is_integer
grid(22,[A_+B_],"side %s, area %s"%(sd,area))
print(json.dumps(out,indent=1))
