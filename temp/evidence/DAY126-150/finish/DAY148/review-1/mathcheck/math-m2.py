import json, math
from fractions import Fraction as F
from itertools import product
import sympy as sp

x,s,g,w,p,h,t=sp.symbols('x s g w p h t', real=True)
out=[]
def mcq(q,res,method):
    c={k:bool(v) for k,v in res.items()}
    t_=[k for k in c if c[k]]
    ans=t_[0] if len(t_)==1 else ('none' if not t_ else 'multiple')
    out.append(dict(qid=f'math-m2-{q:02d}',answer=ans,choice_results=c,method=method))
def grid(q,vals,method):
    a=[str(v) for v in vals]
    out.append(dict(qid=f'math-m2-{q:02d}',answer=a[0] if len(a)==1 else ('none' if not a else 'multiple'),choice_results=None,all_answers=a,method=method))

# 01
ns=[n for n in range(0,251) if 170+n==250]
grid(1,[F(n,250) for n in ns],'evening balcony n from row total 170+n=250; n/250')

# 02: compare solution sets with situation {g=s+4, 3s+2g=38}
truth=[sp.Eq(g,s+4),sp.Eq(3*s+2*g,38)]
T=sp.solve(truth,[s,g],dict=True)
ch={'A':[sp.Eq(s,g+4),sp.Eq(3*s+2*g,38)],'B':[sp.Eq(g,s+4),sp.Eq(3*s+2*g,38)],
    'C':[sp.Eq(g,s+4),sp.Eq(2*s+3*g,38)],'D':[sp.Eq(g,4*s),sp.Eq(3*s+2*g,38)]}
mcq(2,{k:sp.solve(v,[s,g],dict=True)==T for k,v in ch.items()},'system from conditions; compare solution sets')

grid(3,[len([d for d in range(-100,1000) if 4<d<13])],'count integers with 4<d<13')

sols=[n for n in range(0,1000) if 200+65*n+35*n==1500]
mcq(4,{k:v in sols for k,v in dict(A=5,B=11,C=13,D=15).items()},'200+(65+35)n=1500')

mcq(5,{k:2*(-3)+v==-11 for k,v in dict(A=-5,B=-4,C=5,D=17).items()},'substitute (-3,t) into 2x+y=-11')

e=sp.sqrt(7)+sp.sqrt(63)
mcq(6,{k:sp.simplify(e-v)==0 for k,v in dict(A=3*sp.sqrt(7),B=sp.sqrt(70),C=4*sp.sqrt(7),D=sp.Integer(21)).items()},'exact simplification')

grid(7,[abs(5-14)],'k=|5-14|')
grid(8,[F(3668,4)],'mass/volume')

# 09 histogram: bins [10,20),... counts read from figure
bins=[(10,20,30),(20,30,20),(30,40,10),(40,50,10),(50,60,5)]
N=sum(c for *_,c in bins); assert N==75
pos=(N+1)//2; acc=0
for lo,hi,c in bins:
    acc+=c
    if acc>=pos: mlo,mhi=lo,hi; break
# range in open interval (min of last - max of first, max of last - min of first)
rlo,rhi=bins[-1][0]-bins[0][1], bins[-1][1]-bins[0][0]
mcq(9,{k:(mlo<=m<mhi) and (rlo<r<rhi) for k,(m,r) in dict(A=(17,25),B=(17,43),C=(24,25),D=(24,43)).items()},f'median (38th value) in [{mlo},{mhi}); range in ({rlo},{rhi})')

mcq(10,{k:sp.expand(f.subs(x,x+1)-(6*x+11))==0 for k,f in dict(A=6*x-5,B=6*x+5,C=6*x+11,D=6*x+17).items()},'check f(x+1)=6x+11 identically')

# 11 Pythagorean: diagonal 39, height 15; choice must have same positive solution set
W=sp.sqrt(39**2-15**2)
ch={'A':w+15-39,'B':w**2-15**2-39**2,'C':w**2+39**2-15**2,'D':w**2+15**2-39**2}
mcq(11,{k:[r for r in sp.solve(v,w) if r.is_real and r>0]==[W] for k,v in ch.items()},'positive solution must equal sqrt(39^2-15^2)')

obj=10+16>=24; cost=250*10+450*16<=9000
mcq(12,dict(A=obj and cost,B=cost and not obj,C=not obj and not cost,D=obj and not cost),f'objects=26 ok={obj}; cost={250*10+450*16} ok={cost}')

grid(13,[F(60,360)*21],'arc = 60/360 of circumference 21')

