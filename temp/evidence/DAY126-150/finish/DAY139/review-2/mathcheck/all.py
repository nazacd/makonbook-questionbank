import json
from fractions import Fraction as F
# mass = pallet + crates*each; fit both data points
each=F(372-162,25-10); pallet=162-10*each
ch={"A":lambda m:14*m+22,"B":lambda m:F(m,14)-22,"C":lambda m:F(m+22,14),"D":lambda m:F(m-22,14)}
r={k:all(g(pallet+n*each)==n for n in range(0,101)) for k,g in ch.items()}
t=[k for k in r if r[k]]
print(json.dumps([{"qid":"math-m2-15","answer":t[0] if len(t)==1 else ("multiple" if t else "none"),"choice_results":r,"method":"solve pallet and crate mass, test c(mass(n))=n"}]))
