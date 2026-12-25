import json
from fractions import Fraction as F
import sympy as sp
x,y,a,b,c,d,r,v,t=sp.symbols('x y a b c d r v t')
out=[]
def mc(n,res,method):
    ok=[k for k,val in res.items() if val]
    ans=ok[0] if len(ok)==1 else ("none" if not ok else "multiple")
    out.append(dict(qid=f"math-m1-{n:02d}",answer=ans,choice_results={k:bool(res[k]) for k in "ABCD"},method=method))
def gr(n,vals,method):
    s=[str(q) for q in vals]
    out.append(dict(qid=f"math-m1-{n:02d}",answer=s[0] if len(s)==1 else ("none" if not s else "multiple"),choice_results=None,all_answers=s,method=method))
def dec(q):
    q=F(str(q))
    return str(q.numerator) if q.denominator==1 else str(float(q))

# 01: linear iff first differences of simulated amounts are constant
steps={'A':lambda q:q/2,'B':lambda q:q-q/10,'C':lambda q:q-50,'D':lambda q:q/3}
res={}
for k,f in steps.items():
    s=[F(1000)]
    for i in range(6): s.append(f(s[-1]))
    res[k]=len({s[i+1]-s[i] for i in range(6)})==1
mc(1,res,"simulated each rule; linear iff constant first differences")
# 02
ineq={'A':3*x+1>-5,'B':4-5*x<=10,'C':-7*x-3>=9,'D':6*x-5>=-12}
mc(2,{k:bool(e.subs(x,-2)) for k,e in ineq.items()},"substituted x=-2")
# 03
mc(3,{k:(1-F(3,5))*n==90 for k,n in dict(A=225,B=150,C=135,D=54).items()},"(2/5)*total = 90")
# 04: figure: roots at -3 and 4, y-intercept 6
k_=sp.symbols('k')
k0=sp.solve(sp.Eq(k_*(0+3)*(0-4),6),k_)[0]
roots=sp.solve(k0*(x+3)*(x-4),x)
gr(4,[max(roots)-min(roots)],"figure: x-intercepts -3 and 4 (y-int 6); distance between them")
# 05
xs=sp.solve(sp.Eq(3*x+4,5*x-10),x); ab=3*xs[0]+4
mc(5,{k:ab==n for k,n in dict(A=7,B=13,C=25,D=50).items()},"AB=AC (angles B=C); solve for x")
# 06
h=210-6*30
mc(6,{k:h==n for k,n in dict(A=30,B=180,C=204,D=207).items()},"h at t=30")
# 07: figure points
nad=F(120,2); len_=F(80,2); assert nad*8==480 and len_*8==320
mc(7,{k:(nad-len_)*6==n for k,n in dict(A=80,B=120,C=240,D=360).items()},"figure rates 60 and 40 m/min; difference at t=6")
# 08
L,S=sp.symbols('L S')
gr(8,[s[L] for s in sp.solve([L-S-3,L+2*S-15],[L,S],dict=True)],"L=S+3, L+2S=15")
# 09
tot=r*v+(r+3)*v
mc(9,{k:sp.expand(e-tot)==0 for k,e in dict(A=v*(r+3),B=2*r*v+3,C=v**2*(2*r+3),D=v*(2*r+3)).items()},"symbolic equivalence")
# 10
p=F(12,100)/F(40,100)
mc(10,{k:p==F(n) for k,n in dict(A='0.30',B='0.25',C='0.192',D='0.12').items()},"P(A and B)/P(A)")
# 11
dv=lambda s:sp.solve(sp.Eq(sp.sqrt(sp.Rational(98,10)*d),s),d)[0]
diff=dv(14)-dv(7)
mc(11,{k:diff==n for k,n in dict(A=5,B=7,C=10,D=15).items()},"solve depth for each speed, subtract")
# 12
mc(12,{k:16*n-4==156 for k,n in dict(A=160,B=13,C=10,D=9).items()},"16s - 4 = 156")
# 13: compare each system's equations to the modeled volume equations
model=[F(1,5)*x+F(3,5)*y-12, F(4,5)*x+F(2,5)*y-28]
R=sp.Rational
model=[R(1,5)*x+R(3,5)*y-12, R(4,5)*x+R(2,5)*y-28]
true=sp.solve(model,[x,y])
sys_={'A':[x+3*y-12,4*x+2*y-28],'B':[R(1,5)*x+R(3,5)*y-12,R(4,5)*x+R(2,5)*y-28],
 'C':[R(1,5)*x+R(3,5)*y-28,R(4,5)*x+R(2,5)*y-12],'D':[R(1,5)*x+R(4,5)*y-12,R(3,5)*x+R(2,5)*y-28]}
def same(eqs):
    return all(any(sp.simplify(e/m).is_number for m in model) for e in eqs) and sp.solve(eqs,[x,y])==true
mc(13,{k:same(e) for k,e in sys_.items()},"blue: x/5+3y/5=12; yellow: 4x/5+2y/5=28; matched equations")
# 14: figure: vertex (3,2), roots 1 and 5
f=lambda s:-R(1,2)*(s-3)**2+2
assert f(1)==0 and f(5)==0
g=sp.expand(f(-x)+4); vx=sp.solve(sp.diff(g,x),x)[0]; V=(vx,g.subs(x,vx))
mc(14,{k:V==n for k,n in dict(A=(-3,6),B=(-3,-2),C=(3,2),D=(3,6)).items()},"figure vertex (3,2); vertex of f(-x)+4")
# 15
eq={'A':120+4*x,'B':120-4*x,'C':4+120*x,'D':4-120*x}
mc(15,{k:all(e.subs(x,n)==120-4*n for n in range(20)) for k,e in eq.items()},"tested x=0..19")
# 16
e_,f4=sp.symbols('e f4')
gr(16,[dec(s[f4]) for s in sp.solve([3*e_+f4-R(27,2),f4-e_-R(3,2)],[e_,f4],dict=True)],"3e+f=13.5, f=e+1.5")
# 17
rad=sp.solve(sp.Eq(2*sp.pi*r,14*sp.pi),r)[0]
gr(17,[sp.sqrt(rad**2+24**2)],"r=7; slant = sqrt(r^2+24^2)")
# 18
area=(2*x+6)*(x+4)-R(1,2)*x*4
mc(18,{k:sp.expand(e-area)==0 for k,e in dict(A=2*x**2+6*x+24,B=2*x**2+10*x+24,C=2*x**2+12*x+10,D=2*x**2+12*x+24).items()},"rectangle minus triangle")
# 19
gr(19,[500-500*(1-F(2,5))**3],"water depth 3/5 H; volume scales as cube")
# 20
def other(P):
    on=(P[0]+1)**2+(P[1]-5)**2==25
    return on and (P[0]+3)/2==-1 and (P[1]+8)/2==5
mc(20,{k:other(P) for k,P in dict(A=(-5,8),B=(-5,2),C=(F(1),F(13,2)),D=(7,11)).items()},"on circle and midpoint with (3,8) is center (-1,5)")
# 21
def okA(av):
    bb=-8*av; cc=16*av-18
    return av!=0 and av*16+bb*4+cc==-18 and cc>0
mc(21,{k:okA(n) for k,n in dict(A=F(-5,4),B=F(3,4),C=F(9,8),D=F(5,4)).items()},"c=16a-18>0")
# 22
sols=sp.solve(sp.Eq(5/(x-1),(x-1)/20),x)
gr(22,[max(sols)],f"solutions {sols}; greater")
print(json.dumps(out,indent=1))
