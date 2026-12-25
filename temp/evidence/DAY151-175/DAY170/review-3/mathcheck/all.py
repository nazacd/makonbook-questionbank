import json
from fractions import Fraction as F
import sympy as sp
res=[]
def mcq(q,fn,method):
    r={k:bool(fn(k)) for k in "ABCD"}
    t=[k for k in r if r[k]]
    res.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":r,"method":method})
def grid(q,sols,method):
    s=[str(v) for v in sols]
    res.append({"qid":q,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})

# figure: line through (2,9),(6,3)
r=sp.symbols("r")
sol=sp.solve([sp.Eq(75*2+r*9,75*6+r*3)],[r])
grid("math-m1-16",[sol[r]],"equal volume at (2,9) and (6,3)")
m=sp.symbols("m",positive=True)
rem=sp.Rational(1,2)*6*m+sp.Rational(1,4)*(8*m+4)
E={"A":9*m+3,"B":7*m+2,"C":5*m+4,"D":5*m+1}
mcq("math-m2-08",lambda k:sp.expand(E[k]-rem)==0,"symbolic remaining amounts")
X,Y=sp.symbols("x y")
pts=sp.solve([X**2-4*Y-37,Y**2-4*X-37],[X,Y],dict=True)
real=[p for p in pts if p[X].is_real is not False and abs(sp.im(sp.N(p[X])))<1e-12]
assert len(real)==4
off=[p for p in real if sp.simplify(p[X]-p[Y])!=0]; assert len(off)==2
prods=[sp.simplify(sp.radsimp(p[X]*p[Y])) for p in off]
mcq("math-m2-19",lambda k:all(sp.simplify(v-{"A":-42,"B":-37,"C":-21,"D":21}[k])==0 for v in prods),"solve system, product at off-diagonal points")

print(json.dumps(res,indent=1))
