import json
from fractions import Fraction as F
import sympy as sp
q = json.load(open("work/DAY109r2/in/mathcheck/all.json"))
out = []
for item in q:
    assert item["qid"] == "math-m1-03"
    t = sp.symbols("t")
    g = 54 - sp.Rational(9, 2)*t
    first = min(s for s in sp.solve(g, t) if s >= 0)  # touch: gap is zero
    res = {k: sp.Rational(v) == first for k, v in item["choices"].items()}
    hits = [k for k, ok in res.items() if ok]
    ans = hits[0] if len(hits) == 1 else ("none" if not hits else "multiple")
    out.append({"qid": item["qid"], "answer": ans, "choice_results": res,
                "method": "solve gap g(t)=0 for first t>=0 (t=%s) and test each choice" % first})
print(json.dumps(out))
