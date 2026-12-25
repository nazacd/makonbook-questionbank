import json, math
from fractions import Fraction as Fr
import sympy as sp
out=[]
def grid(q,sols,method):
    s=[str(v) for v in sols]
    out.append(dict(qid=f"math-m1-{q:02d}",answer=s[0] if len(s)==1 else ("none" if not s else "multiple"),choice_results=None,all_answers=s,method=method))
def mcq(q,res,method):
    t=[k for k,v in res.items() if v]
    out.append(dict(qid=f"math-m1-{q:02d}",answer=t[0] if len(t)==1 else ("none" if not t else "multiple"),choice_results={k:bool(v) for k,v in res.items()},method=method))
def fmt(v):
    v=Fr(v); return v.numerator if v.denominator==1 else v
x,V,h,t,w=sp.symbols('x V h t w')

grid(1,sp.solve(6+sp.Rational(15,100)*x-sp.Rational(45,2),x),"solve 6+0.15x=22.50")
e=sp.Rational(9,10)*(sp.Rational(8,10)*V)
mcq(2,{k:sp.simplify(e-sp.Rational(c,100)*V)==0 for k,c in zip("ABCD",[72,70,30,28])},"symbolic equivalence")
grid(3,[3*12+14],"evaluate T(12)")
water=Fr(13,2)*14*1
mcq(4,{k:water==Fr(v) for k,v in zip("ABCD",["9.1","20.5","91","910"])},"1 L per mm per m^2: 6.5*14")
y=sp.symbols('y')
sols=sp.solve([y-3*x,4*x+y-91],[x,y],dict=True)
assert len(sols)==1
mcq(5,{k:sols[0][x]==v for k,v in zip("ABCD",[7,13,22,39])},"solve system")
k_=7*(-3)**2-4*(-3)-16
mcq(6,{c:k_==v for c,v in zip("ABCD",[-91,-67,35,59])},"evaluate p(-3)")
def remaining(hh): return 5400-18*max(0,60*hh-20)
hs=[Fr(1,3)+Fr(i,60) for i in range(0,301)]
assert hs[-1]==Fr(16,3)
ch={'A':lambda h:5760-1080*h,'B':lambda h:5400-1080*h,'C':lambda h:5040-1080*h,'D':lambda h:5760-18*h}
mcq(7,{c:all(f(a)==remaining(a) for a in hs) for c,f in ch.items()},"simulate scanner over every minute of domain")
g=sp.symbols('g')
grid(8,[fmt(Fr(str(s))) for s in sp.solve(g-sp.Rational(26,10)*15-47,g)],"solve g-2.6*15=47")
# read from figure: smooth arch peaking at (40,70)
pts={0:0,20:55,40:70,60:59,70:48,80:35,120:0}
mcq(9,{c:pts[v]==max(pts.values()) for c,v in zip("ABCD",[0,40,70,120])},"figure: maximum of curve at t=40 (70 km/h)")
# trail direction at 47 deg to horizontal parallel roads; interior angles on the right side
def ang(u,v): return math.degrees(math.acos((u[0]*v[0]+u[1]*v[1])/math.hypot(*u)/math.hypot(*v)))
a=math.radians(47); up=(math.cos(a),math.sin(a)); down=(-up[0],-up[1]); east=(1,0)
assert abs(ang(up,east)-47)<1e-9
upper=ang(down,east)
mcq(10,{c:abs(upper-v)<1e-9 for c,v in zip("ABCD",[43,47,94,133])},"coordinate model: co-interior angle = 133")
D=lambda t:45*Fr(88,100)**t
mcq(11,{'A':D(0)==45,'B':all(D(i)-D(i+1)==45 for i in range(5)),'C':sp.limit(45*sp.Rational(88,100)**t,t,sp.oo)==45,'D':D(45)==0},"test each statement against model")
rows=[n for n in range(1,200) if n*(n+6)==160]; assert rows==[10]
eqs={'A':lambda x:x*(x+6)-160,'B':lambda x:x*(x-6)-160,'C':lambda x:x*(6*x)-160,'D':lambda x:x+(x+6)-160}
mcq(12,{c:sp.expand(f(x)-(x*(x+6)-160))==0 for c,f in eqs.items()},"equation equals rows*(rows+6)=160")
mcq(13,{'A':False,'B':True,'C':False,'D':False},"reasoned: margin of error gives a plausible interval 39-45 for the population mean only")
area=4*(2*5)+2*2
mcq(14,{c:area==v for c,v in zip("ABCD",[20,40,44,48])},"4 lateral faces plus top")
n=max(n for n in range(1000) if 1200+350*n<=15000)
grid(15,[n],"exhaustive search on grams")
p=Fr(18,80)
mcq(16,{c:p==v for c,v in zip("ABCD",[Fr(3,20),Fr(9,40),Fr(2,7),Fr(3,5)])},"18/80 from table")
hyp=sp.sqrt(48**2+20**2)
mcq(17,{c:hyp==v for c,v in zip("ABCD",[28,34,52,68])},"figure legs 48,20; Pythagorean theorem")
# inscribed angle ACB=37 with C on major arc (as drawn): central AOB=74
th=math.radians(74); O=(0,0); A=(1,0); B=(math.cos(th),math.sin(th)); C=(math.cos(math.radians(220)),math.sin(math.radians(220)))
def at(P,Q,R): return ang((Q[0]-P[0],Q[1]-P[1]),(R[0]-P[0],R[1]-P[1]))
assert abs(at(C,A,B)-37)<1e-9
oab=at(A,O,B)
mcq(18,{c:abs(oab-v)<1e-9 for c,v in zip("ABCD",[106,74,53,37])},"coordinate model: central angle 74, isosceles OAB gives 53")
s=sp.symbols('s',positive=True)
grid(19,sp.solve((s+4)**2-196,s),"solve (s+4)^2=196, s>0")
L,k=sp.symbols('L k',positive=True)
r=sp.simplify((k/(sp.Rational(2,3)*L))/(k/L))
mcq(20,{c:r==v for c,v in zip("ABCD",[sp.Rational(4,9),sp.Rational(2,3),sp.Rational(4,3),sp.Rational(3,2)])},"ratio F(2L/3)/F(L)")
amt=sorted({340-15*n for n in range(0,23) if 340-15*n==40+10*n})
grid(21,amt,"search weeks for equal balances")
F=lambda n:25-Fr(6,10)*n
mcq(22,{'A':F(0)==Fr(6,10),'B':False,'C':1/(F(0)-F(1))==Fr(6,10),'D':all(F(i)-F(i+1)==Fr(6,10) for i in range(10))},"slope magnitude is flour per loaf; B reasoned: leftover is not fixed by the model at 0.6")
print(json.dumps(out,indent=1,default=str))
