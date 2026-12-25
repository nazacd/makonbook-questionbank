import json, sympy as sp
x = sp.symbols('x', positive=True)
horiz = 50*x + 50*(x+6)   # map cm -> metres
rise = 30 + 60
steep = rise/horiz
ch = {"A": 9/(10*x+30), "B": 9/(5*x+30), "C": 45/(x+3), "D": (9*x+18)/(10*x**2+60*x)}
res = {k: sp.simplify(sp.together(v-steep)) == 0 for k, v in ch.items()}
ok = [k for k in res if res[k]]
ans = ok[0] if len(ok) == 1 else ("none" if not ok else "multiple")
print(json.dumps([{"qid":"math-m2-16","answer":ans,"choice_results":res,"method":"total rise 90 m / total horizontal 50(2x+6) m, symbolic comparison"}]))
