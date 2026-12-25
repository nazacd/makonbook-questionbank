import json, math, itertools
from fractions import Fraction as F
import sympy as sp
x,y,k,L,t,s,n,a,d = sp.symbols('x y k L t s n a d')
out=[]
def mc(q,res,method):
    true=[c for c,v in res.items() if v]
    ans=true[0] if len(true)==1 else ('none' if not true else 'multiple')
    out.append({"qid":f"math-m2-{q:02d}","answer":ans,"choice_results":{c:bool(v) for c,v in res.items()},"method":method})
def grid(q,sols,method):
    sols=[str(v) for v in sols]
    out.append({"qid":f"math-m2-{q:02d}","answer":sols[0] if len(sols)==1 else ('none' if not sols else 'multiple'),"choice_results":None,"all_answers":sols,"method":method})
def same(e1,e2): return sp.simplify(e1-e2)==0
def sset(eq,v=x): return set(sp.solve(eq,v))

# 1
lhs=12*(x/3+sp.Rational(5,4)); rhs=12*(x/6)
ch={'A':(4*x+sp.Rational(5,4),2*x),'B':(4*x+15,x/6),'C':(4*x+15,2*x),'D':(36*x+15,72*x)}
mc(1,{c:same(l,lhs) and same(r,rhs) for c,(l,r) in ch.items()},"both sides equal 12 times the original sides")
# 2
m,b=sp.symbols('m b'); sol=sp.solve([b,m*20+b-9],[m,b]); grid(2,[sol[m]*8+sol[b]],"linear h through (0,0),(20,9), evaluate at 8")
# 3
d0=sp.symbols('d0'); grid(3,sp.solve(sp.Rational(3,4)*d0+2-14,d0),"solve 0.75d+2=14")
# 4
pts=[(5,21),(8,44),(11,64),(14,77),(17,87),(20,89),(23,86),(26,78),(29,63),(32,45),(35,20)]
def fit(basis,ys):
    M=sp.Matrix([[sp.Rational(f(px)) for f in basis] for px,_ in pts]); v=sp.Matrix(ys)
    c=(M.T*M).LUsolve(M.T*v); r=M*c-v; return c, float(sum(e**2 for e in r))
ys=[p[1] for p in pts]
lc,lsse=fit([lambda p:1,lambda p:p],ys)
qc,qsse=fit([lambda p:1,lambda p:p,lambda p:p*p],ys)
import numpy as np
X=np.array([p[0] for p in pts]); Y=np.array(ys,float)
sl,ic=np.polyfit(X,np.log(Y),1); esse=float(((np.exp(ic+sl*X)-Y)**2).sum())
best=qsse<min(lsse,esse)/10
mc(4,{'A':not best and lc[1]>0 and lsse<=esse,'B':not best and sl<0 and esse<lsse,'C':best and qc[2]>0,'D':best and qc[2]<0},"least-squares linear/exponential/quadratic fits to plotted points")
# 5
grid(5,[30*2*15],"volume of sand 30 x 2 x 15 from figure")
# 6
S=sset(7*x**2-175); r7=sp.sqrt(7)
mc(6,{'A':S=={-5,5},'B':S=={5},'C':S=={-5*r7,5*r7},'D':S=={-25,25}},"solve set compare")
# 7
bv=((x+2)*(x-3)*(x-5)-4).subs(x,0)
mc(7,{c:bv==v for c,v in zip('ABCD',[-34,-10,26,30])},"evaluate at x=0")
# 8
diff=sp.Rational(90+120,5)-sp.sqrt(90**2+120**2)/5
mc(8,{c:diff==v for c,v in zip('ABCD',[12,30,42,60])},"path times difference")
# 9
f=lambda u:2**u; g=f(x-3)
mc(9,{c:all(sp.simplify(g.subs(x,v)-e.subs(x,v))==0 for v in range(-5,6)) for c,e in {'A':f(x)-8,'B':f(x)-3,'C':f(x)/8,'D':8*f(x)}.items()},"compare at many x")
# 10
sp_=x*12/60
mc(10,{c:same(e,sp_) for c,e in {'A':x/720,'B':x/5,'C':12*x,'D':720*x}.items()},"unit conversion x*12/60")
# 11
def area(kv):
    P=sp.solve([y-2*x,x+3*y-kv],[x,y]); V=[(0,0),(kv,0),(P[x],P[y])]
    return sp.Abs(sp.Matrix([[V[1][0],V[1][1]],[V[2][0],V[2][1]]]).det())/2
