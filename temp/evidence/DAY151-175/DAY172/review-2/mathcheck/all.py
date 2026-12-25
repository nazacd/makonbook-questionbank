import json
from fractions import Fraction as F
import sympy as sp
R=[]
def mc(q,res,m):
    t=[k for k,v in res.items() if v]
    R.append({"qid":q,"answer":t[0] if len(t)==1 else ("multiple" if t else "none"),"choice_results":res,"method":m})
def grid(q,sols,m):
    R.append({"qid":q,"answer":str(sols[0]) if len(sols)==1 else ("multiple" if sols else "none"),"choice_results":None,"all_answers":[str(s) for s in sols],"method":m})
# m1-01: figure points (20,120),(80,480), line through origin
k=F(480-120,80-20); b=120-k*20
assert b==0 and k*100==600
inc={k*(d+35)+b-(k*d+b) for d in range(0,66)}
grid("math-m1-01",sorted(inc),"slope from figure points times 35, checked over all start depths")
# m1-02
mc("math-m1-02",{c:all((622+2*(t+v))-(622+2*t)==20 for t in range(1,60)) for c,v in zip("ABCD",[40,20,10,5])},"difference of D for thickness difference equals 20")
mc("math-m1-06",{c:90-v==20+v for c,v in zip("ABCD",[70,55,35,20])},"90-x=20+x")
T=lambda f:F(30-10,10)*(f-0)+10  # figure: (0,10),(10,30),(20,50)
assert T(20)==50
mc("math-m1-07",{c:2*T(10)-T(20)==v for c,v in zip("ABCD",[10,20,30,60])},"two 10-floor rides minus one 20-floor ride, read from figure")
n=sp.symbols('n'); base=30*n+45*n
ex={"A":3*(10*n+15*n),"B":5*(6*n+9*n),"C":30*(n+15*n),"D":15*(2*n+3*n)}
mc("math-m1-21",{c:sp.expand(e-base)!=0 for c,e in ex.items()},"true = expression not equivalent")
d=lambda m:80*m-30
mc("math-m2-05",{c:abs(d(8)-d(3))==v for c,v in zip("ABCD",[210,320,370,400])},"d(8)-d(3)")
r=sp.symbols('r',real=True)
grid("math-m2-22",[s for s in sp.solve(sp.Eq(2*sp.pi*r**2+2*sp.pi*r*5,48*sp.pi),r) if s>0],"positive root of surface area equation with h=5")
print(json.dumps(R))
