import json
from fractions import Fraction as F
T=lambda s:F(60,s)
d=T(4)-T(6)
r={k:v==d for k,v in {"A":30,"B":10,"C":5,"D":2}.items()}
t=[k for k in r if r[k]]
print(json.dumps([{"qid":"math-m1-15","answer":t[0] if len(t)==1 else ("multiple" if t else "none"),"choice_results":r,"method":"T(4)-T(6) exactly"}]))
