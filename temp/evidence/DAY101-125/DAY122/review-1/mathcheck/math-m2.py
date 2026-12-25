import json
from fractions import Fraction as F
import sympy as sp
x,v,h,t,d,y=sp.symbols('x v h t d y',real=True)
out=[]
def mc(q,res,method):
    ok=[k for k,r in res.items() if r]
    out.append({"qid":f"math-m2-{q:02d}","answer":ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),"choice_results":res,"method":method})
def gi(q,vals,method):
    vals=sorted(set(vals))
    out.append({"qid":f"math-m2-{q:02d}","answer":str(vals[0]) if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":[str(a) for a in vals],"method":method})
def T(c,f): return {k:bool(f(val)) for k,val in c.items()}
L="ABCD"
def ch(*a): return dict(zip(L,a))

mc(1,T(ch(8,11,18,24),lambda n:F(n,12)==F(2,3)),"bags/area = 2/3")
# 2: battery as function of t (seconds) is 100 - 3t/60; altitude 6t+30
B=[100-(h-30)/2,100-h/120,100-(h-30)/120,100-3*(h-30)/10]
mc(2,T(ch(*B),lambda e:sp.simplify(e.subs(h,6*t+30)-(100-sp.Rational(3,60)*t))==0),"B(6t+30) == 100-3t/60")
P=[x**2-5*x-36,-x**2-5*x-36,-x**2-5*x+36,-x**2+5*x+36]
mc(3,T(ch(*P),lambda p:sp.expand(p+(x-9)*(x+4))==0),"p+(x-9)(x+4) identically 0")
mc(4,T(ch(38,114,142,156),lambda f:F(f,3)+14==52),"f/3+14=52")
mc(5,T(ch(30,60,225,450),lambda a:a==2*15**2),"d(15)")
# 6: figure line (0,150)-(10,50)
depth=lambda n:150+F(50-150,10)*n
mc(6,T(ch(2,5,7,8),lambda n:depth(n)==70),"line from figure, depth(n)=70")
xs=sp.symbols('xs',nonnegative=True)
gi(7,sp.solve(sp.Eq(7*sp.sqrt(xs),84),xs),"solve 7sqrt(x)=84")
# 8: sheet = W + 2*k*depth
W,k=sp.symbols('W k')
s=sp.solve([W+2*k*2-63,W+2*k*5-78],[W,k],dict=True)[0]
mc(8,T(ch(53,58,59,63),lambda a:a==s[W]),"W+2kd = sheet width")
pts=[(F(i,2),F(j,2)) for i in range(-30,31) for j in range(-90,91)]
I=[lambda a,b:b<4*a-9,lambda a,b:b>4*a-9,lambda a,b:b<4*a+9,lambda a,b:b<4*a-18]
mc(9,T(ch(*I),lambda f:all(f(a,b)==(8*a-2*b>18) for a,b in pts)),"same solution set on grid incl. boundary")
# 10: angles Q=x, R=x+26, P=90
xv=sp.solve(90+x+x+26-180,x)[0]
mc(10,T(ch(32,58,77,103),lambda a:a==xv+26),"angle sum, labels from figure")
# 11: integer search consistent with data; A max 31 range 17, B min 19 range 22
rng=set()
a=[31-17,31]; b=[19,19+22]
rng.add(max(a+b)-min(a+b))
mc(11,T(ch(17,F(39,2),22,27),lambda r:{r}==rng),"extremes of both groups combined")
dd,hh=sp.symbols('dd hh',positive=True)
sols=sp.solve([dd**2+hh**2-900,dd-hh-12],[dd,hh],dict=True)
gi(12,[sp.expand((s_[dd]+s_[hh])**2) for s_ in sols],"Pythagorean with d=h+12, positive solutions")
S=[lambda y:6400*0.97**(12*y),lambda y:6400*0.97**(y/12),lambda y:6400*0.9975**(12*y),lambda y:6400*0.64**y]
mc(13,T(ch(*S),lambda f:all(abs(f(m/12)-6400*0.97**m)<1e-7 for m in range(0,61))),"matches monthly 3% decay for 60 months")
E=[3*x*(3*x-14)-49,3*x*(3*x-14)+49,3*x*(3*x-7)+49,(3*x-7)*(3*x+7)]
mc(14,T(ch(*E),lambda e:len(set(sp.real_roots(sp.Poly(e,x))))==1),"count distinct real roots")
m,c=sp.symbols('m c')
s=sp.solve([5*m+2*c-188,3*m+4*c-264],[m,c],dict=True)[0]
mc(15,T(ch(210,242,264,296),lambda a:a==(3+2)*s[m]+(4-1)*s[c]),"solve seats, 5 minibuses + 3 coaches")
tub=sp.pi*15**2*24; cone=sp.pi*5**2*18/3
gi(16,[sp.simplify(tub/cone)],"cylinder volume / cone volume")
mc(17,T(ch(F(252,100),F(36,5),12,30),lambda w:F(35,100)*18/(18+w)==F(21,100)),"dye fraction after adding w")
gi(18,[(2*4+5)*(4**2-7)],"f(4)*g(4)")
tab={'A':(17,13),'B':(41,9),'C':(12,28)}
items=[(g,p) for g,(p_,f_) in tab.items() for p in [1]*p_+[0]*f_]
sub=[p for g,p in items if g!='C']
gi(19,[F(sum(sub),len(sub))],"pass among groups A and B")
th=sp.symbols('th')
gi(20,sp.solve(sp.Rational(84,360)*2*sp.pi*15-th/360*2*sp.pi*35,th),"equal arc lengths")
g=lambda n:85-5*n
assert g(3)==70 and g(9)==40
mc(21,T(ch(5,6,30,40),lambda a:a==g(3)-g(9)),"figure points (3,70),(9,40)")
p=sp.symbols('p',positive=True)
r=sp.sqrt(sp.Rational(175,63))
gi(22,[sp.nsimplify(sp.simplify(r*q)) for q in sp.solve(r*p-p-26,p)],"perimeter ratio = sqrt(area ratio)")
print(json.dumps(out,default=str,indent=1))
