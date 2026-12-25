import json
from fractions import Fraction as F
from statistics import median
import sympy as sp
out=[]
def mcq(n,res,method):
    t=[k for k,v in res.items() if v]
    out.append({"qid":f"math-m2-{n:02d}","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def grid(n,sols,method):
    s=[str(x) for x in sols]
    out.append({"qid":f"math-m2-{n:02d}","answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
def test(n,ch,pred,method):
    mcq(n,{k:bool(pred(v)) for k,v in ch.items()},method)
L="ABCD"
def C(*v): return dict(zip(L,v))
x,t=sp.symbols('x t')

d=[45,8,14,3,10]
test(1,C(2,6,10,16),lambda v:F(sum(d),len(d))-median(d)==v,"mean minus median exactly")
# graph read: (0,80),(6,40),(12,20),(18,10),(24,5) -> m=80*2^(-t/6)
m=lambda v:80*sp.Pow(2,-sp.Rational(v,6))
test(2,C(40,12,6,2),lambda v:sp.simplify(m(v)-sp.Integer(80)/2)==0,"graph read: initial 80 g, curve 80*2^(-t/6); test mass==40")
test(3,C(52,92,115,460),lambda v:F(v,10)==F(46,4),"direct proportion")
def done4(T):
    A=F(min(T,4),20); 
    if T>4: A+=(T-4)*F(3,4)*(F(1,20)+F(1,12))
    return A
test(4,C(6,8,10,12),lambda v:done4(F(v))==1,"work fraction equals 1 (monotone)")
sols=[]
for N in range(1,20001):
    s1=N*F(85,100); died=s1*F(40,100); alive=s1-died
    if alive*F(120,100)==1530 and s1.denominator==1 and died.denominator==1: sols.append(died)
grid(5,sols,"search over original counts")
sol=sp.solve([sp.Symbol('y')-7*x+3,sp.Symbol('y')-7*x-11],[x,sp.Symbol('y')],dict=True)
cnt=len(sol)
e1,e2=7*x-3,7*x+11
same=sp.expand(e1-e2)==0
par=sp.diff(e1,x)==sp.diff(e2,x) and not same
mcq(6,{"A":cnt==0 and par and not same,"B":cnt==1,"C":cnt==2,"D":same},"sympy: system has no solutions, equal slopes, different intercepts")
test(7,C(-4,4,9,14),lambda v:-7*(v-5)==-63,"substitute")
a,b=sp.symbols('a b',positive=True)
empt=[]
for s in sp.solve([a**2-81,(a-5*b)**2-36],[a,b],dict=True):
    T=s[a]/s[b]
    if s[a]>0 and s[b]>0 and T>5: empt.append(T)
assert len(empt)==1
test(8,C(9,10,15,27),lambda v:v==empt[0],"solve a,b>0 with table times before empty; t=a/b")
h=sp.Symbol('h')
grid(9,[r+23 for r in sp.solve(h**2+(h+23)**2-37**2,h) if r>0],"Pythagorean theorem, positive height")
def p10(lst): return all(q<=3*p-2 for p,q in lst)
test(10,C([(1,1),(2,0),(4,10)],[(1,1),(2,5),(4,9)],[(0,-1),(2,4),(3,5)],[(1,0),(3,6),(5,14)]),p10,"test all pairs")
H=sp.Symbol('H')
# ray from flame (0,0) through card top (18,9) to wall x=18+32
grid(11,[sp.Rational(9,18)*(18+32)],"similar triangles: flame at card bottom level, wall at 50 cm")
X=sp.Symbol('X',positive=True)
rate=1/X+1/(2*X)
test(12,C(1/(3*X),2/(3*X),3/(2*X),2*X/3),lambda v:sp.simplify(v-rate)==0,"sum of rates")
test(13,C(64,16,6,3),lambda v:1280*2**v==20*8**v,"substitute")
s,i=sp.symbols('s i')
sl=sp.solve([i+s*3-22,i+s*7-16],[s,i])
fun=sl[i]+sl[s]*t
test(14,C(22-sp.Rational(3,2)*t,sp.Rational(53,2)-sp.Rational(3,2)*t,sp.Rational(35,2)-sp.Rational(3,2)*t,40-6*t),lambda v:sp.expand(v-fun)==0,"linear fit with t=3 and t=7")
test(15,C(3*x-42,3*x+5,4*x-5,3*x-5),lambda v:sp.expand((2*x+7)*v-(6*x**2+11*x-35))==0,"expand product")
r=sp.Symbol('r',positive=True)
R=sp.solve(sp.Rational(4,3)*sp.pi*r**3-2304*sp.pi,r)[0]
test(16,C(36*sp.pi,144*sp.pi,288*sp.pi,576*sp.pi),lambda v:sp.simplify(4*sp.pi*(R/2)**2-v)==0,"radius from volume, halve, surface area")
slope=sp.solve(5*x+8*sp.Symbol('y')-56,sp.Symbol('y'))[0].coeff(x)
test(17,C(sp.Rational(-5,8),sp.Rational(5,8),sp.Rational(8,5),7),lambda v:v==slope,"solve for y")
base=sp.real_roots(x**3-sp.Rational(1215,45))
grid(18,[sp.Rational(45)/bb**2 for bb in base if bb>0],"b^3=27, a=45/b^2")
g=sp.Symbol('g')
charge=15+sp.Rational(1,4)*(16*g*sp.Rational(85,100)-8)
test(19,C(sp.Rational(34,10)*g+7,sp.Rational(34,10)*g+13,sp.Rational(34,10)*g+sp.Rational(133,10),4*g+13),lambda v:sp.expand(v-charge)==0,"model charge symbolically")
test(20,C(4*sp.pi/9,2*sp.pi/9,sp.pi/9,sp.Rational(2,9)),lambda v:sp.simplify(v*15**2/2-50*sp.pi)==0,"sector area r^2*theta/2")
grid(21,[r_ for r_ in sp.solve(-5*t**2+sp.Rational(5,2)*t+sp.Rational(15,2),t) if r_>0],"positive root of h(t)=0")
# figure: 9 wide, 6 tall, 4x3 notch, 14 long
grid(22,[(9*6-4*3)*14],"figure: (9*6-4*3)*14")
print(json.dumps(out,indent=1))
