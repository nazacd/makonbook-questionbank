import json
from fractions import Fraction as F
# points read from figure: marked (0,36), (10,30); segment ends at x=15, y=27
pts = [(F(0),F(36)), (F(10),F(30)), (F(15),F(27))]
eqs = {"A": lambda x,y: 3*x+5*y == 180,
       "B": lambda x,y: 3*x-5*y == -180,
       "C": lambda x,y: 5*x+3*y == 108,
       "D": lambda x,y: 6*x+y == 36}
res = {k: all(f(x,y) for x,y in pts) for k,f in eqs.items()}
ok = [k for k,v in res.items() if v]
ans = ok[0] if len(ok)==1 else ("none" if not ok else "multiple")
print(json.dumps([{"qid":"math-m2-13","answer":ans,"choice_results":res,
  "method":"each equation tested exactly at graph points (0,36), (10,30), (15,27)"}]))
