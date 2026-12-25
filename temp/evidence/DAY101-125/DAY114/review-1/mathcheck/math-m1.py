import json
from fractions import Fraction as F
import sympy as sp
x,y,k,t,r,n,w=sp.symbols('x y k t r n w')
R=sp.Rational
out=[]
def mc(q,res,method):
    true=[c for c,v in res.items() if v]
    a=true[0] if len(true)==1 else ('multiple' if true else 'none')
    out.append({"qid":f"math-m1-{q:02d}","answer":a,"choice_results":res,"method":method})
def grid(q,vals,method):
    vals=sorted(set(vals))
    s=[str(v) for v in vals]
    a=s[0] if len(s)==1 else ('multiple' if s else 'none')
    out.append({"qid":f"math-m1-{q:02d}","answer":a,"choice_results":None,"all_answers":s,"method":method})
def val(d,target):
    return {c:bool(sp.simplify(v-target)==0) for c,v in d.items()}

# 1: line read from figure through (-3,0),(0,6)
m=6; kk=R(6-0,0-(-3))
mc(1,{c:kk*v+m==0 for c,v in zip('ABCD',[-6,-3,3,6])},"line from figure through (-3,0),(0,6); test kx+m=0")
# 2
S=(7*x**2*y-9*x*y**2)+(4*x**2*y+x*y**2)
mc(2,{c:sp.expand(S-e)==0 for c,e in zip('ABCD',[11*x**2*y-8*x*y**2,11*x**2*y-9*x*y**2,11*x**4*y**2-8*x**2*y**4,3*x**3*y**3])},"symbolic sum compared with each choice")
# 3: margins of 1 in on all four sides of 10 by 8
grid(3,[(10-1-1)*(8-1-1)],"inner rectangle (10-2)(8-2) from figure")
# 4
mc(4,val(dict(zip('ABCD',[3*x,x**2,6*x**2,x**3])),sp.integrate(1,(sp.Symbol('a'),0,x),(sp.Symbol('b'),0,x),(sp.Symbol('c'),0,x))),"cube volume by integration")
# 5
e=F(3,200)*5000
mc(5,{c:v==e for c,v in zip('ABCD',[75,25,15,3])},"proportion 3/200*5000")
# 6
def tri(K): 
    M=2*K; L=90
    return K+L+M==180
mc(6,{c:tri(v) for c,v in zip('ABCD',[F(60),F(45),F(30),F(45,2)])},"angle sum with L=90, M=2K")
# 7
new=(3*n+80)+10
mc(7,val(dict(zip('ABCD',[13*n+80,3*n+90,3*n+800,13*n+90])),new),"base 80 plus 10, rate unchanged")
# 8
def cond(c):
    roots=sp.Poly((x**2-6*x+c)-(-2*x+1),x).real_roots()
    return len(set(roots))==2 and all(rt>0 for rt in roots)
samples=[F(i,4) for i in range(-80,81)]
truth=[cond(R(s.numerator,s.denominator)) for s in samples]
preds=[lambda c:c<5,lambda c:0<c<5,lambda c:1<c<5,lambda c:1<c<9]
mc(8,{ch:all(p(s)==tv for s,tv in zip(samples,truth)) for ch,p in zip('ABCD',preds)},"exact roots on grid of c in [-20,20] step 1/4 vs each inequality")
# 9
data=[0]*5+[1]*8+[2]*4+[3]*3
assert len(data)==20
mean=F(sum(data),len(data))
mc(9,{c:v==mean for c,v in zip('ABCD',[F(1),F(5,4),F(3,2),F(25,4)])},"weighted mean")
# 10
def amt(rv): return 18+sum(12 for _ in range(rv))
fs=[lambda r:12*r+18,lambda r:18*r+12,lambda r:12*r-18,lambda r:30*r]
mc(10,{c:all(f(i)==amt(i) for i in range(0,50)) for c,f in zip('ABCD',fs)},"simulate tank amount")
# 11
L=15/sp.sin(sp.pi/3)
mc(11,val(dict(zip('ABCD',[R(15,2),5*sp.sqrt(3),15*sp.sqrt(3)/2,10*sp.sqrt(3)])),L),"15 is opposite the 60 deg angle: 15/sin60")
# 12
grid(12,[F(31-22,6)],"(31-22)/6")
# 13
rad=sp.solve(2*sp.pi*(r+x)-2*sp.pi*r-18*sp.pi,x)[0]
mc(13,val(dict(zip('ABCD',[sp.Integer(9),sp.Integer(18),9*sp.pi,18*sp.pi])),rad),"delta r = 18pi/(2pi)")
# 14
eqs=[-R(2,5)*x,R(5,2)*x,-R(5,2)*x,x+21]
mc(14,{c:e.subs(x,0)==0 and e.subs(x,-6)==15 for c,e in zip('ABCD',eqs)},"check both points")
# 15
pts=[F(i,2) for i in range(-60,61)]
ps=[lambda v:v<=-12,lambda v:v<=12,lambda v:v>=-12,lambda v:v>=12]
mc(15,{c:all(p(v)==(-7*v<=84) for v in pts) for c,p in zip('ABCD',ps)},"compare solution sets on grid including boundaries")
# 16
grid(16,sp.solve(4*(3*4+k)-76,k),"solve p(4)=76")
# 17
def hall(b):
    s=318-b
    return s-b==46
mc(17,{c:hall(v) for c,v in zip('ABCD',[113,136,159,182])},"balcony+stalls=318, stalls-balcony=46")
# 18
xv=sp.solve(5*x-8-27,x)[0]
mc(18,{c:6*xv-v==2*v+15 for c,v in zip('ABCD',[7,9,19,27])},"x from first equation, substitute")
# 19
kp=sp.symbols('kp',positive=True)
ks=sp.solve(sp.discriminant(4*x**2-kp*x+81,x),kp)
assert all(len(set(sp.real_roots(4*x**2-v*x+81)))==1 for v in ks)
grid(19,ks,"discriminant zero, k>0")
# 20
mass=F(2000)
for _ in range(3): mass-=mass/10
grid(20,[mass],"iterate 10% decrease 3 times")
# 21
H=lambda v:F(72,v+3)
mc(21,{c:H(v)==H(0)/2 for c,v in zip('ABCD',[141,12,6,3])},"H(w)=H(0)/2")
# 22
mc(22,{"A":False,"B":False,"C":False,"D":True},"reasoned: random assignment supports causation; volunteers not a random sample, so no generalization to all adults")
print(json.dumps(out,indent=1,default=str))
