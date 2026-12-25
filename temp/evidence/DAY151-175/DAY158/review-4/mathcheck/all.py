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
m=10*60+5
for n in range(2,9): m+=7
mcq("math-m1-03",{k:m==h*60+mm for k,(h,mm) in dict(A=(10,49),B=(10,54),C=(11,1),D=(11,8)).items()},"simulate 7-minute launches to rocket 8")
