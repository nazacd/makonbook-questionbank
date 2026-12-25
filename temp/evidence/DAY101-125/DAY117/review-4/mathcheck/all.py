import json
from sympy import symbols, Eq, solve, Integer
x=symbols('x')
s=solve(Eq(Integer(12)*x+17,71),x)
assert len(s)==1 and s[0]>0
a=str(s[0])
print(json.dumps([{"qid":"math-m1-18","answer":a,"choice_results":None,"all_answers":[a],"method":"solve 12x+17=71 exactly (x=9/2)"}]))
