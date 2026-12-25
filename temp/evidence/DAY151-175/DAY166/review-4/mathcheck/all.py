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
res={}
for c,x in dict(A=20,B=50,C=70,D=100).items():
    y=F(5*x,2)  # rows form one rectangle: 5x = 2y
    res[c]= x<y and 2*(5*x+y+x)==340
mcq("math-m2-11",res,"5x=2y, perimeter 2(5x + x+y)=340, x<y")
