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
n=F(35,100)*20
mcq("math-m1-01",{k:F(p,100)*N==n for k,(p,N) in dict(A=(70,40),B=(65,20),C=(15,40),D=(20,35)).items()},"rowboat count equals 7")
E=lambda c:abs(c-57)
c1=F(111,2)
mcq("math-m1-04",{k:E(F(v))==E(c1) and F(v)!=c1 for k,v in dict(A="54",B="58.5",C="60",D="72").items()},"same error, different circumference")
V=lambda h:48000-F(7,2)*h
h=sp.symbols("h")
grid("math-m1-07",[V(0)-V(60)],"V(h)-V(h+60)")
print(json.dumps(R,indent=1))
