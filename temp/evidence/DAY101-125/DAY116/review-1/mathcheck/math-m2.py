import json, math, statistics
from fractions import Fraction as F
from sympy import symbols, Eq, solve, sqrt, Rational as R, pi, Poly, simplify, expand, nsimplify
x,k,y,r,p,q,m,c,n,a_,b_=symbols('x k y r p q m c n a b')
out=[]
def mcq(i,res,method):
    t=[l for l,v in res.items() if v]
    out.append({"qid":f"math-m2-{i:02d}","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def grid(i,vals,method):
    s=[str(v) for v in vals]
    out.append({"qid":f"math-m2-{i:02d}","answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})

# 1: line through (0,4),(3,0) read from figure
f=lambda t:4+F(0-4,3-0)*t
S=[F(i,12) for i in range(-600,601)]
mcq(1,{L:all((f(t)>0)==pr(t) for t in S) for L,pr in {"A":lambda t:t>4,"B":lambda t:t<4,"C":lambda t:t>3,"D":lambda t:t<3}.items()},"figure line through (0,4),(3,0); compare f(x)>0 with each set on a grid")
# 2
d=[4,7,9,12,16,21,30]; d.remove(max(d)); med=F(statistics.median([F(v) for v in d]))
mcq(2,{L:med==v for L,v in {"A":9,"B":F(21,2),"C":12,"D":14}.items()},"median after removing max")
# 3
co=Poly(expand((x+k)**2-(x**2+17*x+k**2)),x).coeffs()
assert len(co)==1
grid(3,solve(co[0],k),"match coefficients identically in x")
# 4
def left(cn):
    v=F(64)
    for _ in range(cn): v-=v/2
    return v
mcq(4,{L:all(g(t)==left(t) for t in range(0,12)) for L,g in {"A":lambda t:64*F(1,2)**t,"B":lambda t:32*F(1,2)**t,"C":lambda t:F(64*2**t),"D":lambda t:F(64-32*t)}.items()},"simulate repeated halving")
# 5
ok=lambda v:(v+6)**2-(v+3)**2==F(7,5)*((v+3)**2-v**2)
mcq(5,{L:ok(F(v)) for L,v in {"A":12,"B":9,"C":6,"D":F(9,2)}.items()},"annulus area ratio 7/5 tested per radius")
# 6
ang=math.degrees(math.asin((9.3-1.3)/16))
mcq(6,{L:round(ang)==v for L,v in {"A":60,"B":36,"C":30,"D":27}.items()},f"asin(8/16)={ang:.6f} deg")
# 7
a,b=sorted(solve(5*(2*x-7)**2-11-69,x))
mcq(7,{L:simplify(3*a+b-v)==0 for L,v in {"A":-18,"B":-2,"C":7,"D":10}.items()},f"roots {a},{b}")
# 8
def lin(g): return g(F(4))==5 and all(g(F(t+2))-g(F(t))==1 for t in range(-20,21))
mcq(8,{L:lin(g) for L,g in {"A":lambda t:2*t-3,"B":lambda t:t/2+5,"C":lambda t:t/2+F(3,2),"D":lambda t:t/2+3}.items()},"check f(4)=5 and +1 per +2")
# 9
grid(9,solve(150+95+x-360,x),"central angles sum to 360 (labels read from figure)")
# 10: greatest y with y<=-2*4+15
bound=-2*4+15
mcq(10,{L:(v<=bound and not any(F(t,10)>v and F(t,10)<=bound for t in range(-1000,1000))) for L,v in {"A":-8,"B":7,"C":15,"D":23}.items()},"feasible and maximal at x=4")
# 11
mcq(11,{L:83+96+112+v==360 for L,v in {"A":69,"B":84,"C":97,"D":249}.items()},"quadrilateral angle sum 360")
# 12
Rv=lambda t:t*(150-6*t); assert F(Rv(12),12)==78
mcq(12,{"A":Rv(12)==78,"B":False,"C":6*12==78,"D":150-6*12==78},"reasoned: R(x)=price*tickets so R(12)/12 = tickets sold 150-6(12)=78 at price $12; A false (revenue is 936), B treats 12 as tickets, C wrong (price +12 lowers tickets by 72)")
# 13
mcq(13,{L:(0<=t<=35 and 7-F(t,5)>=0 and (7-F(t,5))**2==4) for L,t in {"A":5,"B":15,"C":25,"D":35}.items()},"(7-0.2t)^2=4 on domain")
# 14
grid(14,[L for L in range(0,72) if 2*(75-4-L)+6*L==246],"exhaustive over long-form count among 71 completed")
# 15
mcq(15,{L:(mm*5+bb==3400 and mm*13+bb==5480) for L,(mm,bb) in {"A":(160,2600),"B":(160,3400),"C":(260,2100),"D":(260,3400)}.items()},"check both balances")
# 16
fx=(6*x**2+42)/(x**2+7)+sqrt(x)
sols=[s for s in solve(Eq(fx,15),x) if s>=0 and simplify(fx.subs(x,s)-15)==0]
grid(16,sols,"solve f(x)=15 on x>=0")
# 17
feas=lambda v:v<=45 and F(8,5)*v<=62
mcq(17,{L:(feas(v) and not any(feas(F(t,100)) and F(t,100)>v for t in range(0,10001))) for L,v in {"A":F(155,4),"B":F(45),"C":F(72),"D":F(496,5)}.items()},"max feasible volume under both limits")
# 18
grid(18,[R(3,10)*s for s in solve(R(15,100)*R(80,100)*n-42,n)],"solve for n then 30%")
# 19
eqs=Poly(expand(x**3+m*x+90-(x-5)*(x+p)*(x+q)),x).coeffs()
ss=solve(eqs,[m,p,q],dict=True)
grid(19,sorted({simplify(s[p]**2+s[q]**2) for s in ss}),"match coefficients; all solutions")
# 20
T=[(1,15),(4,30),(16,60)]
mcq(20,{L:all(simplify(g(R(w))-h)==0 for w,h in T) for L,g in {"A":lambda w:15*w,"B":lambda w:15*sqrt(w),"C":lambda w:5*w+10,"D":lambda w:15*w**2}.items()},"check all table rows")
# 21
legs=solve([a_+b_-(60-26),a_**2+b_**2-26**2],[a_,b_],dict=True)
areas={simplify(pi*13**2/2-s[a_]*s[b_]/2) for s in legs if s[a_]>0 and s[b_]>0}
assert len(areas)==1
ar=areas.pop()
mcq(21,{L:simplify(ar-v)==0 for L,v in {"A":R(169,2)*pi-240,"B":R(169,2)*pi-120,"C":169*pi-120,"D":338*pi-120}.items()},f"Thales right angle; legs from perimeter; shaded={ar}")
# 22
S=[F(i,4) for i in range(-400,401)]
holds=[t for t in S if 13-6*t==-6*t+4]
diff=simplify((13-6*x)-(-6*x+4))
none=diff.is_number and diff!=0
mcq(22,{"A":bool(none),"B":holds==[0],"C":holds==[F(3,4)],"D":diff==0},f"difference of sides is constant {diff}")
print(json.dumps(out,indent=1))
