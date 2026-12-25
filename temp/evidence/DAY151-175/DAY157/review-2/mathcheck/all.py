import json
from fractions import Fraction as F
ch={"A":F(1),"B":F("1.2"),"C":F("1.5"),"D":F("1.7")}
res={k:(w>0 and F(24)/w+F(24)/(w+F(1,2))==40) for k,w in ch.items()}
t=[k for k in res if res[k]]
ans=t[0] if len(t)==1 else ("multiple" if t else "none")
print(json.dumps([{"qid":"math-m1-19","answer":ans,"choice_results":res,"method":"exact check 24/w + 24/(w+1/2) = 40 for each choice"}]))
