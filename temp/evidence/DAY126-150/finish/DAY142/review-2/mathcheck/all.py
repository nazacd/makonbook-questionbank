import json
from fractions import Fraction as F
import sympy as sp
out=[]
# points read from figure: (0,10) and (8,50), straight line
slope=F(50-10,8-0); inc=3*slope
r={k:v==inc for k,v in {"A":5,"B":8,"C":10,"D":15}.items()}
t=[k for k in r if r[k]]
out.append({"qid":"math-m1-05","answer":t[0] if len(t)==1 else ("multiple" if t else "none"),"choice_results":r,"method":"slope from graph points (0,10),(8,50), times 3"})
x=sp.symbols('r',positive=True)
sols=sp.solve(sp.Eq(400-4*sp.pi*x**2,400-49*sp.pi),x)
# four circles fit in a 2x2 layout if 4r <= 20
sols=[s for s in sols if 4*s<=20]
out.append({"qid":"math-m1-21","answer":str(sols[0]) if len(sols)==1 else ("multiple" if sols else "none"),"choice_results":None,"all_answers":[str(s) for s in sols],"method":"400-4*pi*r^2 = 400-49*pi, r>0, circles fit"})
print(json.dumps(out))
