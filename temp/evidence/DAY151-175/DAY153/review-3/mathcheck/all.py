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
sols=[k for k in range(9) if 8*25+5*k==215]
mcq("math-m1-05",{c:v in sols for c,v in zip("ABCD",[3,5,15,43])},"search late count 0..8 with 200+5k=215")
s,e=sp.symbols('s e')
so=sp.solve([5*s+2*e-11,2*s+5*e-17],[s,e],dict=True)
grid("math-m2-05",[x[s]+x[e] for x in so],"solve linear system, s+e")
data={0:90,1:86,2:78,3:72,4:66}
def collinear(pts):
    (x0,y0),(x1,y1)=pts[0],pts[1]
    return all((y-y0)*(x1-x0)==(y1-y0)*(x-x0) for x,y in pts)
mcq("math-m2-19",{c:collinear([(x,y) for x,y in data.items() if x!=d]) for c,d in zip("ABCD",[1,2,3,4])},"remove one day; remaining four must be collinear")
print(json.dumps(res,indent=1))
