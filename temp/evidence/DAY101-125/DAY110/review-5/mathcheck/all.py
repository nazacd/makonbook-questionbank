import json
from sympy import symbols, solve, Rational
x, d = symbols('x d', real=True)
D = lambda t: 3*t + 12
# distance increase d for which delay rises by 24 ms (must hold for any starting x)
sols = solve(D(x+d) - D(x) - 24, d)
ch = {"A":72, "B":21, "C":12, "D":8}
res = {k: (D(x+v) - D(x) - 24).expand() == 0 for k, v in ch.items()}
true = [k for k, v in res.items() if v]
ans = true[0] if len(true) == 1 else ("none" if not true else "multiple")
assert sols == [8]
print(json.dumps([{"qid":"math-m1-12","answer":ans,"choice_results":res,"method":"solve D(x+d)-D(x)=24 symbolically and test each choice"}]))
