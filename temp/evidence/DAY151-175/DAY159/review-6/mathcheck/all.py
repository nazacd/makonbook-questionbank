import json
import sympy as sp
a,b=sp.symbols('a b',real=True)
f=lambda t:30-t**2/2
# top vertices (a,h),(b,h) on the parabola, a<b, h>0, side b-a equals height h
sols=sp.solve([f(a)-f(b),(b-a)-f(a)],[a,b],dict=True)
areas=sorted({sp.nsimplify((s[b]-s[a])**2) for s in sols if (s[b]-s[a]).is_positive and f(s[a]).is_positive})
vals=[str(v) for v in areas]
ans=vals[0] if len(vals)==1 else ("multiple" if vals else "none")
print(json.dumps([{"qid":"math-m2-19","answer":ans,"choice_results":None,"all_answers":vals,"method":"solve both top vertices on parabola with equal height and width equal to height"}]))
