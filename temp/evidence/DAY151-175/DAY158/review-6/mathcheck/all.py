import json
import sympy as sp
x,y=sp.symbols('x y')
# mean of all 20 candles equals beeswax mean minus 6
cond=sp.Eq(sp.Rational(1,20)*(8*x+12*y), x-6)
sol=sp.solve(cond,y)[0]
ch={"A":x-6,"B":x-10,"C":x-12,"D":x-15}
res={k:sp.simplify(v-sol)==0 for k,v in ch.items()}
ok=[k for k,v in res.items() if v]
ans=ok[0] if len(ok)==1 else ("multiple" if ok else "none")
print(json.dumps([{"qid":"math-m2-15","answer":ans,"choice_results":res,"method":"solve (8x+12y)/20 = x-6 for y and compare each choice symbolically"}]))
