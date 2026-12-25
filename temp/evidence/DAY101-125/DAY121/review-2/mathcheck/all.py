import json
from fractions import Fraction as F
import sympy as sp
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    return dict(qid=q,answer=t[0] if len(t)==1 else ("none" if not t else "multiple"),choice_results=res,method=m)
def grid(q,sols,m):
    return dict(qid=q,answer=str(sols[0]) if len(sols)==1 else ("none" if not sols else "multiple"),choice_results=None,all_answers=[str(s) for s in sols],method=m)
out=[]
s=sp.sqrt(49); per=2*(2*s+s)
out.append(mcq("math-m1-13",{k:per==v for k,v in dict(A=28,B=42,C=56,D=98).items()},"2s by s rectangle perimeter"))
w_,g,n=sp.symbols('w g n')
e=sp.Poly(n*w_+(n-1)*g-(4*n-sp.Rational(3,2)),n)
sols=sp.solve(e.coeffs(),[w_,g],dict=True)
out.append(grid("math-m1-16",[d[w_] for d in sols],"match n*w+(n-1)*g = 4n-1.5 for all n"))
x=sp.symbols('x',positive=True)
t=sp.sqrt((6*x)**2+(18*x)**2)
ex=dict(A=6*x*sp.sqrt(10),B=12*x*sp.sqrt(2),C=24*x,D=36*x*sp.sqrt(10))
out.append(mcq("math-m1-18",{k:sp.simplify(v-t)==0 for k,v in ex.items()},"symbolic equivalence, x>0"))
h=sp.symbols('h')
out.append(grid("math-m2-03",[sp.nsimplify((sp.Rational(1,4)*(h-6)**2+sp.Rational(1,2)).subs(h,0))],"evaluate d(0)"))
sols={a-m for m in range(0,500) for a in range(0,600) if 9*a-9*m==117}
out.append(grid("math-m2-06",sorted(sols),"all nonnegative integer solutions give a-m"))
ang=dict(P=48,Q=75,R=57)
L={k:sp.N(sp.sin(v*sp.pi/180),50) for k,v in ang.items()}
side=dict(QR=L['P'],PR=L['Q'],PQ=L['R'])
ch=dict(A="PQ PR QR",B="QR PR PQ",C="PR PQ QR",D="QR PQ PR")
def ok(o):
    a,b,c=o.split(); return bool(side[a]>side[b]>side[c])
out.append(mcq("math-m2-11",{k:ok(v) for k,v in ch.items()},"law of sines side lengths"))
print(json.dumps(out,indent=1))
