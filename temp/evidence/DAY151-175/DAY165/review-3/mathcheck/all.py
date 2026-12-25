import json
from fractions import Fraction as F
import sympy as sp
R=[]
def grid(q,vals,m):
    R.append({"qid":q,"answer":str(vals[0]) if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":[str(v) for v in vals],"method":m})
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    R.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":m})
V=sp.symbols('V')
sols=[s for s in sp.solve(sp.Eq(sp.Integer(1400)/V-sp.Integer(1400)/(V+5),5),V) if s>0]
mcq("math-m1-11",{k:F(1400,v)-F(1400,v+5)==5 for k,v in {"A":280,"B":45,"C":40,"D":35}.items()},"V after evaporation: 1400/V - 1400/(V+5) = 5; positive roots %s"%sols)
# x = cargo nets, y = string bags; (7,0) means 7 nets, 0 bags
mcq("math-m1-15",{"A":False,"B":40*7+8*0==280,"C":False,"D":False},"reasoned: (7,0) is x=7 nets, y=0 bags; A swaps variables; per-item twine is 40 (net) and 8 (bag), so C and D are false")
print(json.dumps(R,indent=1))
