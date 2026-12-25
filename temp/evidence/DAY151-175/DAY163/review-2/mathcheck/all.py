import json
from fractions import Fraction as F
h=[-F(1,2)*abs(F(i,100)-12)+10 for i in range(2401)]
assert h[0]==h[-1]==min(h)
d=max(h)-min(h)
res={k:v==d for k,v in {"A":12,"B":10,"C":6,"D":4}.items()}
t=[k for k in res if res[k]]
print(json.dumps([{"qid":"math-m2-17","answer":t[0] if len(t)==1 else ("multiple" if t else "none"),"choice_results":res,"method":"exact search over 0..24: max minus min height"}]))
