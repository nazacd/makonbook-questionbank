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
ch=[0,6,7,27]
m=min(abs(4*v-27) for v in ch)
mcq("math-m1-11",{c:abs(4*v-27)==m for c,v in zip("ABCD",ch)},"minimize |4x-27| over choices")
grid("math-m2-01",[next(n for n in range(100) if 3**n>500)],"least n with 3^n>500")
sols=[(a,s) for a in range(0,200) for s in range(0,200) if 50*a+30*s==3100 and 50*s+30*a==3300]
mcq("math-m2-10",{c:any(a==v for a,s in sols) for c,v in zip("ABCD",[35,40,45,80])},"search integer solutions of actual and switched sales")
tot={7*n+3 for n in range(0,100)}
mcq("math-m2-17",{c:v in tot for c,v in zip("ABCD",[35,45,56,60])},"membership in {7n+3}")
print(json.dumps(res,indent=1))
