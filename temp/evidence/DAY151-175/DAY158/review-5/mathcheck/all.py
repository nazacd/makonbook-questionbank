import json, itertools
from fractions import Fraction as F
from sympy import symbols, solve, Eq, Rational as R, Abs, S, expand, linsolve, sqrt
out=[]
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    out.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":m})
def grid(q,vals,m):
    v=sorted(set(vals))
    out.append({"qid":q,"answer":str(v[0]) if len(v)==1 else ("none" if not v else "multiple"),"choice_results":None,"all_answers":[str(x) for x in v],"method":m})
x,y=symbols("x y")
import random
random.seed(2)
systems=[]
while len(systems)<200:
    a,b,c,d=[random.randint(-20,20) for _ in range(4)]
    # choose b,d so that (6,-10) satisfies both equations with constants 11 and 23
    a,c=F(a),F(c); b=(6*a-11)/10; d=(6*c-23)/10
    if a*d-b*c!=0: systems.append((a,b,c,d))
ch={"A":(3,-2),"B":(4,-15),"C":(6,-10),"D":(12,-50)}
mcq("math-m1-17",{k:all(2*a*X+5*b*Y==11 and 2*c*X+5*d*Y==23 for a,b,c,d in systems) for k,(X,Y) in ch.items()},"substitute into new system for 200 admissible coefficient sets")
v={"A":95*10,"B":9*10**2,"C":10**3,"D":2**9}
mcq("math-m2-07",{k:all(v[k]>v[j] for j in v if j!=k) for k in v},"evaluate each at x=10")
ks=[]
for h,t,u in itertools.product(range(1,10),range(10),range(10)):
    if h>t:
        diff=(100*h+10*t+u)-(100*t+10*h+u)
        ks.append(F(diff,h-t))
grid("math-m2-16",ks,"exhaustive over digits with h>t")
print(json.dumps(out,indent=1))