mc(11,{c:all(area(v)==e.subs(k,v) for v in [1,2,7,13]) for c,e in {'A':k**2/7,'B':k**2/6,'C':2*k**2/7,'D':k**2/3}.items()},"shoelace area of vertices")
# 12
dep=L-(2*x+3)+(5*x-1)
mc(12,{c:same(e,dep) for c,e in {'A':L-3*x+4,'B':L+3*x+2,'C':L+7*x+2,'D':L+3*x-4}.items()},"expression equivalence")
# 13
grid(13,sp.solve(sp.Rational(9,4)*n-36,n),"solve 2.25n=36")
# 14
fx=x**3-8*x**2+16*x; rm=sp.roots(sp.Poly(fx,x))
def kind(r): 
    e=sp.Rational(1,1000); return 'cross' if fx.subs(x,r-e)*fx.subs(x,r+e)<0 else 'touch'
actual={int(r):kind(r) for r in rm}
mc(14,{'A':actual=={0:'cross',4:'touch'},'B':actual=={0:'touch',4:'cross'},'C':actual=={0:'cross',-4:'touch'},'D':actual=={-4:'cross',0:'cross',4:'cross'}},"roots and sign change")
# 15
def chk(A,B,C):
    slope=sp.Rational(-A,B); xi=sp.sympify(C)/A; yi=sp.sympify(C)/B
    return slope==sp.Rational(-3,2) and xi>0 and yi>0 and sp.simplify(xi*yi/2-27)==0
mc(15,{'A':chk(3,2,9*sp.sqrt(2)),'B':chk(3,2,18),'C':chk(3,2,27),'D':chk(2,3,18)},"slope and intercept-triangle area")
# 16
solid=sp.expand((2*x+10)*(x+6)-2*x*x)
grid(16,sp.solve(sp.Poly(solid-(a*x+60),x).coeffs(),a) and [sp.solve(sp.Poly(solid-(a*x+60),x).coeffs(),a)[a]],"banner area minus panel")
# 17
mc(17,{c:(v-2>0 and 144*v*v==256*(v-2)**2) for c,v in zip('ABCD',[6,8,10,12])},"equal floor areas")
# 18
def tri(A,c,b_): # angle A, AB=c, AC=b
    B=(c,0); C=(b_*math.cos(A),b_*math.sin(A)); return (c,b_,math.dist(B,C))  # AB,AC,BC
grid_=[(c,b_) for c in [1,1.5,2,3,4] for b_ in [1,1.5,2,3,4]]
A0=math.radians(30); Ts=[tri(A0,c,b_) for c,b_ in grid_]
# add second SSA solutions (same angle A, given side adjacent and BC)
for AB,AC,BC in list(Ts):
    other=2*AB*math.cos(A0)-AC
    if other>1e-9: Ts.append(tri(A0,AB,other))
    other=2*AC*math.cos(A0)-AB
    if other>1e-9: Ts.append(tri(A0,other,AC))
def similar(p,q):
    r=[p[i]/q[i] for i in range(3)]; return max(r)-min(r)<1e-7
eq=lambda u,v:abs(u-v)<1e-9
conds={'A':lambda p,q:eq(p[0]/q[0],p[2]/q[2]),'B':lambda p,q:eq(p[1]/q[1],p[2]/q[2]),'C':lambda p,q:eq(p[2],q[2]),'D':lambda p,q:eq(p[0]/q[0],p[1]/q[1])}
# scaled copies so that ratio conditions also see non-unit scale
Q=Ts+[tuple(2*v for v in t_) for t_ in Ts]
mc(18,{c:all(similar(p,q) for p in Ts for q in Q if f_(p,q)) for c,f_ in conds.items()},"counterexample search over triangles with equal angle A (including SSA pairs)")
# 19
pr=F(9+27,9+31+27+13)
mc(19,{c:pr==v for c,v in zip('ABCD',[F(27,80),F(9,20),F(27,40),F(3,4)])},"table count")
# 20
P=x**2+y**2-6*x+4*y-3; Qe=sp.expand(P.subs(x,-x))
mc(20,{c:sp.expand(e)==Qe for c,e in {'A':(x-3)**2+(y-2)**2-16,'B':(x+3)**2+(y-2)**2-16,'C':(x+3)**2+(y+2)**2-16,'D':(x+3)**2+(y+2)**2-3}.items()},"substitute x->-x and compare")
# 21
mc(21,{c:any(18*r+12==v and 20*r-6==v for r in range(1,1000)) for c,v in zip('ABCD',[9,66,162,174])},"search integer rows")
# 22
Lp=sp.symbols('Lp',positive=True)
sols=[v**2 for v in sp.solve(sp.Eq(20/(Lp/3),Lp/20),Lp) if v>20 and v/3<20]
grid(22,sols,"similar ratio 20/(L/3)=L/20")
print(json.dumps(out,indent=1))
