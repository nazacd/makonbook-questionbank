import json
from fractions import Fraction as F
import sympy as sp
res=[]
def mcq(qid,flags,method):
    t=[k for k,v in flags.items() if v]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    res.append({"qid":qid,"answer":a,"choice_results":{k:bool(v) for k,v in flags.items()},"method":method})
def grid(qid,vals,method):
    v=[str(x) for x in vals]
    res.append({"qid":qid,"answer":v[0] if len(v)==1 else ("none" if not v else "multiple"),"choice_results":None,"all_answers":v,"method":method})
d=[(45,240),(60,310),(52,255),(70,365)]
mcq("math-m1-02",{c:5*g>=v for c,(g,v) in zip("ABCD",d)},"check 5g>=v")
r=sp.symbols('r',positive=True)
rmax=sp.solve(sp.Eq(r**2+sp.Rational(5,2)**2,sp.Rational(13,2)**2),r)
mcq("math-m1-04",{c:sp.Rational(v) in rmax for c,v in zip("ABCD",["4","6","13/2","9"])},"Pythagorean: max r with r^2+2.5^2=6.5^2")
extra=7*(12*(3+2))-7*(12*3)
mcq("math-m2-02",{c:extra==v for c,v in zip("ABCD",[98,168,252,420])},"B(60)-B(36)")
k=F(100,40)
grid("math-m2-03",sorted({abs(k*(a+6)-k*a) for a in range(0,35)}),"constant 100/40, difference 6k")
f=lambda x:3*x*x-5
mcq("math-m2-12",{c:f(n+1)-f(n)==45 for c,n in zip("ABCD",[15,14,8,7])},"test f(n+1)-f(n)=45")
V=lambda t:F(120,t+10)
mcq("math-m2-14",{c:V(t)==V(0)/3 for c,t in zip("ABCD",[5,20,30,40])},"test V(d)=V(0)/3")
print(json.dumps(res,indent=1))
