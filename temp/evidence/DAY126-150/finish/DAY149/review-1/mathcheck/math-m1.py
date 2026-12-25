import json
from fractions import Fraction as F
import sympy as sp
x,y,t,g,d=sp.symbols('x y t g d')
out=[]
def mc(n,res,method):
    true=[k for k,v in res.items() if v]
    a=true[0] if len(true)==1 else ("none" if not true else "multiple")
    out.append({"qid":"math-m1-%02d"%n,"answer":a,"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def gi(n,vals,method):
    a=[str(v) for v in vals]
    out.append({"qid":"math-m1-%02d"%n,"answer":a[0] if len(a)==1 else ("none" if not a else "multiple"),"choice_results":None,"all_answers":a,"method":method})
def eq(a,b): return sp.simplify(a-b)==0
def vals(n,ch,v,method): mc(n,{k:eq(c,v) for k,c in ch.items()},method)
R=sp.Rational
# 1 post opposite the 30 degree angle
L=sp.symbols('L',positive=True); v=sp.solve(sp.sin(sp.pi/6)*L-14,L)[0]
vals(1,dict(A=7,B=28,C=14*sp.sqrt(2),D=14*sp.sqrt(3)),v,"sin30 = 14/L")
mc(2,{k:24*h-16*h==48 for k,h in dict(A=2,B=3,C=6,D=8).items()},"difference of sales equals 48")
P,Q=2,5
mc(3,dict(A=Q>P+1 and Q>4*P,B=Q>P+1 and Q<4*P,C=Q<P+1 and Q>4*P,D=Q<P+1 and Q<4*P),"substitute (2,5)")
f=lambda n:85+6*(n-10)
mc(4,{k:v==f(11) for k,v in dict(A=F(29,2),B=79,C=91,D=510).items()},"f(x)=85+6(x-10)")
pts=[(0,2),(1,6),(2,18)]
mc(5,{k:all(fn(a)==b for a,b in pts) for k,fn in dict(A=lambda a:3*F(2)**a,B=lambda a:4*a+2,C=lambda a:2*F(3)**a,D=lambda a:2*F(1,3)**a).items()},"figure points (0,2),(1,6),(2,18)")
h=[F(40)]
for i in range(2): h.append(h[-1]*F(11,10))
mc(6,{k:v==h[2] for k,v in dict(A=40*F(1,10)**2,B=40+2*F(1,10),C=40*F(11,10)**3,D=40*F(11,10)**2).items()},"iterate 10% growth twice")
A=20*F(15,5)**2
mc(7,{k:v==A for k,v in dict(A=60,B=180,C=300,D=540).items()},"area scales by (15/5)^2")
xp=sp.symbols('xp',positive=True)
vals(8,dict(A=11/xp,B=30/xp,C=5/(xp+6),D=(6*xp+5)/xp),6+5/xp,"symbolic equivalence")
mc(9,{k:(v+4)==0 for k,v in dict(A=-4,B=0,C=4,D=9).items()},"denominator zero")
vals(10,dict(A=sp.pi/10,B=sp.pi/5,C=2*sp.pi/5,D=5/sp.pi),2*sp.pi/10,"2pi/10")
gi(11,[F(41,50)],"titanium not cracked 41 of 50")
off={4-11,13-20}; assert len(off)==1
assert F(20-11,3)==F(32-20,4)
gi(12,[32+off.pop()],"constant vertical shift")
now=(6*4)+9
mc(13,{k:v-9==4*6 for k,v in dict(A=33,B=39,C=60,D=69).items()},"curtain 9 years ago = 4*6")
def line(p,q):
    m=F(q[1]-p[1],q[0]-p[0]); return m,p[1]-m*p[0]
m1,b1=line((-2,9),(4,5)); m2,b2=line((3,2),(12,-4))
sols="none" if m1==m2 and b1!=b2 else "inf" if m1==m2 else "one"
mc(14,dict(A=sols=="none" and m1==m2 and b1!=b2,B=sols=="one" and m1!=m2 and b1!=b2,C=sols=="one" and m1!=m2 and b1==b2,D=sols=="inf" and m1==m2 and b1==b2),"slopes %s,%s intercepts %s,%s"%(m1,m2,b1,b2))
m,b=line((4,330),(10,240)); assert m*18+b==120
gi(15,[-b/m],"linear fit, set y=0")
c,yy=sp.symbols('c yy'); s=sp.solve([15-2*yy-27,35+2*yy-c],[yy,c],dict=True)
gi(16,[r[c] for r in s],"substitute x=5 and solve")
r=F(30-6,15)
mc(17,{k:v==r for k,v in dict(A=F(2,5),B=F(5,8),C=F(8,5),D=24).items()},"(30-6)/15")
tp=[(F(98,10),F(3)),(F(2),F(7)),(F(5),F(1,2))]
ch=dict(A=sp.sqrt(2*d/g),B=sp.sqrt(d/(2*g)),C=2*d/g,D=sp.sqrt(2*d)/g)
mc(18,{k:all(eq(e.subs({d:R(1,2)*gv*tv**2,g:gv}),tv) for gv,tv in [(R(49,5),3),(2,7),(5,R(1,2))]) for k,e in ch.items()},"d=g t^2/2 round trip at samples")
th=sp.rad(28); dist=90*sp.cos(th)/sp.sin(th)
ch=dict(A=90*sp.tan(th),B=90*sp.cos(th),C=90/sp.sin(th),D=90/sp.tan(th))
mc(19,{k:abs(sp.N(e-dist,50))<sp.Float('1e-40') for k,e in ch.items()},"tan28 = 90/distance (numeric)")
gi(20,[(F(18,10)/F(125,100)-1)*100],"1.8c/1.25c - 1")
a_,b_=sp.symbols('a_ b_')
s=sp.solve([a_+150-650,a_*b_+150-450],[a_,b_],dict=True)
gi(21,[r[a_] for r in s if 0<r[b_]<1],"figure: c=150, (0,650), (1,450)")
poly=sp.Poly(sp.expand((x**2+10)**2-17*x*(x**2+10)+72*x**2),x)
roots=sp.real_roots(poly); assert len(set(roots))==4 and 0 not in roots
pr=sp.nsimplify(1)
prod=sp.prod(sp.solve(poly.as_expr(),x))
prod=sp.radsimp(sp.expand(prod))
mc(22,{k:eq(sp.expand(prod),v) for k,v in dict(A=10,B=17,C=72,D=100).items()},"quartic x^4-17x^3+...+100, four real roots, product")
print(json.dumps(out,indent=1))
