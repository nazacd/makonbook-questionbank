import json, itertools, random
from fractions import Fraction as F
from sympy import symbols, solve, Rational as R, simplify, sqrt, Poly, factor, log, expand, discriminant
x,y,k,v,b,c=symbols('x y k v b c')
out=[]
def mcq(n,res,method):
    t=[l for l,ok in res.items() if ok]
    out.append(dict(qid="math-m1-%02d"%n,answer=t[0] if len(t)==1 else ("none" if not t else "multiple"),choice_results={l:bool(res[l]) for l in "ABCD"},method=method))
def grid(n,sols,method):
    s=[str(a) for a in sols]
    out.append(dict(qid="math-m1-%02d"%n,answer=s[0] if len(s)==1 else ("none" if not s else "multiple"),choice_results=None,all_answers=s,method=method))
def ch(a,b_,c_,d): return dict(A=a,B=b_,C=c_,D=d)

f=lambda t:t*t-15*t+44
mcq(1,{l:f(t)==0 for l,t in ch(-11,11,22,44).items()},"substitute each choice into f")

# random polynomials with a simple root at -7 and no other forced roots
random.seed(1)
ps=[expand((x+7)*(x**2+random.randint(1,9))*random.randint(1,5)) for _ in range(20)]+[x+7]
mcq(2,{l:all(p.as_poly(x).rem(g.as_poly(x)).is_zero for p in ps) for l,g in ch(x+7,x-7,7*x,x**2-49).items()},"divisibility over polynomials with root -7")

pts=[(F(t),(3*F(t)-7)/5) for t in range(-5,6)]
vals={12*a-20*bb for a,bb in pts}
grid(3,sorted(vals),"evaluate 12x-20y on solutions of 3x-5y=7")

mcq(4,{l:F(1,2)*(4*t+12)==40 for l,t in ch(2,7,14,17).items()},"substitute")

# figure: AE=DE, BE=CE, A-E-D and B-E-C collinear: point reflection through E gives AB=CD
vals=set()
for ax,ay,bx,by in [(-3,2,4,5),(-7,1,2,9),(-5,-2,6,1)]:
    A=(ax,ay);B=(bx,by);D=(-ax,-ay);C=(-bx,-by)
    ratio=((A[0]-B[0])**2+(A[1]-B[1])**2)/R((C[0]-D[0])**2+(C[1]-D[1])**2)
    vals.add(485*sqrt(ratio))
grid(5,sorted(vals),"figure: SAS congruence (point reflection about E), AB=CD=485")

need=9*6*F(1,2)-15
mcq(6,{l:t==need for l,t in ch(12,27,39,42).items()},"volume minus returned")

# Q7: x portraits, landscapes = 36 - x
xs=[t for t in range(37) if t+(t+8)==36]
p=xs[0]; land=36-p
q=p+8
mcq(7,ch(q==p,q==land,q==36,q==land-p),"x=%d portraits, x+8=%d equals landscapes"%(p,q))

d=25*15-9*15
mcq(8,{l:t==d for l,t in ch(16,34,135,240).items()},"(25-9)*15")

mcq(9,{l:expand((2*x+t)*5*x-(10*x**2+40*x))==0 for l,t in ch(4,8,35,40).items()},"polynomial identity")

P=symbols('P'); grid(10,solve(240*(1+P/100)-(240+84),P),"solve 240(1+p/100)=324")

area=F(1,2)*7*6
mcq(11,{l:F(str(t))==area for l,t in ch(6.5,13,21,42).items()},"half base times height")

# figure: line through (0,4) and (10,24)
m=F(24-4,10); grid(12,[4+m*8],"graph: y=4+2x at x=8")

# Q13 conceptual
h=5; clock=8+h
mcq(13,ch(False,False,False,clock==13),"reasoned: P(5)=180 means 180 people 5 h after 8 a.m. (1 p.m.); A wrong time, B is a change not a value, C swaps input/output")

# figure read of scatterplot
data=[16.5,19.5,24.5,28,31.5,36.5,39.5,44.5,47.5,52.5]
X=list(range(1,11))
def fit(xs_,ys):
    n=len(xs_);mx=sum(xs_)/n;my=sum(ys)/n
    s=sum((a-mx)*(q-my) for a,q in zip(xs_,ys))/sum((a-mx)**2 for a in xs_)
    return s,my-s*mx
import math
s,i=fit(X,data); sl=sum((q-(i+s*a))**2 for a,q in zip(X,data))
es,ei=fit(X,[math.log(q) for q in data]); se=sum((q-math.exp(ei+es*a))**2 for a,q in zip(X,data))
lin=sl<se; prop=abs(i)<1
diffs=[b_-a for a,b_ in zip(data,data[1:])]; pct=[b_/a-1 for a,b_ in zip(data,data[1:])]
mcq(14,ch(lin and max(diffs)-min(diffs)<=2.5, lin and prop, not lin, False),"reasoned: linear SSE %.2f vs exp %.2f, intercept %.1f (not proportional), differences 3-5; positive start does not imply exponential"%(sl,se,i))

t=solve((2*x+20)+(4*x-8)-180,x)[0]; angA=2*t+20
mcq(15,{l:u==angA for l,u in ch(28,76,104,136).items()},"figure: opposite angles of cyclic quadrilateral are supplementary")

mean=F(sum([450]*14+[280]*6),20)
mcq(16,{l:u==mean for l,u in ch(F(450+280,2),F(450+280,20),F(14*450+6*280,20),F(14*450+6*280,2)).items()},"direct mean of all stall sales")

w=next(n for n in range(0,1000) if 9+5*n>23+3*n)
mcq(17,{l:u==w for l,u in ch(3,7,8,12).items()},"first whole week with 9+5n>23+3n")

sol=solve([2*(b+c)-54,3*(b-c)-63],[b,c],dict=True)[0]
def same(eqs):
    s_=solve(eqs,[b,c],dict=True)
    return len(s_)==1 and s_[0]==sol
mcq(18,ch(same([2*(b+c)-54,3*(b-c)-63]),same([2*(b-c)-54,3*(b+c)-63]),same([3*(b+c)-54,2*(b-c)-63]),same([(b+c)/2-54,(b-c)/3-63])),"distance = rate x time each way; compare solution sets")

def two(K):
    if K==0: return False
    return 12**2-4*K*(-9)>0
mcq(19,{l:two(K) for l,K in ch(-8,-4,-2,0).items()},"discriminant 144+36k>0 and k!=0")

base=F(180-118); apex=180-2*base
grid(20,[apex],"figure: base angle 180-118=62, apex 180-2*62")

u=symbols('u'); roots=solve(u**2-36*u+128,u)
sols=[log(r,2) for r in roots if r>0]
sols=[simplify(a.rewrite(log)) for a in sols]
total=simplify(sum(sols))
assert all(2**(2*a)-36*2**a+128==0 for a in [2,5])
grid(21,[total],"u=2^x: u=4,32, x=2,5 (quadratic in u has only these), sum")

K=R(3,2); res={}
samples=[(R(3),R(3,2)),(R(10),R(5,4)),(R(7),R(9,5))]
exprs=ch(k*v,(2*k-1)*v,k*v/(2+k),k*v/(2-k))
for l,e in exprs.items():
    ok=True
    for vv,kk in samples:
        r=e.subs({v:vv,k:kk}); ok&= (2*vv*r/(vv+r)-kk*vv)==0
    res[l]=ok
mcq(22,res,"substitute each expression into A(x)=kv at several (v,k)")
print(json.dumps(out,indent=1,default=str))
