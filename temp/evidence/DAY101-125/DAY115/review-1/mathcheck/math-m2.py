import json
from fractions import Fraction as F
import sympy as sp
x,y,t,b,r,h,c,n,d,m,k=sp.symbols('x y t b r h c n d m k')
R=sp.Rational
out=[]
def grid(i,vals,method):
    vals=[str(v) for v in vals]
    out.append({"qid":f"math-m2-{i:02d}","answer":vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":vals,"method":method})
def mcq(i,res,method):
    ok=[a for a in res if res[a]]
    out.append({"qid":f"math-m2-{i:02d}","answer":ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),"choice_results":{a:bool(v) for a,v in res.items()},"method":method})

grid(1,[sp.Poly(sp.expand((x-13)*(x+4)+71),x).coeff_monomial(1)],"expand product plus 71, read constant")
s=sp.solve([y-x-23,3*x+y-79],[x,y],dict=True); grid(2,[abs(q[y]) for q in s if q[y]>0],"solve system; height is y>0")
grid(3,sp.real_roots(7*x**3-1512),"real roots of cubic")
M=lambda u:136*R(1,2)**(u+1)
ch={'A':lambda u:136*R(1,4)**u,'B':lambda u:137*R(1,2)**u,'C':lambda u:68*R(1,2)**u,'D':lambda u:272*R(1,2)**u}
mcq(4,{a:all(f(R(u,2))-M(R(u,2))==0 for u in range(0,13)) for a,f in ch.items()},"exact comparison at many t")
def q5(f):
    sols=sp.solve(f(c)-9,c)
    return any(sp.simplify(f(v+4)-21)==0 and sp.simplify(f(0)-2*v)==0 for v in sols)
mcq(5,{'A':q5(lambda u:3*u+R(9,5)),'B':q5(lambda u:3*u+R(18,5)),'C':q5(lambda u:3*u+9),'D':q5(lambda u:12*u+R(9,7))},"each f must pass through all three points for some c")
# figure: line of best fit through (0,20) and (5,50); t = x + 2
line=lambda X:20+R(50-20,5)*X
mcq(6,{a:sp.expand(e-line(t-2))==0 for a,e in zip("ABCD",[6*t+32,6*t+20,6*t+18,6*t+8])},"line read from figure, substitute x=t-2")
W,L=26,38
true_dom=sp.Interval.open(0,sp.oo).intersect(sp.solveset(L-2*x>0,x,sp.S.Reals)).intersect(sp.solveset(W-2*x>0,x,sp.S.Reals))
V=x*(L-2*x)*(W-2*x)
mcq(7,{a:sp.expand(v-V)==0 and sp.Interval.open(0,u)==true_dom for a,v,u in [('A',x*(38-2*x)*(26-2*x),13),('B',x*(38-2*x)*(26-2*x),19),('C',x*(38-x)*(26-x),13),('D',x*(38-x)*(26-x),26)]},"volume and feasible domain")
sol=sp.solve(468-32*d-180,d)[0]; S=lambda u:468-32*u
mcq(8,{'A':False,'B':False,'C':S(0)-S(sol)==180,'D':S(sol)==180},f"reasoned: solution d={sol} is a day count at which S(d), the unsold seats, equals 180")
grid(9,sp.solve(11*x-(4*x-9)-72,x),"solve linear equation")
mcq(10,{a:3*v+18==66 for a,v in zip("ABCD",[48,22,16,15])},"substitute row")
# same-side interior angles are supplementary
X=sp.solve((5*x-8)+(3*x+20)-180,x)[0]; big=max(5*X-8,3*X+20)
mcq(11,{a:v==big for a,v in zip("ABCD",[21,62,83,97])},"same-side interior angles supplementary; larger angle")
lists={'A':[54,30,42,30,54],'B':[43,39,42,45,41],'C':[42,22,42,62,42],'D':[12,27,42,57,72]}
assert all(sum(v)==210 for v in lists.values())
var={a:sum((i-42)**2 for i in v) for a,v in lists.items()}
mcq(12,{a:all(var[a]<var[o] for o in var if o!=a) for a in var},"compare sums of squared deviations")
grid(13,[s for s in sp.solve(x-84/x-5,x) if s>0],"positive root")
data={1:53,2:98,3:143,4:188}
mcq(14,{a:all(f(i)==v for i,v in data.items()) for a,f in zip("ABCD",[lambda i:45*i,lambda i:45*i+8,lambda i:45*i+53,lambda i:53*i])},"test table rows")
u=sp.Symbol('u',real=True); z=list(sp.solveset(3*sp.Abs(u+5)-24,u,sp.S.Reals)); assert len(z)==2
grid(15,[abs(z[0]-z[1])],"distance between zeros")
ratio=sp.simplify(sp.pi*(R(2,3)*r)**2*3*h/(sp.pi*r**2*h))
mcq(16,{a:ratio==v for a,v in zip("ABCD",[R(4,3),2,4,6])},"volume ratio")
a_,b_,c_=sp.symbols('a_ b_ c_')
P=a_*x**2+b_*x+c_
P=P.subs(sp.solve([P.subs(x,6),P.subs(x,12)-9,P.subs(x,18)],[a_,b_,c_]))
fr=P.subs(x,9)/9
mcq(17,{a:fr==v for a,v in zip("ABCD",[R(1,4),R(1,2),R(2,3),R(3,4)])},"parabola from figure points (6,0),(12,9),(18,0)")
# coordinates: Q=(0,0), R on positive x-axis, P above
import math
def ang(A,B,C):
    v=(A[0]-B[0],A[1]-B[1]); w=(C[0]-B[0],C[1]-B[1])
    return math.degrees(math.acos((v[0]*w[0]+v[1]*w[1])/math.hypot(*v)/math.hypot(*w)))
cot=lambda g:1/math.tan(math.radians(g))
Q=(0,0);P0=(cot(52),1);Rr=(P0[0]+cot(180-121),1*0)
S0=(P0[0]-1,1);U=(Rr[0]+1,0)
side=lambda Z:(P0[0]-Q[0])*(Z[1]-Q[1])-(P0[1]-Q[1])*(Z[0]-Q[0])
assert Rr[0]>0 and side(S0)*side(Rr)<0 and abs(ang(S0,P0,Q)-52)<1e-9 and abs(ang(P0,Rr,U)-121)<1e-9
qpr=ang(Q,P0,Rr)
mcq(18,{a:abs(qpr-v)<1e-6 for a,v in zip("ABCD",[52,59,69,111])},"coordinate construction of the triangle")
bv=sp.solve(2*25+b*5-45,b)[0]; other=[s for s in sp.solve(2*x**2+bv*x-45,x) if s!=5]
mcq(19,{a:other==[v] for a,v in zip("ABCD",[-9,R(-9,2),-1,R(9,2)])},"solve b then other root")
circ=x**2+y**2+6*x-2*y-24
assert circ.subs({x:2,y:-2})==0
def tang(e):
    if e.subs({x:2,y:-2})!=0: return False
    ys=sp.solve(e,y)[0]
    rts=sp.roots(sp.Poly(sp.expand(circ.subs(y,ys)),x))
    return rts=={sp.Integer(2):2}
mcq(20,{a:tang(e) for a,e in zip("ABCD",[5*x-3*y-16,5*x+3*y-4,3*x+5*y+4,3*x-5*y-16])},"line through point with double intersection")
f=-3*(x-7)**2+27; zs=set(sp.solve(f,x))
def has(expr,consts): return sp.expand(expr-f)==0 and zs<=consts
mcq(21,{'A':has(-3*(x-4)*(x-10),{-3,4,10}),'B':has(-3*(x+4)*(x+10),{-3,4,10}),'C':has(3*(x-4)*(x-10),{3,4,10}),'D':has(-3*x**2+42*x-120,{-3,42,-120})},"equivalence and intercepts shown")
A=lambda q:126+15*max(0,q-4); B=lambda q:12+24*q
least=next(q for q in range(1,1000) if A(q)<B(q))
mcq(22,{a:v==least for a,v in zip("ABCD",[3,6,7,13])},"exhaustive search over whole hours")
print(json.dumps(out,indent=1))
