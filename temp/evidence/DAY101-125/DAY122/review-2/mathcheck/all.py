import json
from fractions import Fraction as F
from sympy import symbols, simplify, solve, Rational as R, linsolve, pi
out=[]
def mc(q,res,m):
    t=[k for k,v in res.items() if v]
    out.append(dict(qid=q,answer=t[0] if len(t)==1 else ("none" if not t else "multiple"),choice_results=res,method=m))
def gi(q,sols,m):
    out.append(dict(qid=q,answer=str(sols[0]) if len(sols)==1 else ("none" if not sols else "multiple"),choice_results=None,all_answers=[str(s) for s in sols],method=m))
r,h,x,y,c,m=symbols('r h x y c m',positive=True)
ex=(2*pi*r*h)/(pi*r**2*h)
mc("math-m1-12",{k:simplify(v-ex)==0 for k,v in dict(A=r/2,B=2/h,C=2*h/r,D=2/r).items()},"sympy simplification of ratio")
X,Y=symbols('X Y')
base=solve(6*X+9*Y-72,Y)[0]
mc("math-m1-14",{k:simplify(solve(e,Y)[0]-base)==0 for k,e in dict(A=2*X+3*Y-72,B=3*X+2*Y-24,C=2*X+3*Y-24,D=2*X+9*Y-24).items()},"compare solution sets y(x)")
C=symbols('C')
gi("math-m1-17",solve(R(5,2)*(C+4)-50,C),"solve 2.5(c+4)=50")
# endpoints read from the figure image
L=dict(A=((0,6),(8,2)),B=((0,0),(8,4)),C=((0,6),(4,14)),D=((0,6),(8,10)))
def ok(p):
    (a,b),(cc,d)=p
    s=F(d-b,cc-a)
    return all(b+s*(t-a)==6+F(t,2) for t in range(9))
mc("math-m2-06",{k:ok(v) for k,v in L.items()},"segment endpoints from figure vs d=6+t/2")
mc("math-m2-17",{k:F(45,100)*v-F(5,100)*v==120 for k,v in dict(A=48,B=240,C=300,D=2400).items()},"test 0.45m-0.05m=120")
print(json.dumps(out,indent=1))
