import json, sympy as sp
x, y = sp.symbols('x y')
# situation: (x - 5) = 3*y ; an equation is correct iff its solution set equals this line
sol = sp.solve(sp.Eq(x-5, 3*y), x)[0]
ch = {"A": sp.Eq(3*x-5, y), "B": sp.Eq(x-5, 3*y), "C": sp.Eq(x+5, 3*y), "D": sp.Eq(x-5, y/3)}
res = {}
for k, e in ch.items():
    s = sp.solve(e, x)
    res[k] = len(s) == 1 and sp.expand(s[0]-sol) == 0
ok = [k for k in res if res[k]]
ans = ok[0] if len(ok) == 1 else ("none" if not ok else "multiple")
print(json.dumps([{"qid":"math-m1-01","answer":ans,"choice_results":res,"method":"compare each equation's solution line with x-5=3y"}]))
