import json
from fractions import Fraction as F
# all nonnegative integer pleat counts using the whole strip
sols=[(x,y) for x in range(25) for y in range(37) if F("4.5")*x+3*y==108]
S=set(sols)
diffs={y-y2 for x,y in sols for x2,y2 in sols if x2==x+6}
res={k:diffs=={v} for k,v in {"A":4,"B":6,"C":9,"D":27}.items()}
ok=[k for k,v in res.items() if v]
print(json.dumps([{"qid":"math-m2-14","answer":ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),"choice_results":res,"method":"enumerate integer solutions of 4.5x+3y=108; compare y for x and x+6"}],indent=1))
