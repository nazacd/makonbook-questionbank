import json
from fractions import Fraction as F
import sympy as sp
x,k,p,q,t,c,b=sp.symbols('x k p q t c b')
out=[]
def mcq(n,res,m):
    tr=[a for a,v in res.items() if v]
    out.append({"qid":f"math-m2-{n:02d}","answer":tr[0] if len(tr)==1 else ("none" if not tr else "multiple"),"choice_results":{a:bool(v) for a,v in res.items()},"method":m})
def grid(n,vals,m):
    s=[str(v) for v in vals]
    out.append({"qid":f"math-m2-{n:02d}","answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":m})
def ch(n,vals,pred,m): mcq(n,{a:pred(v) for a,v in zip("ABCD",vals)},m)
eq=lambda a,b_: sp.simplify(a-b_)==0

ch(1,[F('12.8'),20,36,41],lambda v: v==F(125,100)*16,"125% of 16")
area=2*x**2+(k-6)*x-3*k
other=sp.cancel(area/(x-3))
assert sp.denom(sp.together(other))==1
s1,s2=x-3,other
# longer side: other - (x-3) = x+3+k > 0 for x>3, k>0
assert sp.expand(s2-s1-(x+k+3))==0
ch(2,[4*x+k-6,5*x-2*k-3,6*x+2*k-6,5*x+2*k-3],lambda v: eq(v,2*s2+s1),"factor area; 2*longer+shorter")
f=-(x-7)**2+30
crit=sp.solve(sp.diff(f,x),x); assert sp.diff(f,x,2)<0
grid(3,crit,"critical point of concave quadratic")
pts=[(a,a*a) for a in sp.solve(x**2-5*x,x) if a!=0]
ch(4,[5,10,25,125],lambda v: all(v==pt[1] for pt in pts),"solve intersection")
# f arbitrary with f(3)=8: point guaranteed on y=f(x)+2 for every such f
fs=[lambda u,m=m,n=n: 8+m*(u-3)+n*(u-3)**2 for m in range(-4,5) for n in range(-4,5)]
ch(5,[(3,6),(5,8),(5,10),(3,10)],lambda P: all(g(P[0])+2==P[1] for g in fs),"test over family of f with f(3)=8")
grid(6,sp.solve(8*3-b-10,b),"substitute x=3")
# figure: line through (-4,1),(0,3),(4,5)
L=sp.interpolate([(-4,1),(0,3)],x); assert L.subs(x,4)==5
ch(7,[-1,1,3,7],lambda v: v==L.subs(x,0)-4,"figure line y=x/2+3, g(0)=f(0)-4")
ch(8,[F('2.5'),F('4.375'),5,F('17.5')],lambda h: 80*h+60*h==350,"separation rate sum")
ch(9,[F('3.75'),F('7.5'),10,F('11.25')],lambda d: 60*40*d==40*30*15 and d<=25,"volume conservation")
ch(10,[24,26,33,39],lambda m: 4*36+6*m==10*30,"sum of values")
ch(11,[90,60,45,F('22.5')],lambda a: 8*a==360,"8 equal angles sum 360")
g=lambda u:31-4*u
mx=max(g(F(i,100)) for i in range(200,701))
ch(12,[2,3,23,31],lambda v: v==mx,"linear max on [2,7] by grid incl endpoints")
r={'A':F(7200,9),'B':F(11700,18),'C':F(17500,25),'D':F(9900,11)}
mcq(13,{a:all(r[a]<r[o] for o in r if o!=a) for a in r},"unit rates")
ff=sp.interpolate([(-4,1),(2,4)],x); m=ff.coeff(x)
gg=-1/m*(x-10)+ff.subs(x,10)
root=sp.solve(gg,x)
ch(14,[-6,6,14,28],lambda v: gg.subs(x,v)==0,"figure f through (-4,1),(2,4); perpendicular g through (10,f(10))")
poly=sp.Poly(2*(x-4)**2+11*(x-4)+15-(2*x-p)*(x-q),x)
sols=sp.solve(poly.coeffs(),[p,q],dict=True)
ints=[s for s in sols if s[p].is_integer and s[q].is_integer]
ch(15,[-8,-4,0,4],lambda v: bool(ints) and all(s[p]+s[q]==v for s in ints),f"coefficient match, integer solutions {ints}")
roots=sp.solve((x**2+3)-3*(3*x-5),x)
assert all(sp.simplify(2**(rt**2+3)-8**(3*rt-5))==0 for rt in roots) and len(roots)==2
pr=sp.prod(roots)
ch(16,[6,8,9,18],lambda v: v==pr,f"equate exponents, roots {roots}")
grid(17,[sp.sqrt(72**2+(6*5)**2)],"Pythagorean theorem")
P,Q=sp.symbols('P Q')
# exterior angle of triangle PQS at Q: Q = P + angle PSQ
s=sp.solve([Q-(2*P-8),Q-P-19],[P,Q])
assert 0<s[P]<s[Q]<180
grid(18,[s[Q]],"exterior angle theorem with Q=2P-8")
# fold: reflection of P=(R,0) across x=d gives O => d=R/2; arc APB central angle 2*acos(d/R)
R=sp.Rational(57)/(2*sp.pi); d=sp.solve(2*x-R,x)[0]
grid(19,[sp.nsimplify(sp.simplify(2*sp.acos(d/R)/(2*sp.pi)*57))],"fold line is perpendicular bisector of OP; arc 120 deg")
grid(20,sp.solve(sp.Rational(5,2)*(t+sp.Rational(1,2))+3*t-sp.Rational(19,2),t),"distances sum to 9.5")
tab=[(2,F('0.4')),(4,F('3.2')),(6,F('10.8'))]
fn=[lambda L:F(1,20)*L**3,lambda L:F(1,10)*L**2,lambda L:F(1,5)*L,lambda L:F(1,20)*8**(L//2)]
ch(21,fn,lambda h: all(h(l)==w for l,w in tab),"substitute all table pairs")
h=sp.expand((x**2-25)*(2*x+7))
rs=sp.roots(h,x); assert len(rs)==3
tot=sum(rs.keys())
ch(22,[-sp.Rational(7,2),0,sp.Rational(7,2),5],lambda v: v==tot,f"roots {list(rs)}")
print(json.dumps(out,indent=1))
