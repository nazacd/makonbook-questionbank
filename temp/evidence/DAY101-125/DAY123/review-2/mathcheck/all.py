import json
from fractions import Fraction as F
from sympy import symbols, factor_list, rem, solve, simplify
out=[]
def mc(q,res,m):
    t=[k for k,v in res.items() if v]
    out.append(dict(qid=q,answer=t[0] if len(t)==1 else ("none" if not t else "multiple"),choice_results=res,method=m))
def gi(q,sols,m):
    out.append(dict(qid=q,answer=str(sols[0]) if len(sols)==1 else ("none" if not sols else "multiple"),choice_results=None,all_answers=[str(s) for s in sols],method=m))
cost=lambda n:4*n+F(600,n)
# n>60.. cost exceeds cost(10)=100 once 4n>100, so search is exhaustive
gi("math-m1-11",[n for n in range(1,10001) if n!=10 and cost(n)==cost(10)],"exhaustive search over positive integers n != 10")
# model: all (x,y) >= 0 with 100-8x-5y=34
pts=[(F(x,8),F(66-8*F(x,8),5)) for x in range(0,529)]
assert all(100-8*x-5*y==34 for x,y in pts)
x,y=symbols('x y')
true=solve(100-8*x-5*y-34,y)[0]
mc("math-m1-14",{k:simplify(solve(a*x+b*y-c,y)[0]-true)==0 for k,(a,b,c) in dict(A=(5,8,66),B=(8,5,34),C=(8,5,66),D=(8,5,134)).items()},"compare line with 100-8x-5y=34")
p1,p2=5*x**2+35*x,x**2-49
mc("math-m2-15",{k:rem(p1,f,x)==0 and rem(p2,f,x)==0 for k,f in dict(A=x+7,B=x-7,C=5*x,D=5*x+7).items()},"polynomial remainder test")
k,c,p=symbols('k c p')
sols=[]
# f undefined at 4 => 4+c=0
for cv in solve(4+c,c):
    for kv in solve(k/(10+cv)-7,k):
        sols+=[s for s in solve(kv/(p+cv)+3,p) if cv!=0 and kv!=0]
gi("math-m2-22",sols,"c from undefined point, k from f(10)=7, solve f(p)=-3")
print(json.dumps(out,indent=1))
