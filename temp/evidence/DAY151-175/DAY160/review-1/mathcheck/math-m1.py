import json
from fractions import Fraction as F
from sympy import symbols, Rational as R, sqrt, pi, solve, Eq, simplify, real_roots, Poly, factor_list

x,y,s,T,n,c,k,b=symbols('x y s T n c k b')
out=[]
def q(i): return "math-m1-%02d"%i
def mcq(i,res,method):
    good=[l for l,v in res.items() if v]
    ans=good[0] if len(good)==1 else ("none" if not good else "multiple")
    out.append({"qid":q(i),"answer":ans,"choice_results":{l:bool(v) for l,v in res.items()},"method":method})
def grid(i,vals,method):
    vals=[str(v) for v in vals]
    ans=vals[0] if len(vals)==1 else ("none" if not vals else "multiple")
    out.append({"qid":q(i),"answer":ans,"choice_results":None,"all_answers":vals,"method":method})
def vals(i,d,sols,method):
    mcq(i,{l:any(simplify(v-z)==0 for z in sols) for l,v in d.items()},method)
def same(a,b_): return simplify(a-b_)==0
L="ABCD"

# 1: desk count 80 - n + 12 = 35
vals(1,dict(zip(L,[45,57,68,92])),[m for m in range(0,200) if 80-m+12==35],"search n with 80-n+12=35")

# 2: figure: Felt through (12,0),(0,18); Time through (24,0),(0,12); y=2x, whole
def line_ok(h,cp,xi,yi): return F(h,xi)+F(cp,yi)<=1
best=max(h for h in range(0,100) if line_ok(h,2*h,12,18) and line_ok(h,2*h,24,12))
vals(2,dict(zip(L,[8,6,5,4])),[best],"integer search h with caps=2h under both figure lines")

# 3
f=lambda t:R(7,4)*t+4
d=simplify(f(c+8)-f(c)); assert d.is_number
grid(3,[d],"symbolic f(c+8)-f(c)")

# 4
vals(4,dict(zip(L,[16,24,48,135])),[R(144,3**2)],"evaluate N(3)")

# 5: km per hour = 60 min / (5 min/km)
grid(5,[F(60,5)],"distance in 60 minutes at 5 min/km")

# 6
grid(6,solve(Eq(k/100*40,23+31),k),"solve k% of 40 = 54")

# 7
grid(7,solve(Eq(6*12+k,107),k),"solve 6*12+setup=107")

# 8: compare each system's solution set with that of the true situation
truth=[(a,7-a) for a in range(0,8) if 8*a+11*(7-a)==65]
systems={"A":(lambda a,bb:(a+bb-7,8*a+11*bb-65)),"B":(lambda a,bb:(a+bb-7,11*a+8*bb-65)),
         "C":(lambda a,bb:(a+bb-65,8*a+11*bb-7)),"D":(lambda a,bb:(a+bb-65,11*a+8*bb-7))}
A_,B_=symbols('a b')
true_eqs={A_+B_-7, 8*A_+11*B_-65}
res={}
for l,fn in systems.items():
    es=fn(A_,B_)
    res[l]=solve(es,[A_,B_],dict=True)==solve(list(true_eqs),[A_,B_],dict=True)
assert len(truth)==1
mcq(8,res,"solution of each system vs modeled lock counts")

# 9
true=lambda t:96+F(5,12)*t
ch={"A":lambda t:96*t+F(5,12),"B":lambda t:5*t+96,"C":lambda t:F(12,5)*t+96,"D":lambda t:F(5,12)*t+96}
mcq(9,{l:all(g(t)==true(t) for t in range(0,121,12)) for l,g in ch.items()},"compare with 96 + 5 per 12 in")

# 10: smallest sum of squared residuals
data=[(2,F('7.1')),(4,F('12.8')),(6,F('19.2')),(8,F('24.9')),(10,F('31.1'))]
ch={"A":lambda t:F(t,3)+1,"B":lambda t:2*t+3,"C":lambda t:3*t+1,"D":lambda t:6*t-5}
sse={l:sum((v-g(t))**2 for t,v in data) for l,g in ch.items()}
mcq(10,{l:sse[l]==min(sse.values()) for l in sse},"least squared residuals among choices")

# 11
sols=solve(x-11*sqrt(x)+19,x)
assert len(sols)==2 and all(abs((z-11*sqrt(z)+19).evalf(50))<1e-30 for z in sols)
tot=simplify(sum(sols))
vals(11,dict(zip(L,[159,121,102,83])),[tot],"solve radical equation and sum roots")

# 12
vals(12,dict(zip(L,[14,28,42,84])),[R(1,3)*6**2*7],"cone volume /pi")

# 13
sol=solve(Eq(T,R(3,2)*s+5),s)[0]
ch=[(T-5)/R(3,2),(T+5)/R(3,2),T/R(3,2)-5,R(3,2)*(T-5)]
mcq(13,{l:same(e,sol) for l,e in zip(L,ch)},"solve for s and compare")

# 14: symmetry about x=a iff p(a+t)=p(a-t)
p=lambda t:5*(t-4)**2+1
t=symbols('t')
mcq(14,{l:same(p(a+t),p(a-t)) for l,a in zip(L,[5,4,1,-4])},"test reflection symmetry")

# 15: figure: quarter annulus, radii OA=4, OB=10
area=pi*(10**2-4**2)/4
vals(15,dict(zip(L,[21*pi,25*pi,36*pi,84*pi])),[area],"quarter annulus area from figure")

# 16
ks=[]
for bv in solve(Eq(-3*b+b,-14),b): ks.append(-3*1+bv)
vals(16,dict(zip(L,[-17,R(1,2),4,7])),ks,"solve b from (b,-14), then k")

# 17
cnt=len(set(real_roots(Poly((x-5)*(x**2+4),x))))
mcq(17,{l:cnt==m for l,m in zip(L,[3,2,1,0])},"count distinct real roots")

# 18
sides=[18,24,24]; per=sum(F(v)*F(6,min(sides)) for v in sides)
vals(18,dict(zip(L,[8,22,30,54])),[R(per.numerator,per.denominator)],"scale similar triangle")

# 19: centres (0,5),(10,5),(5,Y) tangent, Y above
Y=symbols('Y',real=True)
Ys=[v for v in solve(Eq(5**2+(Y-5)**2,10**2),Y) if v>5]
h=Ys[0]+5
vals(19,dict(zip(L,[5+5*sqrt(3),10+5*sqrt(2),10+5*sqrt(3),R(20)])),[h],"tangent circle centres")

# 20
pts=solve([x+y-11,x*y-24],[x,y],dict=True)
xs=sorted(p_[x] for p_ in pts); assert len(xs)==2
vals(20,dict(zip(L,[2,5,8,11])),[xs[1]-xs[0]],"solve system, difference of x")

# 21
grid(21,[m for m in range(10,100) if m//10==m%10+3 and m==7*(m//10+m%10)],"search two-digit numbers")

# 22
grid(22,[m for m in range(0,1000) if m*(m-1)//2==45],"search group count")

print(json.dumps(out,indent=1))
