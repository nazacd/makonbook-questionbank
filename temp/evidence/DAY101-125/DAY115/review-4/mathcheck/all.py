import json
from sympy import symbols, solve, Eq
p,b=symbols('p b')
s=solve([Eq(p+3*b,1150),Eq(p+8*b,2400)],[p,b],dict=True)
v=[str(x[b]) for x in s]
print(json.dumps([dict(qid="math-m2-02",answer=v[0] if len(v)==1 else "multiple",choice_results=None,all_answers=v,method="solve linear system for b")]))
