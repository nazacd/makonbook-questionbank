import json
from fractions import Fraction as F
import sympy as sp
res=[]
def mcq(qid,flags,method):
    t=[k for k,v in flags.items() if v]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    res.append({"qid":qid,"answer":a,"choice_results":{k:bool(v) for k,v in flags.items()},"method":method})
def grid(qid,vals,method):
    v=[str(x) for x in vals]
    res.append({"qid":qid,"answer":v[0] if len(v)==1 else ("none" if not v else "multiple"),"choice_results":None,"all_answers":v,"method":method})
# figure: A through (0,0),(50,100); B through (120,0),(20,100)
x,y=sp.symbols('x y')
so=sp.solve([y-sp.Rational(100,50)*x, y-sp.Rational(100,20-120)*(x-120)],[x,y])
mcq("math-m1-06",{c:so[y]==v for c,v in zip("ABCD",[40,60,80,120])},"intersect lines read from figure")
pairs=[(F(i,2),90-2-F(i,2)) for i in range(0,177)]
eqs={"A":lambda a,b:a+b==88,"B":lambda a,b:a+b==90,"C":lambda a,b:a+b==92,"D":lambda a,b:a-b==88}
mcq("math-m1-14",{k:all(f(a,b) for a,b in pairs) for k,f in eqs.items()},"all splits of 90-2 cm must satisfy the equation")
print(json.dumps(res,indent=1))
