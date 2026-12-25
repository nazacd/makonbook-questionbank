import json, math
from fractions import Fraction as F
import sympy as sp

x,y,t,n,c,w,m,f = sp.symbols('x y t n c w m f')
R = []
def num(v):
    v = sp.nsimplify(v)
    return str(v)
def mcq(q, res, method):
    true = [k for k,v in res.items() if v]
    ans = true[0] if len(true)==1 else ('none' if not true else 'multiple')
    R.append({"qid":f"math-m1-{q:02d}","answer":ans,"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def grid(q, vals, method):
    vals = [num(v) for v in vals]
    ans = vals[0] if len(vals)==1 else ('none' if not vals else 'multiple')
    R.append({"qid":f"math-m1-{q:02d}","answer":ans,"choice_results":None,"all_answers":vals,"method":method})

# 1: curve read from figure: (0,24), vertex (5,4), ends (8,11.2) -> parabola
curve = 4 + F(4,5)*(t-5)**2
assert curve.subs(t,0)==24 and curve.subs(t,8)==F(56,5)
def inc(a,b):
    pts=[F(a)+F(b-a)*F(i,1000) for i in range(1001)]
    v=[curve.subs(t,p) for p in pts]
    return all(q>p for p,q in zip(v,v[1:]))
mcq(1,{k:inc(*iv) for k,iv in {"A":(5,8),"B":(0,5),"C":(2,7),"D":(4,8)}.items()},"parabola read from figure; strict increase sampled on each interval")

# 2: isosceles RS=RT, angle S = angle T
T = sp.solve(46+2*x-180,x)[0]
mcq(2,{k:v==T for k,v in zip("ABCD",[46,67,88,134])},"base angles equal; angle sum 180")

# 3
mcq(3,{k:9*v-14==49 for k,v in zip("ABCD",[sp.Rational(35,9),sp.Rational(49,9),7,63])},"substitute each choice into f(k)=49")

# 4
g = 3*(x-8)**2-19
mn = sp.calculus.util.minimum(g,x,sp.S.Reals)
mcq(4,{k:v==mn for k,v in zip("ABCD",[-19,-8,8,19])},"exact minimum over reals")

# 5
C = sp.Rational(5,4)*f+9
mcq(5,{"A": C.coeff(f)==9, "B": C.subs(f,0)==9, "C": C.subs(f,1)==9, "D": False},"reasoned: 9 is C at f=0; D is not given by the model")

# 6: points read from figure
L1=[(0,-2),(2,1),(4,4)]; L2=[(0,3),(2,1),(3,0)]
def on(eq,pts): return all(eq.subs({x:a,y:b})==0 for a,b in pts)
systems={"A":[2*x-3*y-1,x+y-3],"B":[3*x+2*y-8,x-y-1],"C":[3*x-2*y-4,x+y-3],"D":[3*x-2*y+6,x+y+2]}
mcq(6,{k:(on(a,L1) and on(b,L2)) or (on(b,L1) and on(a,L2)) for k,(a,b) in systems.items()},"figure points tested in each equation")

# 7
S=range(1,26); odd=[i for i in S if i%2]
p=F(sum(1 for i in odd if i%3==0),len(odd))
assert len(odd)==13 and sum(1 for i in S if i%3==0)==8
mcq(7,{k:v==p for k,v in zip("ABCD",[F(4,8),F(8,25),F(4,13),F(4,25)])},"enumerate integers 1..25")

# 8: points read from figure
M1=[(-2,3),(0,1),(1,0)]; M2=[(-4,2),(-2,3),(0,4)]
def line(pts):
    (a,b),(cc,d)=pts[0],pts[-1]
    e=(d-b)*(x-a)-(cc-a)*(y-b); assert on(e,pts); return e
e1,e2=line(M1),line(M2)
mcq(8,{k:e1.subs({x:a,y:b})==0 and e2.subs({x:a,y:b})==0 for k,(a,b) in zip("ABCD",[(0,1),(0,4),(3,-2),(-2,3)])},"lines from figure points; test each pair")

# 9
area=(w+4)*(w+6)
mcq(9,{k:sp.expand(v-area)==0 for k,v in zip("ABCD",[w**2+24,w**2+10*w+24,w**2+24*w+10,w**2+10*w+10])},"expand (w+4)(w+6)")

# 10
sol=sp.solve(24+14*n-94,n)
eqs=[24*n+14-94,14*(24+n)-94,14*n-24-94,14*n+24-94]
def same(e):
    r=sp.expand(e)/sp.expand(24+14*n-94)
    return sp.simplify(r).is_number
mcq(10,{k:same(e) for k,e in zip("ABCD",eqs)},"equation equivalent to 24+14n=94")

# 11: tangent: discriminant zero
grid(11, sp.solve(sp.discriminant(2*x**2-12*x+c-5,x),c), "discriminant of 2x^2-12x+c-5 is zero")

# 12
j=lambda k:350+45*k
funcs=[45*m+350,350*m+45,350-45*m,395*m]
mcq(12,{k:all(e.subs(m,i)==j(i) for i in range(0,13)) for k,e in zip("ABCD",funcs)},"compare with simulated balance")

# 13
mcq(13,{"A":1/math.sqrt(160)<1/math.sqrt(40),"B":False,"C":False,"D":False},"reasoned: margin of error ~ s/sqrt(n), so larger random sample gives smaller margin; sampling does not change true mean")

# 14
grid(14, sp.solve((18*t+x-540).subs(x,0),t), "set V=0")

# 15: C(x)=5p+q(x-5) for x>=5
p_,q_=sp.symbols('p q')
s=sp.solve([5*p_+q_*(x0-5)-(9*x0+10) for x0 in (5,6,20)],[p_,q_],dict=True)[0]
assert s[q_]<s[p_]
mcq(15,{k:v==s[p_] for k,v in zip("ABCD",[2,9,10,11])},"match 5p+q(x-5)=9x+10")

# 16
grid(16,[sp.Rational(200*6+300*11,500)],"total oil mass over total mass, percent")

# 17
mcq(17,{k:7*(v-3)==4*v+15 for k,v in zip("ABCD",[36,12,6,-2])},"substitute each choice")

# 18
frac=(sp.Rational(2,5)*x+sp.Rational(1,4)*(x+80))/(2*x+80)
ch=[13*x/(40*x+1600),(13*x+400)/(20*x+1600),(13*x+1600)/(40*x+1600),(13*x+400)/(40*x+1600)]
mcq(18,{k:sp.simplify(e-frac)==0 for k,e in zip("ABCD",ch)},"total yes over total surveyed")

# 19: farthest pair of corners
import itertools
V=list(itertools.product((0,16),(0,12),(0,15)))
d2=max(sum((a-b)**2 for a,b in zip(u,v)) for u in V if u[2]==0 for v in V if v[2]==15)
grid(19,[sp.sqrt(d2)],"space diagonal")

# 20
r=sp.solve(2*sp.pi*x-14*sp.pi,x)[0]
mcq(20,{k:sp.simplify(v-sp.pi*r**2)==0 for k,v in zip("ABCD",[14*sp.pi,28*sp.pi,49*sp.pi,196*sp.pi])},"r from circumference, area pi r^2")

# 21
fx=lambda a:2*a**2-9*a+4
grid(21,[fx(2+3)-fx(2)],"g(2)-f(2)=f(5)-f(2)")

# 22
iv=sp.solveset(-sp.Rational(1,2)*(t-6)**2+30>=22,t,sp.Interval(0,12))
grid(22,[iv.measure],"length of solution set on [0,12]")

print(json.dumps(R,indent=1))
