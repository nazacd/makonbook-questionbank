import json
from fractions import Fraction as F
import sympy as sp
R=[]
def grid(q,vals,m):
    R.append({"qid":q,"answer":str(vals[0]) if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":[str(v) for v in vals],"method":m})
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    R.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":m})
C=lambda n:3*n*n+3*n+1
ns=[n for n in range(0,1000) if C(n)==169]
grid("math-m1-19",[C(n)-C(n-1) for n in ns if n>=1],"find n with C(n)=169, outer ring = C(n)-C(n-1)")
print(json.dumps(R,indent=1))
