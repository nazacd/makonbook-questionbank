import json
from fractions import Fraction as F
import sympy as sp
x,y,w,t,g,h,k,a,b,n=sp.symbols('x y w t g h k a b n', real=True)
out=[]
def q(i): return "math-m1-%02d"%i
def mcq(i,res,method):
    t_=[c for c,v in res.items() if v]
    ans=t_[0] if len(t_)==1 else ("none" if not t_ else "multiple")
    out.append(dict(qid=q(i),answer=ans,choice_results={c:bool(v) for c,v in res.items()},method=method))
def grid(i,vals,method):
    vals=list(vals)
    s=[str(v) for v in vals]
    out.append(dict(qid=q(i),answer=s[0] if len(s)==1 else ("none" if not s else "multiple"),choice_results=None,all_answers=s,method=method))
def mv(i,true,ch,method): mcq(i,{c:v==true for c,v in ch.items()},method)
L="ABCD"
def C(*v): return dict(zip(L,v))
eq=lambda p,r: sp.simplify(p-r)==0

tot=6*(w+4)+2*(w+4)
mcq(1,{c:eq(tot,e) for c,e in C(8*(w+8),12*(w+4),8*(w+4)**2,8*(w+4)).items()},"symbolic equivalence")

# inequality: compare truth set with "t > 3g" over a grid of counts
rels=C(lambda t,g:g>3*t, lambda t,g:t<3*g, lambda t,g:t>g+3, lambda t,g:t>3*g)
mcq(2,{c:all(f(T,G)==(T>G*3) for T in range(60) for G in range(60)) for c,f in rels.items()},"truth-set comparison over counts")

mcq(3,{c:3*(v+2)==36 for c,v in C(8,10,12,30).items()},"substitute into 3(n+2)=36")

p=sp.solve(84*h+k-1260,k)[0]
rate=p.subs(h,0)-p.subs(h,1)
mv(4,rate,C(1260,1176,84,15),"decrease in pages left per hour")

grid(5,[14*3**2],"14 sq yd times 9 sq ft per sq yd")

from sympy.calculus.util import continuous_domain
dom=sp.solveset(x-8>=0,x,sp.S.Reals)
mcq(6,{c:sp.solveset(r,x,sp.S.Reals)==dom for c,r in C(x>=8,x>8,x<=8,x>=-8).items()},"domain set equality")

mcq(7,{c:abs(v+3)==8 for c,v in C(11,8,-5,-11).items()},"substitution")

mv(8,F(60,30)+2,C(F(4),F(207,100),F(2),F(1,2)),"evaluate C(30)")

sol=sp.solve([3*x+2*y-26,3*x-y-5],[x,y],dict=True)
grid(9,[s[y] for s in sol],"solve system; y-coordinate")

# x-intercept count changes only when discriminant is 0 or 4 is a root of the quadratic
def cnt(kv): return len(set(sp.real_roots(sp.Poly((x-4)*(x**2+kv*x+25),x))))
crit=sorted(set(sp.solve(k**2-100,k)+sp.solve(16+4*k+25,k)))
good=[c for c in crit if cnt(c)==2]
samples=[crit[0]-1]+[(crit[j]+crit[j+1])/2 for j in range(len(crit)-1)]+[crit[-1]+1]
infinite=any(cnt(s)==2 for s in samples)
mcq(10,{'A':not infinite and len(good)==2,'B':not infinite and len(good)==3,'C':not infinite and len(good)==4,'D':infinite},"critical k values %s; count roots at each and between"%good)

grid(11,[F(15,6)*8],"scale factor DE/AB")

# chord half-width 8, radius 10, chord below center
d=[v for v in sp.solve(x**2+8**2-10**2,x) if v>0][0]
mv(12,10-d,C(4,6,8,16),"radius minus center-to-chord distance (figure)")

mcq(13,{c:(F('4.2')-F('0.5')<=v<=F('4.2')+F('0.5')) and (F('4.9')-F('0.4')<=v<=F('4.9')+F('0.4')) for c,v in C(F('4.2'),F('4.4'),F('4.6'),F('4.9')).items()},"value in both intervals")

mv(14,F(9+16,2)*6,C(150,96,75,54),"trapezoid area from figure")

num=sp.solve(14*x-35-91,x)[0]
mv(15,2*num-5,C(9,13,18,91),"solve then evaluate")

toks=[('st','sq')]*7+[('st','c')]*5+[('pl','sq')]*11+[('pl','c')]*9
pr=F(sum(1 for pa,s in toks if s=='sq' or pa=='st'),len(toks))
mv(16,pr,C(F(7,32),F(3,8),F(9,16),F(23,32)),"enumerate tokens")

grid(17,[15+36-sp.sqrt(15**2+36**2)],"legs minus hypotenuse (figure)")

grid(18,sp.solve(x/12-sp.Rational(5,2),x),"solve h(x)=2.5")

s=sp.solve([3*a+2*b-50,5*a+4*b-92],[a,b],dict=True)[0]
mv(19,s[a]+4*s[b],C(13,45,60,71),"solve price system")

line=lambda v:sp.Rational(-4,7)*v+13
grid(20,[line(9)+line(-9)],"evaluate line at 9 and -9")

depth=F(250)
for _ in range(3): depth-=depth*F(20,100)
grid(21,[depth],"three 20% decreases")

times=[r for r in sp.solve(t**2-6*t+20-(2*t+8),t) if 0<=r<=9]
assert len(times)==2
later=max(times)
mcq(22,{c:v==later**2-6*later+20 and v==2*later+8 for c,v in C(20,12,8,6).items()},"intersection, later time %s"%later)

print(json.dumps(out,indent=1))
