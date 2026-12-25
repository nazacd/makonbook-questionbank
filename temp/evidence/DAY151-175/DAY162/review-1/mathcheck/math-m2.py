import json
from fractions import Fraction as F
import sympy as sp
x,y,k,a,t,h,g,w,M=sp.symbols('x y k a t h g w M',real=True)
R=sp.Rational
out=[]
def mc(i,res,method):
    tr=[c for c,v in res.items() if v]
    out.append({"qid":"math-m2-%02d"%i,"answer":tr[0] if len(tr)==1 else ("none" if not tr else "multiple"),"choice_results":{c:bool(v) for c,v in res.items()},"method":method})
def grid(i,sols,method):
    s=[str(v) for v in sols]
    out.append({"qid":"math-m2-%02d"%i,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})

r=set(sp.solveset(x**4-625,x,sp.S.Reals))
mc(1,{c:set(v)==r for c,v in dict(A=[-5,5],B=[5],C=[-25,25],D=[625]).items()},"real roots of x^4-625")
e=sp.sqrt(x+1+4*sp.sqrt(x-3))
ch=dict(A=sp.sqrt(x-3)+2,B=sp.sqrt(x-3)+4,C=sp.sqrt(x+1)+2,D=sp.sqrt(x+1)+2*(x-3)**R(1,4))
mc(2,{c:all(abs(sp.N((e-v).subs(x,p),40))<sp.Float('1e-30') for p in [R(31,10),4,7,12,28,103,1000]) for c,v in ch.items()},"high-precision numeric identity on x>3")
mc(3,{c:96*F(1,2)**n==12 for c,n in dict(A=2,B=3,C=4,D=8).items()},"substitute n")
mc(4,{c:v==4*3**3 for c,v in dict(A=12,B=36,C=64,D=108).items()},"1 yd^3 = 27 ft^3")
mc(5,{c:F(v,100)==F(3,12) for c,v in dict(A=4,B=20,C=25,D=400).items()},"rise/run as percent")
# points read from figure
pts=[(16,2),(17,2.5),(19,3),(20,4.5),(22,4),(24,6),(25,8),(27,7.5),(28,10),(30,11.5)]
P=(24,6)
md=F(sum(p[0] for p in pts),10); mm=sum(F(str(p[1])) for p in pts)/10
mc(6,dict(A=P in pts and P==(24,6),B=(6,24) in pts,C=sum(1 for p in pts if p[1]==6)==24,D=(md,mm)==(24,6)),"reasoned: a scatterplot point is one coin (diameter, mass); P read from figure as (24,6)")
diff=30*12-15*6
mc(7,{c:v==diff for c,v in dict(A=90,B=180,C=270,D=360).items()},"difference of areas")
mc(8,{c:23==-(v+9) for c,v in dict(A=32,B=14,C=-14,D=-32).items()},"substitute")
grid(9,sp.solve(sp.pi*16*h-104*sp.pi,h),"V=pi r^2 h")
# LP: feasible y is unbounded below, sup over x>=-3 of 7-4x
def must(op,b):
    bad=[(X,Y) for X in [F(n,4) for n in range(-12,81)] for Y in [F(m) for m in range(-400,40)] if 4*X+Y<=7 and not (Y<=b if op=='<=' else Y>=b)]
    return not bad
mc(10,dict(A=must('<=',-5),B=must('<=',19) and 7-4*(-3)<=19,C=must('>=',-5),D=must('>=',19)),"y<=7-4x<=19 for x>=-3; grid counterexample search")
av=[v for v in sp.solve(3*a-(a+76),a) if 0<v and v+76<180 and 180-(180-v-76)==3*v]
mc(11,{c:any(3*v==d for v in av) for c,d in dict(A=38,B=78,C=114,D=142).items()},"exterior angle equals sum of remote interior angles")
grid(12,sp.solve(k-((7-3)**2+(7+2)**2),k),"substitute x=7")
roots=sorted(set(r for s in (1,-1) for r in sp.solve(s*(x-5)-(x/3+1),x) if s*(r-5)>=0))
assert len(roots)==2
grid(13,[roots[1]],"solve both branches, larger x")
T=lambda H:18-R(13,2)*H
mc(14,dict(A=T(0)==R(13,2),B=all(T(H)-T(H+1)==R(13,2) for H in range(5)),C=T(R(13,2))==0,D=all(T(H+1)-T(H)==R(13,2) for H in range(5))),"reasoned: slope magnitude is the temperature drop per km")
ch=dict(A=20+3*t/24,B=20*3**(24*t),C=20*24**(t/3),D=20*3**(t/24))
mc(15,{c:v.subs(t,0)==20 and all(sp.simplify(v.subs(t,s+24)-3*v.subs(t,s))==0 for s in (0,1,5,24)) for c,v in ch.items()},"V(0)=20 and V(t+24)=3V(t)")
# coordinates: A origin, AB along x-axis, AC arbitrary direction
db=sp.symbols('db',positive=True); s=sp.symbols('s',positive=True)
A=sp.Matrix([0,0]);Fp=sp.Matrix([8,0]);D=sp.Matrix([12,0]);B=sp.Matrix([12+db,0]);C=sp.Matrix([5,7]);E=s*C
cr=lambda u,v:u[0]*v[1]-u[1]*v[0]
sols=sp.solve([cr(E-D,C-B),cr(E-Fp,C-D)],[db,s],dict=True)
grid(16,sorted({so[db] for so in sols}),"coordinates with DE||BC and FE||DC")
so=sp.solve([3*w+2*g-R(158,10),6*w+5*g-32],[w,g],dict=True)
assert 10*so[0][w]+9*so[0][g]==R(536,10) and so[0][g]>0
grid(17,[so[0][w]],"n tiles and n-1 gaps; all three rows consistent")
ks=sp.solve(sp.rem(2*x**2+k*x+21,x+7,x),k)
# integer-valued linear quotient check
for K in ks: assert all((2*X*X+K*X+21)%(X+7)==0 for X in range(1,200))
grid(18,ks,"x+7 divides 2x^2+kx+21")
# lines read from figure
U=R(30,40)*t; Dv=30-R(20,40)*t
ts=sp.solve(U-Dv,t)
grid(19,[U.subs(t,v) for v in ts],"intersection of lines read from graph")
n=len([X for X in range(-1000,1001) if abs(2*X-7)<5])
mc(20,{c:v==n for c,v in dict(A=2,B=4,C=5,D=6).items()},"brute-force integer count")
ch=dict(A=6*x-1,B=3*x+8,C=3*x+5,D=3*x+2)
mc(21,{c:sp.expand(f+f.subs(x,x+2)-(6*x+10))==0 for c,f in ch.items()},"polynomial identity")
base=(24-3*(t/60))/2
ch=dict(A=sp.Eq(40*M+t,480),B=sp.Eq(2*M+180*t,24),C=sp.Eq(40*M+t,24),D=sp.Eq(2*M+t,480))
mc(22,{c:sp.simplify(sp.solve(q,M)[0]-base)==0 for c,q in ch.items()},"substitute h=t/60")
print(json.dumps(out,indent=1))
