import json, math
from fractions import Fraction as F
from sympy import symbols, solve, Rational as R, sqrt, sin, pi, nsimplify, S, simplify, solveset, reduce_inequalities
x,y,t,h,n,k,L,a,b=symbols('x y t h n k L a b', real=True)
out=[]
def mc(q, ch, pred, method):
    res={c:bool(pred(v)) for c,v in ch.items()}
    ok=[c for c in res if res[c]]
    out.append({"qid":"math-m2-%02d"%q,"answer":ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),"choice_results":res,"method":method})
def grid(q, vals, method):
    vals=sorted(set(vals))
    out.append({"qid":"math-m2-%02d"%q,"answer":str(vals[0]) if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":[str(v) for v in vals],"method":method})
abcd=lambda *v: dict(zip("ABCD",v))

mc(1,abcd(F(7,2),F(21,2),F(33),F(168)),lambda v: v/42==F(3,12),"map scale proportion")
x0=solve(-x/7-13,x); assert len(x0)==1
mc(2,abcd(111,26,14,-71),lambda v: v==x0[0]+20,"solve -x/7=13")
sols=set(solve([y-x**2,y-196],[x,y],dict=False))
assert len(sols)==2 and (14,196) in sols
mc(3,abcd((-196,14),(-14,-196),(-14,196),(14,-196)),lambda v: v in sols and v!=(14,196),"solve system")
J=complex(0,0);K=complex(1,0);Lp=complex(.5,math.sqrt(3)/2);M=K+(K-J)
u=Lp-K;w=M-K
ang=math.degrees(math.acos((u*w.conjugate()).real/abs(u)/abs(w)))
mc(4,abcd(60,120,150,180),lambda v: abs(v-ang)<1e-9,"equilateral triangle coordinates, exterior angle")
grid(5,[one for one in range(24) if one+2*(23-one)==31],"exhaustive search over one-stamp count")
S_=lambda m:m*m+9*m
m=next(m for m in range(1,1000) if S_(m)>=104)
mc(6,abcd(8,14,22,32),lambda v: v==S_(m)-104,"smallest n with S(n)>=104")
ks=[s for s in solve([c for c in __import__('sympy').Poly(-16*t**2+88*t-(-16*t*(t-k)),t).coeffs()],[k],dict=True)]
grid(7,[s[k] for s in ks],"match coefficients identically in t")
v=lambda p:F(60,p)
march=v(5)-v(6); april=v(4)-v(5)
mc(8,abcd(march==april, march>0 and april>0 and march-april==1, march>0 and april>0 and april-march==1, march<0 and april<0 and (-april)-(-march)==1),lambda z:z,"compute speed changes")
grid(9,[nsimplify(simplify(23*sin(pi/6)))],"figure: hypotenuse 23, side opposite 30 degrees = 23 sin30")
pts=[(2,1),(-3,5),(4,0)]
mc(10,abcd(lambda p,q:2*p+3*q>7, lambda p,q:2*p+3*q>=7, lambda p,q:p+2*q<=6, lambda p,q:p-2*q<4),lambda f: all(f(*p) for p in pts),"test all three points in each inequality")
P=[F(35)]*19+[F(35)]
Q=[F(8,5)*p for p in P]
mc(11,abcd(F(21),F(35),F(183,5),F(56)),lambda z: z==sum(Q)/len(Q),"scaled mean")
D=lambda tt:1260-12*tt
Rh=D(60*h)/S(100)
mc(12,abcd(R(126,10)-R(2,1000)*h, R(126,10)-R(12,100)*h, R(126,10)-R(72,10)*h, 756-R(72,10)*h),lambda e: simplify(e-Rh)==0,"R(h)=D(60h)/100 identity")
V=lambda tt:(48-F(3,2)*tt)**3
mc(13,abcd(16,24,28,32),lambda z: V(0)-V(z)==F(7,8)*V(0),"melted volume equals 7/8 original")
def dist2(tt): return (3*tt)**2+(6*max(tt-1,0))**2
roots=[r for r in solve(9*t**2+36*(t-1)**2-225,t) if r>=1]
assert len(roots)==1 and all(dist2(F(i,100))!=225 for i in range(0,101))
mc(14,abcd(F(5),F(3),F(7,3),F(2)),lambda z: dist2(z)==225,"distance equation, second starts 1 h later")
target=R(3,2)*2*sqrt(R(64,100))
mc(15,abcd(R(96,100),R(114,100),R(120,100),R(144,100)),lambda z: simplify(2*sqrt(z)-target)==0,"2 sqrt(L)=1.5 T(0.64)")
mc(16,abcd((F('64.90'),F('0.18')),(F('64.90'),F('0.36')),(F('64.72'),F('0.18')),(F('64.72'),F('0.36'))),lambda p:(p[0]-p[1],p[0]+p[1])==(F('64.72'),F('65.08')),"interval = mean +/- MOE")
h1,h2=symbols('h1 h2')
d=solve((15-R(13,2)*h1)-(15-R(13,2)*h2)-R(26,10),h2)[0]-h1
grid(17,[d*1000],"temperature drop 2.6 over 6.5 per km, to meters")
left=F(80)*(1-F(35,100))
mc(18,abcd(28,45,52,65),lambda z:z==left,"80% times 65%")
tab={0:7,3:-5,6:-17}
mc(19,abcd((-4,7),(-12,7),(4,7),(-4,-17)),lambda p: all(p[0]*i+p[1]==o for i,o in tab.items()),"test against all table rows")
# lateral area from 3D vertices via cross products
apex=(0,0,6); base=[(8,8,0),(-8,8,0),(-8,-8,0),(8,-8,0)]
area=0
for i in range(4):
    p=[base[i][j]-apex[j] for j in range(3)]; q=[base[(i+1)%4][j]-apex[j] for j in range(3)]
    c=(p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0])
    area+=sqrt(sum(z*z for z in c))/2
grid(20,[simplify(area)],"sum of four face areas by cross product")
# figure: line through (0,1),(2,7) is y=f(2x)-3
g=lambda xx: 1+F(7-1,2)*xx
mc(21,abcd(lambda z:3*z+1, lambda z:3*z+4, lambda z:6*z+4, lambda z:F(3,2)*z+4),lambda f: all(f(2*F(i))-3==g(F(i)) for i in (0,2,-1,5)),"figure points (0,1),(2,7); test f(2x)-3")
r=set(solve(x**2-10*x-21,x))|set(solve(x**2-10*x+21,x))
assert all(z.is_real for z in r) and all(simplify(abs(z**2-10*z)-21)==0 for z in r)
grid(22,[simplify(sum(r))],"solve |x^2-10x|=21, sum distinct roots")
print(json.dumps(out,indent=1,default=str))
