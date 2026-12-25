import json
from fractions import Fraction as F
data=[(F("1.5"),F("18.2")),(F(2),F("23.7")),(F("2.5"),F("30.4")),(F(4),F("47.8"))]
models={"A":lambda r:12*r,"B":lambda r:r/12,"C":lambda r:r+F("16.5"),"D":lambda r:15*r-F("4.5")}
sse={k:sum((L-g(r))**2 for r,L in data) for k,g in models.items()}
mx={k:max(abs(L-g(r)) for r,L in data) for k,g in models.items()}
best=min(sse,key=sse.get)
# a choice passes if it has the smallest error and every residual is small (< 1 ft)
res={k:(sse[k]==sse[best] and mx[k]<1) for k in models}
ok=[k for k,v in res.items() if v]
print(json.dumps([{"qid":"math-m1-03","answer":ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),"choice_results":res,"method":"least SSE among choices with all residuals < 1 ft; SSE "+", ".join(f"{k}={float(v):.2f}" for k,v in sse.items())}],indent=1))
