import json
import sympy as sp

# math-m2-03: 3s^2 = 588, side length s > 0
s = sp.symbols('s', real=True)
sols = [r for r in sp.solve(sp.Eq(3*s**2, 588), s) if r > 0]
ch = {"A": 14, "B": 42, "C": 98, "D": 196}
res = {k: bool(3*sp.Integer(v)**2 == 588 and v > 0) for k, v in ch.items()}
t = [k for k, v in res.items() if v]
assert [ch[k] for k in t] == sols
print(json.dumps([{"qid": "math-m2-03", "answer": t[0] if len(t) == 1 else ("none" if not t else "multiple"),
                   "choice_results": res, "method": "substitute each choice into 3s^2=588 with s>0"}], indent=1))
