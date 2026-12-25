import json
from fractions import Fraction as F
import sympy as sp
R=[]
def grid(q,vals,m):
    R.append({"qid":q,"answer":str(vals[0]) if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":[str(v) for v in vals],"method":m})
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    R.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":m})
d,t=sp.symbols('d t',positive=True)
e=d/(t/60)
mcq("math-m1-04",{k:sp.simplify(v-e)==0 for k,v in {"A":60*d/t,"B":d/(60*t),"C":t/(60*d),"D":60*t/d}.items()},"symbolic equivalence")
grid("math-m1-08",[F(21,2*14)*100],"21 as percent of 2*14")
samples=[F(n) for n in (1,8,16,40,100)]
ch={"A":lambda x:x-8,"B":lambda x:x-F(1,8),"C":lambda x:F(1,8)*x,"D":lambda x:F(7,8)*x}
mcq("math-m1-14",{k:all(f(x)==x-x/8 for x in samples) for k,f in ch.items()},"ground mass = x - x/8 at several x")
data={1:19,2:26,3:34,4:40,5:47}
def linear_without(i):
    p=[(k,v) for k,v in data.items() if k!=i]
    (x0,y0),(x1,y1)=p[0],p[1]
    return all(F(y-y0,x-x0)==F(y1-y0,x1-x0) for x,y in p[1:])
mcq("math-m2-01",{k:linear_without(v) for k,v in {"A":2,"B":3,"C":4,"D":5}.items()},"remaining four points collinear when that row is removed")
Y=lambda b:F(54,10)-F(4,1000)*(b-36)**2
# quadratic: exhaustive search on a fine grid over [10,60]; vertex confirmed by derivative
g=[F(i,100) for i in range(1000,6001)]
m=max(Y(b) for b in g)
x=sp.symbols('x')
assert sp.solve(sp.diff(sp.Rational(54,10)-sp.Rational(4,1000)*(x-36)**2,x),x)==[36]
grid("math-m2-03",[b for b in g if Y(b)==m],"maximize Y on [10,60]")
grid("math-m2-04",[n for n in range(0,26) if F(5,2)*2**n==80],"search n with 2.5*2^n=80")
r=sp.symbols('r')
ch={"A":150-sp.Rational(3,2)*r,"B":100-sp.Rational(3,2)*r,"C":100-sp.Rational(2,3)*r,"D":sp.Rational(2,3)*r}
mcq("math-m2-15",{k:v.subs(r,0)==100 and v.subs(r,150)==0 and sp.degree(v,r)==1 for k,v in ch.items()},"g(0)=100 and g(150)=0")
print(json.dumps(R,indent=1))
