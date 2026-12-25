import json, sympy as sp
# The stated fact: weight(9 sheets) == 2 * weight(3 sheets), for an arbitrary weight function
f = sp.Function('W')
fact = f(9) - 2*f(3)
eqs = {"A": (f(9), 2*f(3)), "B": (f(9), f(3)+2), "C": (f(9), f(2*3)), "D": (f(3), 2*f(9))}
W = lambda n: 5*n + 15
res = {}
for k, (l, r) in eqs.items():
    d = l - r
    same = sp.simplify(d - fact) == 0 or sp.simplify(d + fact) == 0
    true_for_W = d.replace(f, W) == 0
    res[k] = bool(same and true_for_W)
assert W(9) == 2*W(3)
ok = [k for k, v in res.items() if v]
ans = ok[0] if len(ok) == 1 else ("none" if not ok else "multiple")
print(json.dumps([{"qid": "math-m1-20", "answer": ans, "choice_results": res,
  "method": "each equation must be equivalent to weight(9)=2*weight(3) and hold for W(n)=5n+15 (W(9)=60, W(3)=30)"}]))
