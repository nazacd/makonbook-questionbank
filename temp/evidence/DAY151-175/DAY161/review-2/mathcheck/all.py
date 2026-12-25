import json
from sympy import symbols, solve, Rational as R, Eq
x,m=symbols('x m')
# q18: roots of parabola - line differ by 1, both within 0..8
r=solve(x**2/4+(m-2)*x+3,x)
ok=[]
for v in solve(Eq((r[0]-r[1])**2,1),m):
    rr=solve(-x**2/4+2*x-(v*x+3),x)
    if len(rr)==2 and all(t.is_real and 0<=t<=8 for t in rr) and abs(rr[0]-rr[1])==1: ok.append(v)
# q21: figure points (0,4),(40,10),(80,16)
pts=[(0,4),(40,10),(80,16)]
k=R(pts[1][1]-pts[0][1],40); b=pts[0][1]
assert all(b+k*d==p for d,p in pts)
p=b+k*(2*120)
out=[{"qid":"math-m2-18","answer":str(ok[0]) if len(ok)==1 else "multiple","choice_results":None,"all_answers":[str(v) for v in ok],"method":"solve root difference 1, restrict roots to 0<=x<=8"},
{"qid":"math-m2-21","answer":str(p),"choice_results":None,"all_answers":[str(p)],"method":"line from figure, one booking fee plus 240 km"}]
print(json.dumps(out,indent=1))
