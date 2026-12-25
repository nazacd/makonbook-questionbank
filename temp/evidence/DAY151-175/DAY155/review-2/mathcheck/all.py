import json, sympy as sp
x,y=sp.symbols('x y',real=True)
sols=sp.solve([x**2+x*y-126,x*y+y**2-99],[x,y],dict=True)
vals=sorted({sp.nsimplify(s[x]-s[y]) for s in sols if s[x]>0})
ans=str(vals[0]) if len(vals)==1 else ("multiple" if vals else "none")
print(json.dumps([{"qid":"math-m2-17","answer":ans,"choice_results":None,"all_answers":[str(v) for v in vals],"method":"sympy solve of both equations, keep x>0, evaluate x-y"}]))
