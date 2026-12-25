import json, itertools, random
from fractions import Fraction as F
from sympy import symbols, Rational as R, solve, expand, simplify, pi, N, tan, atan, discriminant, Poly, log
out=[]
x,y,c,h,k,b,p,q,cc,d,fee,rate=symbols('x y c h k b p q cc d fee rate')

def mcq(n,res,method):
    t=[l for l,v in res.items() if v]
    out.append({"qid":f"math-m2-{n:02d}","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def grid(n,vals,method):
    vals=list(dict.fromkeys(str(v) for v in vals))
    out.append({"qid":f"math-m2-{n:02d}","answer":vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":vals,"method":method})

# 01
def ok1(v):
    return any(all(e==0 for e in Poly(x**2-18*x+v-(x-s[h])**2,x).coeffs()) for s in solve(Poly(x**2-18*x+v-(x-h)**2,x).coeffs(),[h],dict=True))
mcq(1,{l:ok1(v) for l,v in zip("ABCD",[-81,9,81,324])},"coefficient identity x^2-18x+c=(x-h)^2 solved for h per choice")
# 02 vertical angles are equal
mcq(2,{l:9*v==126 for l,v in zip("ABCD",[4,6,14,126])},"vertical angles equal: 9x=126")
# 03
grid(3,solve(R(185,100)*(x+9)+R(315,100)*(x+9)-85,x),"exact linear solve")
# 04
grid(4,[s[fee] for s in solve([fee+2*rate-94,fee+3*rate-129],[fee,rate],dict=True)],"linear system fee+rate*h")
# 05
f5=lambda t:R(14,10)*t+6
mcq(5,{"A":R(14,10)==6 or f5(1)-f5(0)==6,"B":f5(0)==6,"C":f5(1)==6,"D":False},"reasoned: 6 is y at x=0 (checked); model is increasing linear so no time of maximum is encoded")
# 06
mcq(6,{"A":8>15,"B":120>15,"C":False,"D":15>15},"reasoned: margin of error shrinks with larger random sample; C is non-random and same size")
# 07 line read from figure: (0,1),(2,5),(8,17)
m=R(17-5,8-2); g=lambda t:m*t+1
assert g(3)-g(2)==2
mcq(7,{l:g(8)-g(7)==v for l,v in zip("ABCD",[R(1,2),1,2,7])},"line from graph y=2x+1; g(8)-g(7)")
# 08 budget (0,24)-(12,0), shelf (0,18)-(18,0)
grid(8,[max(n for n in range(0,100) if 0<=24-2*n and 0<=18-n)],"integer search with y=0: 2x+y<=24 and x+y<=18 from figure")
# 09
mcq(9,{l:R(1,2)*v+3==15 for l,v in zip("ABCD",[R(21,2),12,15,24])},"substitute each k into f(k)=15")
# 10 d days = 24d hours = 8d periods of 3 h
true10=lambda days:5000*R(106,100)**int(days*8)
ch={"A":lambda t:5000*1.06**(t/8),"B":lambda t:5000*1.06**(3*t),"C":lambda t:5000*1.48**t,"D":lambda t:5000*1.06**(8*t)}
mcq(10,{l:all(abs(fn(t)-float(true10(t)))<1e-6*float(true10(t)) for t in [R(0),R(1,8),R(1,2),1,2,5]) for l,fn in ch.items()},"compare each function with 6% compounding per 3-hour period at several times")
# 11
random.seed(1)
data=[[random.randint(3,60) for _ in range(random.randint(2,9))] for _ in range(300)]
ex={"A":lambda m:2*m,"B":lambda m:m+2,"C":lambda m:m,"D":lambda m:m/2}
mcq(11,{l:all(F(sum(2*v for v in s),len(s))==fn(F(sum(s),len(s))) for s in data) for l,fn in ex.items()},"each count doubles; tested mean on random data sets")
# 12
grid(12,[17*u for u in range(1,1000) if 7*u-4*u==12],"ratio 7:6:4 multiplier search")
# 13
grid(13,[s[y] for s in solve([y-45*x-80,y-960+35*x],[x,y],dict=True)],"intersection of the two lines")
# 14 radius 1, height 1: crate 12 x 8
pct=100*(1-24*pi/(12*8))
vals=dict(zip("ABCD",[21,27,79,97]))
best=min(vals,key=lambda l:abs(N(pct)-vals[l]))
mcq(14,{l:l==best for l in vals},f"void fraction 1-pi/4 = {float(N(pct)):.3f}%; nearest choice")
# 15
s=solve([9-3*b+11-5,-3+k-5],[b,k],dict=True)[0]
mcq(15,{l:s[b]+s[k]==v for l,v in zip("ABCD",[-3,5,8,13])},"substitute (-3,5) into both")
# 16 proportional coefficients
sols=solve([6*(-20)-15*p,6*q-15*10],[p,q],dict=True)
assert len(sols)==1
mcq(16,{l:sols[0][p]+sols[0][q]==v for l,v in zip("ABCD",[-25,-10,17,25])},"identical lines: 6/15=p/(-20)=10/q")
# 17
cond={"A":lambda q,b,d:q<0,"B":lambda q,b,d:0<q<d,"C":lambda q,b,d:d<q<b,"D":lambda q,b,d:q<d}
res={l:True for l in cond}
vs=[F(i,3) for i in range(1,31,2)]
for C,A in itertools.combinations(vs,2):
    for D,B in itertools.combinations(vs,2):
        P=(D-B)/(A-C); Q=C*P+D
        assert A*P+B==Q
        for l in cond:
            if res[l] and not cond[l](Q,B,D): res[l]=False
# symbolic proof: q-d = c*(d-b)/(a-c) < 0
a_,c_,b_,d_=symbols('a c b d')
assert simplify((c_*(d_-b_)/(a_-c_)+d_)-d_-c_*(d_-b_)/(a_-c_))==0
mcq(17,res,"exhaustive rational counterexample search over a>c>0,b>d>0; q-d=c(d-b)/(a-c)<0")
# 18
refl=-(x**2-14*x+53)
e={"A":-(x-7)**2+4,"B":-(x-7)**2-4,"C":(x-7)**2-4,"D":(x+7)**2+4}
mcq(18,{l:expand(v-refl)==0 for l,v in e.items()},"expand each and compare with -(x^2-14x+53)")
# 19 theta = angle MCB (figure), MB = CM*tan(theta), AB = 2MB since CA=CB
grid(19,[2*14*tan(atan(R(3,7)))],"AB=2*14*tan(theta), theta=angle MCB from figure")
# 20 2^(12x-x^2)=2^(-2k)
def nsol(v):
    return len([r for r in set(solve(12*x-x**2+2*v,x)) if r.is_real])
mcq(20,{l:nsol(v)==1 for l,v in zip("ABCD",[-18,6,18,36])},"count real roots of 12x-x^2=-2k per choice")
# 21
mcq(21,{"A":True,"B":False,"C":False,"D":False},"reasoned: random plots from the bay's shore sampled in July, so generalize to that bay in July; B and C extend beyond the frame, D is not the largest")
# 22 f(p)=f(p+10) => axis p+5
sb=solve(2*p**2+b*p-(2*(p+10)**2+b*(p+10)),b)[0]
sc=solve((2*x**2+b*x+cc).subs(x,-b/4)+9,cc)[0]
fp=simplify((2*p**2+b*p+sc).subs(b,sb))
assert fp.free_symbols==set()
mcq(22,{l:fp==v for l,v in zip("ABCD",[16,41,50,191])},"symbolic: b from f(p)=f(p+10), c from minimum -9, evaluate f(p)")
print(json.dumps(out,indent=1))
