import json
from fractions import Fraction as F
from sympy import symbols, solve, Eq
out=[]
hs=[F(k,100) for k in range(0,10001) if abs(F(k,100)-45)==F(5,2)]
v=str(float(min(hs)))
out.append(dict(qid="math-m2-03",answer=v,choice_results=None,all_answers=[v],method="exhaustive search of |h-45|=2.5; lesser solution"))
x,y=symbols('x y')
s=solve([Eq(5*x+2*y,31),Eq(x+4*y,17)],[x,y])
t=6*s[x]+6*s[y]
r={k:bool(t==n) for k,n in dict(A=8,B=48,C=96,D=288).items()}
w=[k for k in r if r[k]]
out.append(dict(qid="math-m2-05",answer=w[0] if len(w)==1 else ("multiple" if w else "none"),choice_results=r,method="solve system, evaluate 6x+6y"))
print(json.dumps(out))
