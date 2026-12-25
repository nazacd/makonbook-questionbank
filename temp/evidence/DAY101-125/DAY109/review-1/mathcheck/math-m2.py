import json, itertools, random, statistics
from fractions import Fraction as F
from sympy import symbols, Rational as R, sqrt, solve, simplify, expand, Eq, pi, lambdify

x,y,s,b,a,k,n=symbols('x y s b a k n')
out=[]
def mcq(i,res,method):
    t=[c for c,v in res.items() if v]
    out.append({"qid":"math-m2-%02d"%i,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),
                "choice_results":{c:bool(v) for c,v in res.items()},"method":method})
def grid(i,vals,method):
    vals=[str(v) for v in vals]
    out.append({"qid":"math-m2-%02d"%i,"answer":vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),
                "choice_results":None,"all_answers":vals,"method":method})

# 1: compare each system with the situation on a grid of integer sales
truth=lambda s,b: s+b<=420-24 and 34*s+21*b>=9600
sys1={"A":lambda s,b:34*s+21*b<=396 and s+b>=9600,
      "B":lambda s,b:s+b>=396 and 34*s+21*b<=9600,
      "C":lambda s,b:s+b<=396 and 34*s+21*b>=9600,
      "D":lambda s,b:s+b<=420 and 34*s+21*b>=9600}
pts=[(i,j) for i in range(0,471) for j in range(0,471)]
mcq(1,{c:all(f(*p)==truth(*p) for p in pts) for c,f in sys1.items()},"exhaustive feasible-set comparison over integer sales")

# 2
incs={(340+18*(m+5))-(340+18*m) for m in range(200)}
mcq(2,{c:incs=={v} for c,v in {"A":18,"B":23,"C":90,"D":430}.items()},"M(n+5)-M(n)")

# 3: random lists; a measure 'must be the same' only if never changed
random.seed(1)
meas={"A":lambda L:F(sum(L),len(L)),"B":statistics.median,"C":lambda L:max(L)-min(L),"D":lambda L:statistics.pvariance([F(v) for v in L])}
same={c:True for c in meas}
for _ in range(3000):
    L=sorted(random.sample(range(-500,500),9)); M=L[:-1]+[L[-1]+200]
    for c,f in meas.items():
        if f(L)!=f(M): same[c]=False
mcq(3,same,"randomized search of 9 distinct integers, max+200")

# 4: skeins at price p = 90-5(p-12); revenue 1120; fewer skeins
p=symbols('p')
roots=solve(Eq(p*(90-5*(p-12)),1120),p)
valid=[r for r in roots if 90-5*(r-12)>=0]
best=min(valid,key=lambda r:90-5*(r-12))
mcq(4,{c:best==v for c,v in {"A":4,"B":14,"C":16,"D":70}.items()},"solve revenue quadratic, pick root with fewer skeins")

# 5
kv=x*(1+R(38,1000))
mcq(5,{c:simplify(e-kv)==0 for c,e in {"A":R(38,1000)*x,"B":x+R(38,1000),"C":R(138,100)*x,"D":R(1038,1000)*x}.items()},"x*(1+0.038)")

# 6: points read from the figure
P=[(1,46),(3,44),(4,39),(6,38),(7,33),(9,31),(11,25),(12,25),(14,19),(15,18),(17,12),(19,9)]
import numpy as np
X=np.array([q[0] for q in P],float); Y=np.array([q[1] for q in P],float)
l=np.polyfit(X,Y,1); qd=np.polyfit(X,Y,2)
r2=lambda c:1-((Y-np.polyval(c,X))**2).sum()/((Y-Y.mean())**2).sum()
neg=l[0]<0; lin=r2(l)>0.95 and r2(qd)-r2(l)<0.01
mcq(6,{"A":(not neg) and lin,"B":(not neg) and not lin,"C":neg and lin,"D":neg and not lin},"reasoned: figure points, slope sign and linear vs quadratic R^2")

# 7
cost=lambda h:14+R(275,100)*max(0,h-3)+4
mcq(7,{c:cost(v)==R(3450,100) for c,v in {"A":3,"B":6,"C":7,"D":9}.items()},"substitute hours into charge")

