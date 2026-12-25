import json
from sympy import symbols, pi, expand, simplify
k = symbols('k', positive=True)
target = pi*(7*k)**2
ch = {"A": 14*pi*k, "B": 49*pi*k**2, "C": 14*pi*k**2, "D": 7*pi*k**2}
res = {l: simplify(expand(v-target)) == 0 for l, v in ch.items()}
t = [l for l in res if res[l]]
print(json.dumps([{"qid": "math-m2-05", "answer": t[0] if len(t)==1 else ("none" if not t else "multiple"), "choice_results": res, "method": "symbolic equivalence of each choice with pi*(7k)^2"}], indent=1))
