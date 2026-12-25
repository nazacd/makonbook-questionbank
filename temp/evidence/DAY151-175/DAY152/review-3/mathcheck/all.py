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
width=lambda n:15+3*(n-1)
grid("math-m1-07",[n for n in range(1,1000) if width(n)==2*width(1)],"search drawer numbers with width 15+3(n-1)=30")
def model(mat=12,rent=90,dh=0,off=0):
    return lambda h: mat*(h+dh)+rent+off
new=lambda h:10*h+90
opts={"A":model(mat=10),"B":model(rent=88),"C":model(dh=-2),"D":model(off=-2)}
mcq("math-m2-19",{k:all(f(h)==new(h) for h in range(0,200)) for k,f in opts.items()},"reasoned: model each change and compare with 10h+90 for all h")
print(json.dumps(res,indent=1))
