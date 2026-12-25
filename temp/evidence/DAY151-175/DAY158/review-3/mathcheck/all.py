import json
from fractions import Fraction as F
import sympy as sp
R=[]
def mcq(q,res,method):
    t=[k for k,v in res.items() if v]
    R.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def grid(q,sols,method):
    s=[str(x) for x in sols]
    R.append({"qid":q,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
f=lambda x:5-3*x
v={"-1":f(-1),"0":f(0),"4":f(4)}
ch={"A":["-1","0","4"],"B":["4","0","-1"],"C":["0","-1","4"],"D":["0","4","-1"]}
mcq("math-m1-03",{k:all(v[a]<v[b] for a,b in zip(o,o[1:])) for k,o in ch.items()},"evaluate f and test each ordering")
h=sp.symbols("h",positive=True)
hs=sp.solve(sp.Eq(h**2+sp.Rational(108,2)**2,90**2),h)[0]
mcq("math-m2-08",{k:sp.simplify(90-hs-v)==0 for k,v in dict(A=18,B=36,C=54,D=72).items()},"isosceles triangle, half base 54, drop = 90 - height")
# n rows now, same end positions: width 2(n-1) = 2.5(n-6-1)
mcq("math-m2-21",{k:2*(n-1)==F(5,2)*(n-6-1) for k,n in dict(A=24,B=25,C=30,D=31).items()},"equal field width with n-6 rows at 2.5 m")
print(json.dumps(R,indent=1))
