import json, random
from fractions import Fraction as F
import sympy as sp
x,y,n,a,t,b,s=sp.symbols('x y n a t b s')
out=[]
def mc(q,res,method):
    tr=[k for k,v in res.items() if v]
    ans=tr[0] if len(tr)==1 else ('none' if not tr else 'multiple')
    out.append(dict(qid=f'math-m1-{q:02d}',answer=ans,choice_results={k:bool(v) for k,v in res.items()},method=method))
def gr(q,vals,method):
    v=[str(i) for i in vals]
    out.append(dict(qid=f'math-m1-{q:02d}',answer=v[0] if len(v)==1 else ('none' if not v else 'multiple'),choice_results=None,all_answers=v,method=method))
Z=lambda e: sp.simplify(e)==0

# 1: random data sets, correct the minimum (lower by 6)
random.seed(1); deltas=set()
for _ in range(2000):
    d=random.sample(range(100,1000),12); m=min(d); c=[v-6 if v==m else v for v in d]
    deltas.add((max(c)-min(c))-(max(d)-min(d)))
mc(1,{k:deltas=={v} for k,v in zip('ABCD',[F(6),F(1,2),F(-6),F(0)])},'simulate correcting the minimum')
# 2: exterior angle from coordinates
P,Q=38,67; R=180-P-Q
gr(2,[180-R],'linear pair with angle R')
# 3: domain: t>=0 and distance left between 0 and 10
dom=sp.Interval(0,sp.oo).intersect(sp.solveset((10-t/5)>=0,t,sp.S.Reals)).intersect(sp.solveset((10-t/5)<=10,t,sp.S.Reals))
mc(3,{'A':dom==sp.Interval(0,F(1,5)),'B':dom==sp.Interval(0,10),'C':dom==sp.Interval(-sp.oo,50),'D':dom==sp.Interval(0,50)},'solve 0<=R(t)<=10, t>=0')
# 4
base=(x-6)*(x**2+6*x+36)
mc(4,{k:Z(base+e-x**3) for k,e in zip('ABCD',[216,-216,72*x+216,-12*x**2+216])},'expand identity')
# 5: graph points (0,600),(6,300) read from figure
m=F(300-600,6-0)
mc(5,{k:m==-v for k,v in zip('ABCD',[600,300,50,6])},'slope from figure')
# 6: figure line through (0,-4),(2,0); shaded below
ks={yy-2*xx for xx,yy in [(0,-4),(2,0),(1,-2),(3,2),(5,6)]}
def region_ok(k): return ks=={k} and all(yy<=2*xx+k for xx,yy in [(4,0),(0,-6),(5,-5)]) and not any(yy<=2*xx+k for xx,yy in [(0,0),(-4,0),(2,4)])
mc(6,{c:region_ok(v) for c,v in zip('ABCD',[-8,-4,2,4])},'boundary points from figure, shaded below')
# 7
r=sp.sqrt(196)
mc(7,{c:Z(2*sp.pi*r-v*sp.pi) for c,v in zip('ABCD',[28,98,196,392])},'C=2*pi*r')
# 8
gr(8,sp.solve(65*(1+a/100)-91,a),'solve percent increase')
# 9: term s equals which cost, for several s
g=F(5,100); p=F(25,100)
vals={'A':lambda s:g*s*s,'B':lambda s:p*s,'C':lambda s:None,'D':lambda s:4*p*s}
mc(9,{c:all(f(F(k))==k for k in range(1,20)) for c,f in vals.items()},'match term s to cost component')
# 10
mc(10,{c:(5*(0-4)+3+v)==0 for c,v in zip('ABCD',[-23,-3,17,23])},'shifted line passes through origin')
# 11
fs=[x/30,30/(x+30),x/(x+30),(x+30)/x]
mc(11,{c:all(f.subs(x,v)==sp.Rational(v,30+v) for v in [1,2,7,30,100]) for c,f in zip('ABCD',fs)},'mint/total mass')
# 12
sols=sp.solve([y-2*x**2+11,y-16+x**2],[x,y],dict=True)
sums={d[x]+d[y] for d in sols}
mc(12,{c:v in sums for c,v in zip('ABCD',[3,4,7,16])},f'intersections; a+b in {sorted(sums)}')
# 13
sol=sp.solve([2*x+y-9*n+4,x-y-3*n-10],[x,y])
mc(13,{c:Z(sol[x]-e) for c,e in zip('ABCD',[4*n+2,4*n+6,n-8,12*n+6])},'solve system')
# 14
es=[x+y-4,3*x+7*y,7*x-3*y,7*x+3*y]
mc(14,{c:all(e.subs({x:px,y:py})==0 for px,py in [(0,0),(-3,7)]) for c,e in zip('ABCD',es)},'both points satisfy')
# 15
mc(15,{c:Z(sp.expand_log(sp.log(sp.Integer(3)**sp.Rational(v.numerator,v.denominator)*sp.Integer(9)**(sp.Rational(v.numerator,v.denominator)-2),3),force=True)-11) or sp.Integer(3)**sp.Rational(v.numerator,v.denominator)*sp.Integer(9)**(sp.Rational(v.numerator,v.denominator)-2)==3**11 for c,v in zip('ABCD',[F(13,3),F(5),F(13,2),F(15)])},'exponent equation x+2(x-2)=11')
# 16
tab=[[9,14,7],[6,11,8],[12,5,8]]
gr(16,[F(tab[2][0],sum(map(sum,tab)))],'blue crescent / total')
# 17
bv=sp.expand((a+3)**2-6*(a+3))
mc(17,{c:Z(bv-e) for c,e in zip('ABCD',[a**2-9,a**2+12,a**2-6*a-9,a**2-6*a+3])},'substitute a+3')
# 18
mc(18,{c:(v-1)*28==336 for c,v in zip('ABCD',[10,11,12,13])},'treads=risers-1')
# 19
ang=sp.pi*38/180; X=12*sp.sin(ang)
eqs=[(sp.cos(ang),X/12),(sp.tan(ang),X/12),(sp.sin(ang),X/12),(sp.sin(ang),12/X)]
mc(19,{c:abs(sp.N(l-r_,50))<1e-40 for c,(l,r_) in zip('ABCD',eqs)},'x is opposite side, hypotenuse 12')
# 20: choice is True if it is NOT a factor
fs=[2*x-3,4*x**2+3,4*x**2-9,4*x**2+9]
mc(20,{c:sp.rem(16*x**4-81,f,x)!=0 for c,f in zip('ABCD',fs)},'polynomial remainder; true = not a factor')
# 21
disc=sp.discriminant(sp.expand((x-3)**2+(2*x+b+1)**2-45),x)
gr(21,[v for v in sp.solve(disc,b) if v>0],'zero discriminant, b>0')
# 22
gr(22,[k for k in range(36,100000,36) if k//9-k//12==4],'exhaustive search over multiples of 36')
print(json.dumps(out,indent=1))
