import json, sympy as sp
# radius r = depth * tan(half-angle); circumference 2*pi*r
r = lambda d: d*sp.tan(sp.pi/6)
dec = sp.simplify(2*sp.pi*(r(15)-r(6)))
ch = {"A": 9*sp.pi, "B": 6*sp.pi*sp.sqrt(3), "C": 12*sp.pi*sp.sqrt(3), "D": 18*sp.pi*sp.sqrt(3)}
res = {k: sp.simplify(v-dec) == 0 for k, v in ch.items()}
ok = [k for k in res if res[k]]
ans = ok[0] if len(ok) == 1 else ("none" if not ok else "multiple")
print(json.dumps([{"qid":"math-m2-17","answer":ans,"choice_results":res,"method":f"2*pi*(15-6)*tan(30 deg) = {dec}"}]))