k=sp.symbols('k')
ks=[r for r in sp.solve(sp.discriminant(x**2-k*x+k+24,x),k) if r>0]
grid(14,ks,'discriminant zero, positive root')

# 15: AD=BD=BC (ticks), angle A=38; coordinates
A=(0,0); a=math.radians(38); D=(1,0)
B=(2*math.cos(a)*math.cos(a), 2*math.cos(a)*math.sin(a))  # on ray at 38 deg with BD=AD=1
assert abs(math.dist(B,D)-1)<1e-12
C=(D[0]+2*(B[0]-D[0]),0)  # other point of line AC at distance BD from B
assert abs(math.dist(B,C)-1)<1e-12 and C[0]>D[0]
u=(D[0]-B[0],D[1]-B[1]); v=(C[0]-B[0],C[1]-B[1])
ang=math.degrees(math.acos((u[0]*v[0]+u[1]*v[1])/(math.hypot(*u)*math.hypot(*v))))
mcq(15,{kk:abs(ang-val)<1e-9 for kk,val in dict(A=28,B=38,C=76,D=104).items()},'coordinates: AD=BD=BC, angle A=38; angle DBC computed')

edge3=sp.pi*15**2*4
mcq(16,{kk:sp.simplify(v**3-edge3)==0 for kk,v in dict(A=sp.cbrt(900*sp.pi),B=sp.sqrt(900*sp.pi),C=sp.cbrt(900),D=sp.cbrt(120*sp.pi)).items()},'edge^3 = pi*15^2*4')

# 17: lines read from figure: f through (0,80),(4,240); g through (0,0),(4,240). f has the fee.
fx=lambda z:80+40*z; gx=lambda z:60*z
assert fx(8)==400 and gx(8)==480
dom=[F(i,4) for i in range(1,4001)]
truthset=[z for z in dom if fx(z)<gx(z)]
conds=dict(A=lambda z:0<z<4,B=lambda z:z>4,C=lambda z:z>240,D=lambda z:z>0)
mcq(17,{kk:[z for z in dom if c(z)]==truthset for kk,c in conds.items()},'80+40x<60x over sampled x>0')

# 18: W=a*b^x
b=sp.Rational(60,480)**sp.Rational(1,3); a0=480/b**2
assert sp.simplify(a0*b**5-60)==0
mcq(18,{kk:sp.simplify(a0-v)==0 for kk,v in dict(A=760,B=960,C=1920,D=30720).items()},'exponential through (2,480),(5,60); value at 0')

# 19: graph points (-2,-4) vertex, (0,-2), (2,4) read from figure
aa,bb,cc=sp.symbols('aa bb cc')
G=aa*x**2+bb*x+cc
sol=sp.solve([G.subs(x,-2)+4,G.subs(x,0)+2,G.subs(x,2)-4],[aa,bb,cc])
G=G.subs(sol); assert G.subs(x,-4)==-2 and G.subs(x,-6)==4
y0=(G.subs(x,x+2)-3).subs(x,0)
mcq(19,{kk:y0==v for kk,v in dict(A=-7,B=-5,C=-2,D=1).items()},'fit parabola; f(x)=graph(x+2)-3; f(0)')

# 20
Nn=sp.Integer(1); M=Nn*(1-p/100); L=M*(1+p/100)
pct=(Nn-L)/Nn*100
ch=dict(A=sp.Integer(0),B=p**2/10000,C=p**2/100,D=2*p)
mcq(20,{kk:sp.simplify(pct-v)==0 for kk,v in ch.items()},'(N-L)/N*100 with L=N(1-p/100)(1+p/100)')

diff=-3*t**2+36*t-(12*t+20)
cands=[0,12]+[r for r in sp.solve(sp.diff(diff,t),t) if 0<=r<=12]
mx=max(diff.subs(t,c) for c in cands)
mcq(21,{kk:mx==v for kk,v in dict(A=16,B=28,C=96,D=108).items()},'maximize P-D on [0,12]')

# 22: general f=c(x-r1)(x-r2)
r1,r2,c=sp.symbols('r1 r2 c',nonzero=True)
fexpr=c*(x-r1)*(x-r2)
gexpr=-3*fexpr.subs(x,x-h)
zs=sp.solve(sp.factor(gexpr),x)
total=sum(zs); S=r1+r2
mcq(22,{kk:sp.simplify(total-v)==0 for kk,v in dict(A=S+2*h,B=S+h,C=S-2*h,D=-3*S+2*h).items()},'zeros of -3f(x-h) are r+h')

print(json.dumps(out,indent=1))
