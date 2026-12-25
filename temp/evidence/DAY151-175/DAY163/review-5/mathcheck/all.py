import json, itertools
from fractions import Fraction as F
from sympy import symbols, solve, Eq, Rational as R, Abs, S, expand, linsolve, sqrt
out=[]
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    out.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":m})
def grid(q,vals,m):
    v=sorted(set(vals))
    out.append({"qid":q,"answer":str(v[0]) if len(v)==1 else ("none" if not v else "multiple"),"choice_results":None,"all_answers":[str(x) for x in v],"method":m})
ch={"A":F(121,4),"B":F(143,4),"C":F(36),"D":F(45)}
mcq("math-m1-06",{k:F(11,12)*v==33 for k,v in ch.items()},"water = 11/12 * ice")
def line(p,q,t): return p[1]+F(q[1]-p[1],q[0]-p[0])*(t-p[0])
A=lambda t: max(0,40-F(40,10)/2*t)
B=lambda t: max(0,line((0,25),(25,0),t))
assert line((0,40),(10,0),5)==20 and B(5)==20
mcq("math-m1-18",{k:A(F(v))==B(F(v)) for k,v in {"A":F(5,2),"B":5,"C":10,"D":15}.items()},"graph: A from 40 at 4/min halved to 2/min, B = 25 - t; test equality")
print(json.dumps(out,indent=1))
