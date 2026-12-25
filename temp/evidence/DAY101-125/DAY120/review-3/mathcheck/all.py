import json
from fractions import Fraction as F
import sympy as sp
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    return dict(qid=q,answer=t[0] if len(t)==1 else ("none" if not t else "multiple"),choice_results=res,method=m)
def grid(q,sols,m):
    return dict(qid=q,answer=str(sols[0]) if len(sols)==1 else ("none" if not sols else "multiple"),choice_results=None,all_answers=[str(s) for s in sols],method=m)
out=[]
d=dict(A=(16,55),B=(20,70),C=(25,83),D=(22,79))
out.append(mcq("math-m1-09",{k:y>3*x+10 for k,(x,y) in d.items()},"actual > 3x+10"))
truth={(x,y) for x in range(0,61) for y in range(0,61) if 10+6*x+9*y==64}
ch=dict(A=(9,6,54),B=(9,6,64),C=(6,9,54),D=(6,9,64))
x,y=sp.symbols('x y')
out.append(mcq("math-m1-14",{k:{(i,j) for i in range(61) for j in range(61) if a*i+b*j==c}==truth for k,(a,b,c) in ch.items()},"compare nonnegative integer solution sets with 10+6x+9y=64"))
eq=dict(A=x-2*y+4,B=2*x-y-7,C=2*x+y-17,D=2*x+y-7)
P,Q=(2,3),(10,7)
def crease(e):
    a,b=e.coeff(x),e.coeff(y)
    mid=e.subs({x:F(P[0]+Q[0],2),y:F(P[1]+Q[1],2)})==0
    perp=(-b)*(Q[0]-P[0])+a*(Q[1]-P[1])==0
    c=e.subs({x:0,y:0}); k=(a*P[0]+b*P[1]+c)/(a*a+b*b)
    refl=(P[0]-2*a*k,P[1]-2*b*k)==Q
    return bool(mid and perp and refl)
out.append(mcq("math-m2-14",{k:crease(e) for k,e in eq.items()},"midpoint, perpendicularity and reflection test"))
t=sp.symbols('t',positive=True)
diff=30/t-30/(t+5)
ex=dict(A=150/(t**2+5*t),B=150/(2*t+5),C=30/(t**2+5*t),D=(60*t+150)/(t**2+5*t))
out.append(mcq("math-m2-16",{k:sp.simplify(e-diff)==0 for k,e in ex.items()},"symbolic 30/x - 30/(x+5)"))
print(json.dumps(out,indent=1))
