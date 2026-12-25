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
x,y=2,5
e1,e2=3*x+2*y==16,4*x-y==13
mcq("math-m1-08",{"A":(not(e1 and e2)) and e1 and not e2,"B":(not(e1 and e2)) and e2 and not e1,"C":not e1 and not e2,"D":e1 and e2},"substitute (2,5) into both equations")
t=sp.symbols("t")
grid("math-m1-11",sp.solve(sp.Eq(5*t-28,t),t),"solve f(x)=x")
m=sp.symbols("m")
rem=8*m-(m+14)
mcq("math-m1-18",{k:sp.expand(v-rem)==0 for k,v in dict(A=7*m-14,B=7*m+14,C=8*m-14,D=9*m+14).items()},"total minus removed bolt")
print(json.dumps(R,indent=1))
