import json
from fractions import Fraction as F
from sympy import symbols, solve, Rational
def row(q,res,m):
    ok=[k for k in res if res[k]]
    return {"qid":q,"answer":ok[0] if len(ok)==1 else ("multiple" if ok else "none"),"choice_results":res,"method":m}
out=[]
# points read from figure: (0,6), (4,24), (8,42)
pts=[(0,6),(4,24),(8,42)]
slope=F(pts[2][1]-pts[0][1],pts[2][0]-pts[0][0]); start=F(pts[0][1])
assert all(start+slope*d==t for d,t in pts)
omar=lambda d:start+(slope+F(1,2))*d
ch={"A":lambda d:4*d+6,"B":lambda d:F(9,2)*d+F(13,2),"C":lambda d:5*d+6,"D":lambda d:5*d+F(13,2)}
out.append(row("math-m1-22",{k:all(f(F(d,4))==omar(F(d,4)) for d in range(0,33)) for k,f in ch.items()},"Dana line from figure; Omar slope +0.5, same crossing time 6"))
L=F(12*2)/F(3,2)
out.append(row("math-m2-07",{k:F(v)*F(3,2)==12*2 for k,v in {"A":"12.5","B":"16","C":"18","D":"36"}.items()},"length*1.5 = 12*2"))
a,b=symbols('a b')
s=solve([5*a-2*b-11,3*a-4*b-1],[a,b],dict=True)[0]
assert s[a]>0 and s[b]>0
out.append(row("math-m2-16",{k:bool(6*s[a]==v) for k,v in {"A":6,"B":12,"C":15,"D":18}.items()},"solve 5a-2b=11, 3a-4b=1; rise = 6a"))
print(json.dumps(out))
