import json
from fractions import Fraction as F
def mcq(q,res,m):
    ok=[k for k,v in res.items() if v]
    return {"qid":q,"answer":ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),"choice_results":res,"method":m}
f=lambda h:F(130-18*h)
out=[mcq("math-m1-10",{k:v==f(0)-f(5) for k,v in {"A":40,"B":72,"C":90,"D":112}.items()},"unloaded = f(0)-f(5)"),
 mcq("math-m2-08",{k:(v<9 and abs(9-v)==14 and 9-v==14) for k,v in {"A":-5,"B":5,"C":14,"D":23}.items()},"x left of 9, distance 14, 9-x=14")]
print(json.dumps(out,indent=1))
