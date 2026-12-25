import json
from fractions import Fraction as F
# f linear, +15 per incorrect answer, f(4)=140
f=lambda f0,n:f0+15*n
ch={"A":60,"B":80,"C":125,"D":200}
r={k:f(v,4)==140 for k,v in ch.items()}
t=[k for k in r if r[k]]
print(json.dumps([{"qid":"math-m2-02","answer":t[0] if len(t)==1 else ("multiple" if t else "none"),"choice_results":r,"method":"f(n)=f(0)+15n must give f(4)=140"}]))
