import json, math
from fractions import Fraction as F
import sympy as sp
x,y,n,k,a,b,t=sp.symbols('x y n k a b t')
out=[]
def mc(i,res,method):
    s=[c for c in "ABCD" if res[c]]
    out.append(dict(qid=f"math-m2-{i:02d}",answer=s[0] if len(s)==1 else ("none" if not s else "multiple"),choice_results={c:bool(res[c]) for c in "ABCD"},method=method))
def gi(i,vals,method):
    vals=[str(v) for v in vals]
    out.append(dict(qid=f"math-m2-{i:02d}",answer=vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),choice_results=None,all_answers=vals,method=method))
def ch(d,f): return {c:f(v) for c,v in d.items()}
def opts(*v): return dict(zip("ABCD",v))

mc(1,ch(opts(x-8,x+8,3*x,5*x-8),lambda g:all(g.subs(x,u)==v for u,v in [(4,12),(9,17),(15,23)])),"substitute all table rows")
S={r**2 for r in sp.solve(4*x**2-9-91,x)}
mc(2,ch(opts(5,25,96,100),lambda v:S=={v}),"solve and square")
def line(m,c): return m<0 and c>0
mc(3,ch(opts((4,-7),(4,7),(-4,-7),(-4,7)),lambda p:line(*p)),"negative slope, positive intercept")
mc(4,ch(opts((-2,3*n+8),(-3,5-4*n),(13,1-6*n),(-9,n/2-10)),lambda e:sp.simplify(e[1].subs(n,-2)-e[0])==0),"substitute n=-2")
# figure: Oysters (0,40)-(6,70), Mussels (0,20)-(6,80)
O=lambda t:40+F(30,6)*t; M=lambda t:20+F(60,6)*t
ts=[F(i,100) for i in range(401,601)]
mc(5,opts(all(O(t)>M(t) for t in ts),all(M(t)>O(t) for t in ts),all(M(t)==O(t) for t in ts),all(O(u)<O(v) for v,u in zip(ts,ts[1:]))),"compare figure lines for 4<t<=6")
r=F(40,6*60)
mc(6,ch(opts(F(9,1),F(20,3),F(1,9),F(1,15)),lambda v:v==r),"40 s : 360 s")
V=6*sp.pi*sp.Rational(8,12)**2*3
mc(7,ch(opts(8*sp.pi,12*sp.pi,24*sp.pi,32*sp.pi),lambda v:sp.simplify(v-V)==0),"6*pi*r^2*h in feet")
f=(x+3)*(x-11); xv=sp.solve(sp.diff(f,x),x)[0]
mc(8,ch(opts(-3,4,7,8),lambda v:v==xv),"derivative zero")
# remaining rectangle: x by x-3 with x(x-3)=180
s=[r for r in sp.solve(x*(x-3)-180,x) if r>0][0]
mc(9,opts(s-3==min(s,s-3),s-3==3,s-3==s,s-3==3*s),"reasoned: remaining rectangle is x by x-3 (strip width 3, strip area 3x=%s)"%(3*s))
# cubic from extrema in figure
c3,c2,c1,c0=sp.symbols('c3 c2 c1 c0')
p=c3*x**3+c2*x**2+c1*x+c0; d=sp.diff(p,x)
sol=sp.solve([p.subs(x,2)-6,p.subs(x,4)+4,d.subs(x,2),d.subs(x,4)],[c3,c2,c1,c0]); g=p.subs(sol)
cnt=sum(1 for kk in range(-100,101) if len(set(sp.real_roots(sp.Poly(g-2*kk,x))))==3)
mc(10,ch(opts(11,9,6,4),lambda v:v==cnt),f"cubic from extrema, root count over integer k = {cnt}")
T=next(s for s in range(0,1000) if F(940)-62-F(7,2)*s<150)
gi(11,[T],"least integer t with 878-3.5t<150")
def ok(v):
    L=[14,8,19,v,11,14]; return max(L)-min(L)==17 and v==max(L)
mc(12,ch(opts(9,17,25,36),ok),"range and maximum condition")
gi(13,[max(sp.solve(-2*x**2+36*x-130,x))],"larger root")
# translation right 4: points of p shifted
pts=[(u,F(5*u-6,2)) for u in range(-3,4)]
mc(14,ch(opts((5,-2,-14),(5,-2,10),(5,-2,26),(9,-2,6)),lambda e:all(e[0]*(u+4)+e[1]*v==e[2] for u,v in pts)),"shifted points satisfy equation")
A,B=sp.symbols('A B',positive=True)
sols=sp.solve([A*B*A*B**5-144],[A],dict=True)
gi(15,sorted({sp.simplify(A*B**3).subs(s_) for s_ in sols}),"p*r=(a b^3)^2=144")
X=sp.symbols('X')
area=((2*X-1)*k)*((X+3)*k)
mc(16,ch(opts(k**2*(2*X**2+5*X-3),k**2*(2*X**2+7*X-3),k*(2*X**2+5*X-3),k*(2*X**2+7*X-3)),lambda e:sp.expand(e-area)==0),"scale both dimensions")
# B origin, A=(0,20), D 8 from A, E on AC with DE=6 perpendicular to AB
c=sp.symbols('c',positive=True)
Av=(0,20);C=(c,0);tt=sp.Rational(8,20);E=(c*tt,20-20*tt)
cv=sp.solve(E[0]-6,c)[0]
gi(17,[sp.sqrt((C[0]-E[0])**2+(C[1]-E[1])**2).subs(c,cv)],"coordinates")
# x north, z up
th=math.radians(28);e=math.radians(40)
normal=(-math.sin(th),math.cos(th)); sun=(-math.cos(e),math.sin(e))
ang=math.degrees(math.acos(sum(i*j for i,j in zip(normal,sun))))
assert abs(ang-round(ang))<1e-9
gi(18,[round(ang)],"angle between panel normal and sun vector")
gi(19,[r for r in sp.solve((a-3)**2+(9-1)**2-100,a) if r>0],"positive root of circle equation")
av=sp.solve(a*10*(10-40)-F(15,2),a)[0]; h=av*x*(x-40)
hm=h.subs(x,sp.solve(sp.diff(h,x),x)[0])
mc(20,ch(opts(10,15,20,40),lambda v:v==hm),"fit a, vertex height")
mc(21,ch(opts(F(40),F(25),F(45,2),F(20)),lambda L:2*100+4*10*L==1000),"surface area")
pct=(F(105,100)/F(70,100)-1)*100
mc(22,ch(opts(F(25),F(100,3),F(35),F(50)),lambda v:v==pct),"0.7x=1.05y")
print(json.dumps(out,indent=1,default=str))
