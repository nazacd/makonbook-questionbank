import json
import sympy as sp
ch={"A":9,"B":18,"C":36,"D":108}
r={k:sp.simplify(sp.Rational(v,60)*2*sp.pi-3*sp.pi/5)==0 for k,v in ch.items()}
t=[k for k in r if r[k]]
print(json.dumps([{"qid":"math-m1-10","answer":t[0] if len(t)==1 else ("multiple" if t else "none"),"choice_results":r,"method":"minutes/60*2pi = 3pi/5"}]))
