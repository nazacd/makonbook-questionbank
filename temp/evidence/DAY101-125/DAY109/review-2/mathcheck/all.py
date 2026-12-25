import json, sympy as sp
r=sp.symbols('r')
C={"A":12,"B":24,"C":30,"D":48}
res={k:(7*v+42*3==210) for k,v in C.items()}
sol=sp.solve(sp.Eq(7*r+42*3,210),r)
assert len(sol)==1
ok=[k for k in C if res[k]]
a=ok[0] if len(ok)==1 else ("none" if not ok else "multiple")
print(json.dumps([{"qid":"math-m1-12","answer":a,"choice_results":res,"method":"solve 7r+42*3=210 (r=%s) and test each choice"%sol[0]}]))