# 8
V=lambda d:R(4,3)*pi*(R(d,2))**3
grid(8,solve(Eq(V(18)-V(12),k*V(12)),k),"(V18-V12)/V12")
# 9
grid(9,[54*R(80,360)],"arc = 54*80/360")

# 10
f10=6*(x-4)+9
mcq(10,{c:f10.subs(x,0)==v for c,v in {"A":-24,"B":-15,"C":5,"D":9}.items()},"f(0)")

# 11: platform at distance 24, ramp height proportional to distance from start
t,sh=symbols('t sh')  # t = taller post position from start
sol=solve(Eq(t,R(5,2)*(t-6)),t)
d=[24-v for v in sol if 6<=v<=24]
mcq(11,{c:d==[v] for c,v in {"A":14,"B":10,"C":9,"D":4}.items()},"similar triangles: heights proportional to distance from ramp start")

# 12: points read from the figure
gp=[(1,0),(7,0),(4,18),(2,10),(6,10)]
ch={"A":-(x-1)*(x-7),"B":-2*(x-1)*(x-7),"C":-2*(x+1)*(x+7),"D":-18*(x-1)*(x-7)}
mcq(12,{c:all(e.subs(x,u)==v for u,v in gp) for c,e in ch.items()},"test figure points (roots, vertex, grid points)")

# 13
mcq(13,{c:3*v+11==8*v-4 for c,v in {"A":R(3),"B":R(7,5),"C":R(15,11),"D":R(-3)}.items()},"substitute")

# 14
so=solve([Eq(a*3+2*(-1),13),Eq(4*3+b*(-1),5)],[a,b],dict=True)
grid(14,[q[a]+q[b] for q in so],"substitute (3,-1) into both lines")
# 15
grid(15,solve(Eq(9+3*b+20,81+9*b+20),b),"equal y at x=3 and x=9")

# 16
diff=1/(x-2)-3/(x+4)
mcq(16,{c:simplify(diff-e/((x-2)*(x+4)))==0 for c,e in {"A":-2*x+10,"B":-2*x+2,"C":-2*x-2,"D":R(-2)+0*x}.items()},"symbolic identity")

# 17
fs={"A":-3*x+2,"B":-x/3+6,"C":3*x+6,"D":-3*x+6}
mcq(17,{c:e.subs(x,0)==6 and e.subs(x,2)==0 for c,e in fs.items()},"f(0)=6, f(2)=0")

# 18
grid(18,[v for v in solve(Eq(expand((x+k)*(x-k)),x**2-64),k) if v>0],"match (x+k)(x-k) to x^2-64, k>0")

# 19: equilateral side from altitude
side=[v for v in solve(Eq(s**2-(s/2)**2,144),s) if v>0][0]
mcq(19,{c:simplify(3*side-v)==0 for c,v in {"A":12*sqrt(3),"B":36,"C":24*sqrt(3),"D":36*sqrt(3)}.items()},"Pythagorean theorem")

# 20
c=symbols('c'); fx=x**2+b*x+c
q=solve([Eq(fx.subs(x,2)/(2-4),0),Eq(fx.subs(x,6)/(6-4),10)],[b,c],dict=True)
f0=q[0][c]
mcq(20,{ch_:len(q)==1 and f0==v for ch_,v in {"A":22,"B":R(19,2),"C":7,"D":2}.items()},"solve b,c from table")

# 21
need=2*s/350
mcq(21,{c:simplify(e-need)==0 for c,e in {"A":s/350,"B":s/175,"C":s/700,"D":700*s}.items()},"2s/350")

# 22
def real_pts(kv): return len({(u,v) for u,v in solve([x+y-kv,x**2+y**2-50],[x,y]) if u.is_real and v.is_real})
mcq(22,{c:real_pts(v)==1 for c,v in {"A":R(10),"B":5*sqrt(2),"C":R(5),"D":sqrt(10)}.items()},"count real intersections for each k")

print(json.dumps(out,indent=1))
