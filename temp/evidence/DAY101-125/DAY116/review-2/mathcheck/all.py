import json
from sympy import *
F=Rational
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    return {"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":m}
a,w=symbols('a w')
s=solve([a+w-48,a+w/2-27],[a,w],dict=True)[0]
out=[mcq("math-m1-08",{k:s[a]==v for k,v in dict(A=3,B=6,C=21,D=42).items()},"solve a+w=48, a+w/2=27")]
r=symbols('r',positive=True)
rv=solve(pi*r**2*6-96*pi,r)[0]
area=pi*rv**2+2*pi*rv*6
out.append(mcq("math-m1-13",{k:simplify(area-v*pi)==0 for k,v in dict(A=16,B=40,C=48,D=64).items()},"r from pi r^2 6=96 pi; floor plus lateral area"))
print(json.dumps(out))
