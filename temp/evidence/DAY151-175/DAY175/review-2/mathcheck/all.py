import json, os, sympy as sp
items = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../in/mathcheck/all.json')))
Q = {q['qid']: q for q in items}
out = []
def mcq(qid, pred, method):
    res = {k: bool(pred(v)) for k, v in Q[qid]['choices'].items()}
    t = [k for k in res if res[k]]
    out.append({"qid": qid, "answer": t[0] if len(t) == 1 else ("none" if not t else "multiple"), "choice_results": res, "method": method})

# stubs: 20n + 260 = 5*100
mcq('math-m2-04', lambda v: 20*int(v) + 260 == 5*100, "test 20n+260=500 for each n")

# rover: markers increase along travel, so 'after passing' means m > 130
m = sp.Symbol('m', real=True)
sols = sp.solve(sp.Eq(sp.Abs(m - 130), 45), m)
after = [s for s in sols if s > 130]
assert len(after) == 1
out.append({"qid": "math-m2-09", "answer": str(after[0]), "choice_results": None, "all_answers": [str(s) for s in after], "method": "solve |m-130|=45, keep m>130"})

# glass: sides w,h, w+h=42; cut parallel to a side of length s adds 2s=24
w, h = sp.symbols('w h', positive=True)
areas = set()
for cut in (w, h):
    for s in sp.solve([2*w + 2*h - 84, 2*cut - 24], [w, h], dict=True):
        x = sp.Symbol('x')
        W, H = s[w], s[h]
        # check pane perimeters for a cut parallel to the side of length s[cut]
        side, other = (W, H) if cut == w else (H, W)
        assert sp.expand(2*(side + x) + 2*(side + other - x) - (2*W + 2*H) - 24) == 0
        areas.add(W*H)
mcq('math-m2-12', lambda v: areas == {sp.Integer(v)}, "perimeter 84 and two new edges of total 24; area of sheet")

x = sp.Symbol('x', real=True)
S = (x - 4)**2 + (x - 16)**2
mn = min(S.subs(x, c) for c in sp.solve(sp.diff(S, x), x))
mcq('math-m2-14', lambda v: int(v) == mn, "exact minimum of (x-4)^2+(x-16)^2")

b, c = sp.symbols('b c')
sol = sp.solve([(-12)**2 + b*(-12) - c, 2**2 + b*2 - c], [b, c])
orig = set(sp.solve(x**2 + sol[b]*x + sol[c], x))
def p22(v):
    nums = {sp.Integer(n.strip().replace('\\(', '').replace('\\)', '')) for n in v.split(' and ')}
    return nums == orig
mcq('math-m2-22', p22, "find b,c from the mistaken equation's roots, solve original")
assert {o['qid'] for o in out} == set(Q)
print(json.dumps(out, indent=1))
