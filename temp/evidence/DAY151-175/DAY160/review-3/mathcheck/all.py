import json
from fractions import Fraction as F
import sympy as sp
R=[]
def mcq(q,res,method):
    t=[k for k,v in res.items() if v]
    R.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def grid(q,sols,method):
    s=[str(x) for x in sols]
    R.append({"qid":q,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
t,d=sp.symbols("t d")
ds=sp.solve(4*t-d-8,d)[0]
inc=ds.subs(t,t+1)-ds
mcq("math-m1-09",{k:sp.simplify(inc-v)==0 for k,v in dict(A=sp.Rational(1,4),B=sp.Rational(1,2),C=2,D=4).items()},"solve for d and take change per unit t")
b=sp.symbols("b")
tot=15+b+25+b+15
mcq("math-m1-13",{k:sp.expand(v-tot)==0 for k,v in dict(A=2*b+55,B=2*b+40,C=2*b+85,D=b+55).items()},"sum widths plus 15 mm at both ends")
T=lambda n:F(240,n)+5*n
grid("math-m1-22",[k for k in range(5,16) if T(k)==T(4)],"search integer k in (4,15] with T(k)=T(4)")
mcq("math-m2-04",{k:6*v==4800-1800 for k,v in dict(A=1100,B=800,C=500,D=300).items()},"sheets = counter difference, 6 equal stacks")
print(json.dumps(R,indent=1))
