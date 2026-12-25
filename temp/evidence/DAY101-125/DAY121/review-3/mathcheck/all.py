import json
from fractions import Fraction as F
from sympy import symbols, Rational, Poly
q=symbols('q')
# t = 5 full turns + q quarter turns
h=Poly(Rational(12,5)*(5+q/4)+6,q)
m,b=h.all_coeffs()
v=F(int((m+b).p),int((m+b).q))
a=str(float(v))
assert F(a)==v
out=[{"qid":"math-m1-16","answer":a,"choice_results":None,"all_answers":[a],"method":"substitute t=5+q/4 into h=2.4t+6; m=3/5, b=18, m+b=93/5"}]
ch={"A":(50,50,80),"B":(30,48,102),"C":(34,34,112),"D":(40,40,110)}
res={k:(sum(v)==180 and all(x>0 for x in v) and len(set(v))<3 and max(v)>90) for k,v in ch.items()}
t=[k for k in res if res[k]]
out.append({"qid":"math-m2-11","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":"test angle sum 180, two equal angles, one obtuse angle"})
print(json.dumps(out))
