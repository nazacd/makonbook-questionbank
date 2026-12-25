import json
from fractions import Fraction as F
import sympy as sp
R=[]
def grid(q,vals,m):
    R.append({"qid":q,"answer":str(vals[0]) if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":[str(v) for v in vals],"method":m})
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    R.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":m})
c=sp.symbols('c',positive=True)
grid("math-m1-03",sp.solve(sp.Eq(c+3*c+150,1590),c),"solve 1 concentrate can + 3 water cans + 150 = 1590")
a,b=sp.symbols('a b',positive=True)
s=sp.solve([sp.Eq(sp.Integer(10000)/(a*b),4000),sp.Eq(a,sp.Rational(8,5)*b)],[a,b],dict=True)
grid("math-m1-13",[d[a] for d in s],"solve 10000/(ab)=4000 with a=1.6b, positive")
# figure: segment through (0,0),(4,5),(8,10), x=wave height, y=depth
pts=[(0,0),(4,5),(8,10)]
eq={"A":lambda x,y:4*x-5*y,"B":lambda x,y:5*x-4*y,"C":lambda x,y:4*x+5*y,"D":lambda x,y:5*x+4*y}
mcq("math-m2-05",{k:all(f(*p)==0 for p in pts) for k,f in eq.items()},"test each equation at the plotted points")
est=F(27,50)*1000-F(9,50)*1000
mcq("math-m2-13",{k:v==est for k,v in {"A":18,"B":180,"C":260,"D":360}.items()},"scale sample difference (27-9)/50 to 1000")
print(json.dumps(R,indent=1))
