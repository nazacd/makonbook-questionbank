import json
import sympy as sp

out = []

# math-m1-21: width w>0 cm; 50 m per cm; length w+3; area 70000 m^2
w = sp.symbols('w', real=True)
area = (50*w)*(50*(w + 3))
sols = [r for r in sp.solve(sp.Eq(area, 70000), w) if r > 0]
assert sp.expand(area - (50*w)*(50*w + 150)) == 0
out.append({"qid": "math-m1-21", "answer": str(sols[0]) if len(sols) == 1 else ("none" if not sols else "multiple"),
            "choice_results": None, "all_answers": [str(s) for s in sols],
            "method": "solve (50w)(50(w+3))=70000 exactly, keep positive width"})

# math-m2-01: conceptual; meaning of 25y = (25 m/min) * (y min)
judge = {
    "A": False,  # minutes at 25 m/min is y, not 25y
    "B": True,   # rate times time = meters climbed during the 25 m/min stage
    "C": False,  # whole climb is 40x+25y = 600
    "D": False,  # average per minute is 600/(x+y)
}
t = [k for k, v in judge.items() if v]
out.append({"qid": "math-m2-01", "answer": t[0] if len(t) == 1 else "multiple", "choice_results": judge,
            "method": "reasoned: 25 m/min times y min is the metres climbed at 25 m/min (A is y; C is 40x+25y; D is 600/(x+y))"})
print(json.dumps(out, indent=1))
