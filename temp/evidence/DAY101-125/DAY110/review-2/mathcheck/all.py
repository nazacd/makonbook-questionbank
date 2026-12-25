import json
from fractions import Fraction as F
L=lambda p:12+F(4,100)*p
assert all(0<=p<=60 for p in (15,50))
d=L(50)-L(15)
s=str(d.numerator) if d.denominator==1 else str(float(d))
print(json.dumps([{"qid":"math-m2-19","answer":s,"choice_results":None,"all_answers":[s],"method":"exact L(50)-L(15) with L(p)=12+0.04p = %s"%d}]))
