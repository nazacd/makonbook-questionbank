import json
from fractions import Fraction as F
import sympy as sp
def mcq(qid,res,method):
    t=[k for k,v in res.items() if v]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    print(json.dumps([{"qid":qid,"answer":a,"choice_results":res,"method":method}]))
def grid(qid,vals,method):
    a=str(vals[0]) if len(vals)==1 else ("none" if not vals else "multiple")
    print(json.dumps([{"qid":qid,"answer":a,"choice_results":None,"all_answers":[str(v) for v in vals],"method":method}]))
o=dict(P=(22,3),Q=(11,5),R=(7,6),S=(6,8))
T={k:a+5*b for k,(a,b) in o.items()}
mcq("math-m2-01",{c:all(T[k]<T[j] for j in T if j!=k) for c,k in zip("ABCD","PQRS")},"total at 5 batches, strict minimum")
