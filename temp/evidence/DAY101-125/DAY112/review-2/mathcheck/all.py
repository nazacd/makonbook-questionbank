import json
from fractions import Fraction as F
import sympy as sp
out=[]
# m1-08: C(10) by direct evaluation
s=10; c=F(3,100)*s**2+F(1,4)
ch={"A":F("3.25"),"B":F("3.00"),"C":F("0.85"),"D":F("0.34")}
res={k:v==c for k,v in ch.items()}
hit=[k for k,v in res.items() if v]
out.append({"qid":"math-m1-08","answer":hit[0] if len(hit)==1 else ("none" if not hit else "multiple"),"choice_results":res,"method":"exact evaluation of C(10)=0.03*10^2+0.25"})
# m2-03: positive integer roots of r(r+6)=112
r=sp.symbols('r')
sols=[x for x in sp.solve(sp.Eq(r*(r+6),112),r) if x.is_integer and x>0]
brute=[n for n in range(1,1000) if n*(n+6)==112]
assert [int(x) for x in sols]==brute
out.append({"qid":"math-m2-03","answer":str(brute[0]),"choice_results":None,"all_answers":[str(x) for x in brute],"method":"solve r(r+6)=112 for positive integer r (sympy and exhaustive search)"})
print(json.dumps(out,indent=1))
