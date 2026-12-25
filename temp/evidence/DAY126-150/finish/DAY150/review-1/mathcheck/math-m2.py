import json, itertools
from fractions import Fraction as F
import sympy as sp

out=[]
def mcq(q,res,method):
    t=[k for k,v in res.items() if v]
    ans=t[0] if len(t)==1 else ("none" if not t else "multiple")
    out.append({"qid":"math-m2-%02d"%q,"answer":ans,"choice_results":res,"method":method})
def grid(q,vals,method):
    vals=[str(v) for v in vals]
    ans=vals[0] if len(vals)==1 else ("none" if not vals else "multiple")
    out.append({"qid":"math-m2-%02d"%q,"answer":ans,"choice_results":None,"all_answers":vals,"method":method})

# 1: solve dimensions from face areas
l,w,h=sp.symbols('l w h',positive=True)
d=sp.solve([l*w-40,l*h-24,w*h-15],[l,w,h],dict=True)[0]
S=2*(d[l]*d[w]+d[l]*d[h]+d[w]*d[h])
mcq(1,{k:S==v for k,v in {"A":2*(40+24+15),"B":40+24+15,"C":2*40+24+15,"D":40*24*15}.items()},"solve dimensions from face areas, compare surface area")

folk=[f for j in range(121) for f in [120-j] if 5*j==3*f]
mcq(2,{k:v in folk for k,v in {"A":15,"B":24,"C":45,"D":75}.items()},"search j+f=120 with j:f=3:5")

grid(3,[48*(7-2)],"evaluate d(7)")

x=sp.symbols('x')
grid(4,[sp.rem((x-4)*(x+7)+13,x-4,x)],"sympy polynomial remainder")

sl={'p':F(-5),'r':F(1,5),'s':F(-1,5)}
perp=[n for n,m in sl.items() if m*5==-1]
mcq(5,{"A":'p' in perp,"B":'r' in perp,"C":'s' in perp,"D":not perp},"slope product -1 with q")

# 6: figure shows angle A=32, angle B=100; CED vertical to AEB
ang=180-32-100
mcq(6,{k:v==ang for k,v in {"A":48,"B":68,"C":100,"D":132}.items()},"triangle angle sum then vertical angles (values read from figure)")

m=F(1-3,100-0)
mcq(7,{k:v==m for k,v in {"A":F(-50),"B":F(-1,50),"C":F(1,50),"D":F(3)}.items()},"slope from two points")

moe=6*sp.sqrt(F(150,600))
mcq(8,{k:v==moe for k,v in {"A":3,"B":6,"C":12,"D":24}.items()},"margin of error proportional to 1/sqrt(n)")

diff=13*8-7*8
mcq(9,{k:v==diff for k,v in {"A":6,"B":14,"C":20,"D":48}.items()},"scale both dimensions and subtract")

X=sp.symbols('X')
base=45+12*X-141
models={"A":12+45*X-141,"B":12*X-45-141,"C":45+12*X-141,"D":(45+12)*X-141}
mcq(10,{k:sp.expand(v-base)==0 for k,v in models.items()},"compare each situation's cost equation with 45+12x=141")

# 11: 24 scores with min 42, max 87; scan new score
vals=[F(n,4) for n in range(-800,1600) if max(87,F(n,4))-min(42,F(n,4))==58]
grid(11,[min(vals)],"scan new score with range 58, take least (solutions %s)"%", ".join(map(str,vals)))

f=lambda t:6-abs(t+9)
def has(g,rhs):
    t=sp.symbols('t',real=True)
    # f(t)+g == rhs on both branches of |t+9|
    sols=[]
    for s in (1,-1):
        for r in sp.solve(6-s*(t+9)+g-rhs,t):
            if f(r)+g==rhs: sols.append(r)
    return bool(sols)
mcq(12,{k:not has(*v) for k,v in {"A":(2,8),"B":(-2,5),"C":(9,9),"D":(9,1)}.items()},"solve both absolute value branches; true = no solution")

a=sp.symbols('a')
av=sp.solve(a*(25-30)**2+90-40,a)[0]
y33=av*9+90
mcq(13,{k:v==y33 for k,v in {"A":40,"B":60,"C":72,"D":81}.items()},"vertex form through (25,40) read from figure, evaluate at 33")

