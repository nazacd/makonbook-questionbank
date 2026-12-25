import json
from fractions import Fraction as F
import sympy as sp
x,y,n,m,k,d,h,s,v=sp.symbols('x y n m k d h s v',real=True)
R=sp.Rational
out=[]
def mc(q,res,method):
    t=[c for c in 'ABCD' if res[c]]
    a=t[0] if len(t)==1 else ('none' if not t else 'multiple')
    out.append({"qid":"math-m2-%02d"%q,"answer":a,"choice_results":{c:bool(res[c]) for c in 'ABCD'},"method":method})
def gr(q,sols,method):
    vals=[str(z) for z in sols]
    out.append({"qid":"math-m2-%02d"%q,"answer":vals[0] if len(vals)==1 else ('none' if not vals else 'multiple'),"choice_results":None,"all_answers":vals,"method":method})
def ch(d_,f): return {c:f(v_) for c,v_ in d_.items()}

mc(1,ch(dict(A=4000,B=1000,C=700,D=400),lambda p:F(8,100)*p+24==56),"test 0.08n+24=56 exactly")
area=sp.expand((4*x-9)*(4*x-9))
mc(2,ch(dict(A=16*x**2-72*x+81,B=16*x**2-36*x+81,C=16*x**2-81,D=16*x**2+81),lambda e:sp.expand(e-area)==0),"expand side squared")
p=sp.Symbol('p')
gr(3,sp.solve(80*(1+p/100)-92,p),"solve 80(1+p/100)=92")
sol=sp.solve(5*(2*x-1)-(14-3*(1-2*x)),x); assert len(sol)==1
mc(4,ch(dict(A=R(7,4),B=4,C=7,D=8),lambda c:2*sol[0]-1==c),"solve for x, evaluate 2x-1")
mc(5,ch(dict(A=(0,8),B=(1,0),C=(2,5),D=(5,2)),lambda P:3*P[0]+2*P[1]==16 and 5*P[0]-P[1]==5),"substitute into both lines")
mc(6,ch(dict(A=5*sp.sqrt(3)/3,B=sp.Integer(5),C=5*sp.sqrt(3),D=sp.Integer(25)),lambda c:c>0 and sp.simplify(3*c**2-75)==0),"test 3d^2=75, d>0")
mc(7,ch(dict(A=R(2),B=R(8,3),C=R(8),D=R(48)),lambda c:R(1,3)*sp.pi*R(12,2)**2*c==96*sp.pi),"cone volume with r=6")
L=sp.Symbol('L',positive=True)
# area factor 1+125/100, similar figures: length factor is its square root
f=sp.sqrt(1+R(125,100))
gr(8,sp.solve(f*L-L-6,L),"length ratio sqrt(2.25); solve rL-L=6")
S={r for r in sp.solve(x**2-11-25,x)}
mc(9,ch(dict(A={6},B={-6,6},C={-18,18},D={614}),lambda c:{sp.Integer(i) for i in c}==S),"solution set of x^2-11=25")
# apex at (0,h) above base from (-16,0) to (16,0)
hs=[r for r in sp.solve(16**2+h**2-34**2,h) if r>0]; assert len(hs)==1
mc(10,ch(dict(A=2*sp.sqrt(33),B=sp.Integer(30),C=sp.Integer(34),D=2*sp.sqrt(353)),lambda c:sp.simplify(c-hs[0])==0),"Pythagorean altitude")
a,b=sp.symbols('a b')
pts=[(3,285),(7,425),(10,530)]
L_=sp.solve([a*t+b-w for t,w in pts],[a,b],dict=True); assert len(L_)==1
mc(11,ch(dict(A=5,B=7,C=12,D=19),lambda c:L_[0][a]*c+L_[0][b]==50*c+105),"fit all 3 table points, test equality")
mc(12,ch(dict(A=lambda v:42*v,B=lambda v:35*v+7,C=lambda v:11*v+35,D=lambda v:7*v+35),lambda g:all(g(i)==35+sum([7]*i) for i in range(0,50))),"fee 35 plus 7 per visit")
ms=[r for r in sp.solve(sp.discriminant(4*x**2+2*x+18-(m*x-7),x),m) if r>0]; assert len(ms)==1
xs=sp.solve(4*x**2+2*x+18-(ms[0]*x-7),x); assert len(xs)==1
mc(13,ch(dict(A=R(5,2),B=R(11,4),C=R(5),D=R(22)),lambda c:c==xs[0]),"zero discriminant with m>0")
subs=4200-2350
# random sample drawn from subscribers only -> generalize to all subscribers
gr(14,[subs],"reasoned: random sample was drawn from subscribers only, so results generalize to all 4200-2350 subscribers")
# figure: Tickets through (0,90),(90,0); Revenue through (0,60),(120,0)
sol=sp.solve([x+y-90,5*x+10*y-600],[x,y]); assert (sol[x],sol[y])==(60,30)
assert F(60,1)+F(0)*1==60 and 5*0+10*60==600 and 5*120==600
mc(15,{"A":(sol[x],sol[y])==(30,60),"B":(5*sol[x],10*sol[y])==(60,30),"C":(sol[x],sol[y])==(60,30),"D":5*60+10*0==600},"intersection of x+y=90 and 5x+10y=600 (matches figure)")
mc(16,ch(dict(A=10,B=11,C=17,D=23),lambda c:not(c-17>=-6)),"test each value for failing the inequality")
# figure points (0,4),(2,9); curve also passes near (1,6)
mc(17,ch(dict(A=lambda t:R(3,2)*4**t,B=lambda t:4*R(9,4)**t,C=lambda t:4*R(5,2)**t,D=lambda t:4*R(3,2)**t),lambda g:g(0)==4 and g(2)==9),"test points (0,4),(2,9) from figure")
ks=sp.solve(((3*x+k)/4-(x-5*k)/6-14).subs(x,2*k-3),k)
gr(18,ks,"substitute x=2k-3 and solve")
P=3*s**2-48*s+320
crit=sp.solve(sp.diff(P,s),s)
mn=min(P.subs(s,c) for c in [0,15]+[c for c in crit if 0<=c<=15])
assert sp.expand(3*(s-crit[0])**2+mn-P)==0
gr(19,[mn],"minimum on [0,15], verified vertex form")
mc(20,ch(dict(A=(-10,3),B=(-8,-1),C=(1,6),D=(6,-1)),lambda P:(P[0]+4)**2+(P[1]-3)**2<34),"squared distance < 34")
def inc(f):
    dv=sp.diff(f,x)
    if f.has(sp.Abs):
        g=[f.subs(x,R(i,10)) for i in range(-100,101)]
        return all(bool(q>p) for p,q in zip(g,g[1:]))
    return sp.solveset(dv<=0,x,sp.S.Reals)==sp.S.EmptySet
mc(21,ch(dict(A=6*x**2+1,B=7*sp.Abs(x)-5,C=9*R(2,5)**x,D=R(1,2)*R(17,10)**x),inc),"derivative positive for all real x (grid test for abs)")
# vertex (0,0), top edge endpoints (+-45/2,36); water level y=36-12
w=sp.solve(y*36-(36-12)*R(45,2),y)
gr(22,[2*w[0]],"similar triangles: half-width on side line at height 24")
print(json.dumps(out,indent=1))
