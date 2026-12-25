import json
from sympy import symbols, Rational as R, solve, Eq, Abs
out=[]
def grid(q,vals,m):
    s=[str(v) for v in vals]
    out.append(dict(qid=q,answer=s[0] if len(s)==1 else ("none" if not s else "multiple"),choice_results=None,all_answers=s,method=m))
# m1-14: P(n)=400/n at n=160; consistency: 4 of 160 as percent
v=R(400,160); assert v==R(4,160)*100
grid("math-m1-14",[float(v)],"P(160)=400/160, equals 4/160*100")
# m2-20: echo time difference
d=symbols('d',real=True)
sols=set()
for a,b in ((d,680-d),(680-d,d)):
    for s in solve(Eq(2*b/340-2*a/340,R(6,5)),d):
        near=min(s,680-s)
        if 0<s<680: sols.add(near)
grid("math-m2-20",sorted(sols),"2(far)/340 - 2(near)/340 = 1.2, both orientations")
print(json.dumps(out))
