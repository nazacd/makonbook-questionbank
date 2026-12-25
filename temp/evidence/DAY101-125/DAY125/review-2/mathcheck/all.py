import json
from fractions import Fraction as F
import sympy as sp
out=[]
def mcq(q,ch,test,method):
    r={k:bool(test(v)) for k,v in ch.items()}
    t=[k for k in r if r[k]]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    out.append({"qid":q,"answer":a,"choice_results":r,"method":method})
def grid(q,vals,method):
    s=[str(v) for v in vals]
    out.append({"qid":q,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})

# m1-05: line of best fit read from figure: (0,20),(8,100)
(x1,y1),(x2,y2)=(0,20),(8,100)
pred=F(y2-y1,x2-x1)*(6-x1)+y1
grid("math-m1-05",[pred-12],"line through (0,20),(8,100) from figure, evaluated at 6, minus 12")

# m1-16: ratio of alum for any yarn mass in A
a=lambda w:F(1,5)*w
def t(v):
    return all(a(4*wa)==F(v)*a(wa) for wa in [F(1),F(7,3),F(100),F(1000)])
mcq("math-m1-16",{"A":"0.05","B":"0.2","C":"0.8","D":"4"},t,"a(4w)=k*a(w) for several w")

# m2-04: positive diameter satisfying pi d^2/4 = 2.25 pi
mcq("math-m2-04",{"A":"3","B":"2.25","C":"1.5","D":"1.125"},
    lambda v:sp.simplify(sp.pi*sp.Rational(v)**2/4-sp.Rational(9,4)*sp.pi)==0 and sp.Rational(v)>0,
    "substitute each d into pi*d^2/4=9pi/4")

C=lambda n:n*n
mcq("math-m2-05",{"A":2,"B":4,"C":26,"D":52},lambda v:C(14)-C(12)==v,"C(14)-C(12)")
mcq("math-m2-07",{"A":96,"B":88,"C":34,"D":22},lambda v:F(v,2)+8==52,"52 = before/2 + 8")

T=lambda d:F(1,100)*d*d+F(1,5)*d
ans=[10*k for k in range(1,7) if T(10*k)-T(10*(k-1))==9]
grid("math-m2-16",ans,"exhaustive over 6 sections: T(10k)-T(10k-10)=9")
print(json.dumps(out,indent=1))