T=range(0,12)
Atrue=lambda t:250+F(310-250,4)*t
Btrue=lambda t:250*F(106,100)**t
opts={"A":(lambda t:250*F(106,100)**t,lambda t:250+15*t),"B":(lambda t:250+15*t,lambda t:250*F(106,100)**t),
      "C":(lambda t:250+60*t,lambda t:250*F(106,100)**t),"D":(lambda t:250+15*t,lambda t:250*F(6,100)**t)}
mcq(14,{k:all(p(t)==Atrue(t) and q(t)==Btrue(t) for t in T) for k,(p,q) in opts.items()},"compare function values for t=0..11")

mcq(15,{k:(F(3,4)*v*F(2,5)==90) for k,v in {"A":120,"B":200,"C":225,"D":300}.items()},"40% of 75% of total equals 90")

mm,b,H=sp.symbols('m b H',positive=True)
new=sp.Poly(mm*(60*H)+b,H)
ns,ni=new.coeff_monomial(H),new.coeff_monomial(1)
cl={"A":(mm/60,b),"B":(60*mm,b),"C":(60*mm,60*b),"D":(mm,60*b)}
mcq(16,{k:sp.simplify(ns-s)==0 and sp.simplify(ni-i)==0 for k,(s,i) in cl.items()},"substitute x=60h")

W=sp.symbols('W',positive=True)
Ls=[110-2*r for r in sp.solve(W*(110-2*W)-1400,W) if 0<r<55 and 110-2*r>2*r]
grid(17,Ls,"solve W(110-2W)=1400 with L>2W")

def area(k):
    xs=sp.symbols('xs')
    xi=sp.solve(F(3,2)*xs+2-(k*xs+11),xs)[0]
    return sp.Rational(1,2)*abs(11-2)*abs(xi)
mcq(18,{k:(v<0 and area(v)==18) for k,v in {"A":sp.Rational(-21,4),"B":sp.Integer(-3),"C":sp.Rational(-9,4),"D":sp.Rational(-3,4)}.items()},"area of triangle for each k")

# 19: boundary lines read from figure: y=10x and y=5x
tables={"A":[(5,1),(8,1),(10,2)],"B":[(1,15),(3,20),(5,35)],"C":[(2,10),(3,25),(4,40)],"D":[(2,15),(4,30),(6,25)]}
mcq(19,{k:all(5*p<=q<=10*p for p,q in v) for k,v in tables.items()},"test each pair against 5x<=y<=10x (from figure)")

hh,kk=sp.symbols('h k',real=True)
sols=sp.solve([(-5-hh)**2+kk**2-289,(11-hh)**2+kk**2-289],[hh,kk],dict=True)
grid(20,[s[kk] for s in sols if s[kk]>0],"solve circle equations, center above x-axis")

def tb_ok(expr):
    for k in [F(5,4),F(3,2),2,3,7]:
        k=sp.Rational(k)
        A=sp.acos(1/k)  # tan A = k sin A with acute A
        assert abs(sp.N(sp.tan(A)-k*sp.sin(A),40))<1e-30
        if abs(sp.N(expr(k)-sp.tan(sp.pi/2-A),40))>1e-30: return False
    return True
mcq(21,{n:tb_ok(e) for n,e in {"A":lambda k:1/k,"B":lambda k:1/sp.sqrt(k*k-1),"C":lambda k:sp.sqrt(k*k-1)/k,"D":lambda k:sp.sqrt(k*k-1)}.items()},"cos A=1/k, test tan B numerically for several k")

aa,bb=sp.symbols('aa bb')
s=sp.solve([(t+aa)-(bb-t)**2 for t in (5,12)],[aa,bb],dict=True)
assert len(s)==1
A_,B_=s[0][aa],s[0][bb]
mcq(22,{k:bool(v+A_>=0 and sp.sqrt(v+A_)==B_-v) for k,v in {"A":5,"B":8,"C":12,"D":17}.items()},"solve a,b from roots 5 and 12, test original equation")

print(json.dumps(out,indent=1))
