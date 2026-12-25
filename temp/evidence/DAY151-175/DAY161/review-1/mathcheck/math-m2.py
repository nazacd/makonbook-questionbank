import json, math
from fractions import Fraction as F
from sympy import symbols, sqrt, Rational as R, solve, expand, simplify, sin, atan, real_roots, Poly, nsimplify
x,a,b,k,y,p,q=symbols('x a b k y p q')
out=[]
def mc(n,res,method):
    t=[c for c,v in res.items() if v]
    out.append({"qid":"math-m2-%02d"%n,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def gi(n,vals,method):
    s=[str(v) for v in vals]
    out.append({"qid":"math-m2-%02d"%n,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})

gi(1,[F(1500)*F(104,100)],"1500*1.04")

# 2: equivalent AND form 6*(length)
ch={'A':(2,6*a+9*b),'B':(3,4*a+6*b),'C':(6,2*a+18*b),'D':(6,2*a+3*b)}
mc(2,{c:expand(n*e-(12*a+18*b))==0 and n==6 and expand(e-(12*a+18*b)/6)==0 for c,(n,e) in ch.items()},"equivalent with factors 6 and (total/6)")

f=lambda t:R(4,5)*t+4
rises=f(1)>f(0); yi=f(0); xi=solve(f(x),x)[0]
mc(3,{'A':rises and yi==4,'B':rises and yi==R(4,5),'C':(not rises) and yi==4,'D':rises and xi==4},"evaluate slope sign and intercepts")

mc(4,{c:2*v+3==10 for c,v in {'A':F(7),'B':F(5),'C':F(7,2),'D':F(3,2)}.items()},"2g+3=10")

tab={2:34,5:85,9:153}
fs={'A':lambda n:n+32,'B':lambda n:17*n,'C':lambda n:51*n-68,'D':lambda n:F(n,17)}
mc(5,{c:all(g(n)==h for n,h in tab.items()) for c,g in fs.items()},"check all table rows")

# 6: parabola through figure points
A,B,C=symbols('A B C')
s=solve([A-B+C,C-6,9*A+3*B+C],[A,B,C])
quad=s[A]*x**2+s[B]*x+s[C]
def ok(v):
    r=real_roots(Poly(quad-v,x))
    return len(set(r))==2 and simplify(abs(r[1]-r[0])-6)==0
mc(6,{c:ok(v) for c,v in zip('ABCD',[-10,-24,-42,-64])},"fit f from (-1,0),(0,6),(3,0); chord length 6")

gi(7,[sum(1 for i in range(-1000,1000) if -5<2*i+3<=12)],"enumerate integers")

cnt=sum(1 for n in range(-1000,6) if n+5>=0 and n!=2)
mc(8,{c:v==cnt for c,v in zip('ABCD',[11,10,9,3])},"enumerate n<6 with n+5>=0, n!=2; count=%d"%cnt)

X=symbols('X',positive=True)
mc(9,{c:simplify((X**5/X**2)**4-X**e)==0 for c,e in zip('ABCD',[7,12,18,28])},"symbolic simplify")

ts=solve(24+6*(x-2)-9*x,x); assert len(ts)==1 and ts[0]>2
mc(10,{c:v==9*ts[0] for c,v in zip('ABCD',[72,54,48,36])},"24+6(t-2)=9t")

mc(11,{c:40+v+104==180 for c,v in zip('ABCD',[64,40,36,14])},"vertical angle 104 is apex; triangle angle sum")

mean=(760*F('2.45')+40*F('3.25'))/800
mc(12,{c:F(v)==mean for c,v in zip('ABCD',['2.85','2.62','2.57','2.49'])},"weighted mean = %s"%float(mean))

def inter(v): return v+7>=0 and 2*v+91>=0 and simplify(3*sqrt(v+7)-sqrt(2*v+91))==0
assert solve(9*(x+7)-(2*x+91),x)==[4]
mc(13,{c:inter(v) for c,v in zip('ABCD',[70,12,11,4])},"substitute into g=h; unique solution of squared eq")

g=lambda t:t*t-6*t+5
n14=len(set(real_roots(Poly(g(g(x)),x))))
mc(14,{c:v==n14 for c,v in zip('ABCD',[4,3,2,1])},"count distinct real roots of f(f(x)) = %d"%n14)

ks=solve((3-k)/R(4)/2-R(5,4),k)
for v in ks:
    r=solve(4*x**2+v*x-3*x-9,x); assert len(r)==2 and all(t.is_real for t in r) and simplify(sum(r)/2-R(5,4))==0
gi(15,ks,"midpoint of roots (3-k)/8=5/4")

d=37
h=solve(x**2+144-d**2,x); h=[t for t in h if t>0]
gi(16,[12*t for t in h],"diagonal = diameter 37")

AC,BC=28,45; AB=sqrt(AC**2+BC**2)
sinD=R(4*BC)/(4*AB)
mc(17,{c:sinD==v for c,v in zip('ABCD',[R(45,53),R(28,45),R(28,53),R(45,212)])},"sin D = EF/DE")

s18=solve(a*2*(2-8)-3,a)[0]
r=solve(s18*x*(x-8)-R(15,4),x)
gi(18,[abs(r[1]-r[0])],"y=ax(x-8), a from (2,3), solve y=15/4")

sol=solve([3*p+2*q-22,5*p-2*q-10],[p,q])
mc(19,{c:v==8*sol[p] for c,v in zip('ABCD',[4,12,32,44])},"solve system")

mc(20,{c:F(360,n)==15 for c,n in zip('ABCD',[12,24,26,165])},"exterior angle 360/n")

m=F(3-5,6-2); c0=5-m*2; assert c0==6
gi(21,[(F(-9)-c0)/m],"line from (2,5),(6,3); solve f(k)=-9")

val=F(3*9,4)
mc(22,{c:v==val for c,v in zip('ABCD',[F(4,3),F(9,4),F(27,4),F(27)])},"m=4t,n=9t")
print(json.dumps(out))
