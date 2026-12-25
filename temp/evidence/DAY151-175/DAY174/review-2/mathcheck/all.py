import json
from fractions import Fraction as F
import sympy as sp
R=[]
def mc(q,res,m):
    t=[k for k,v in res.items() if v]
    R.append({"qid":q,"answer":t[0] if len(t)==1 else ("multiple" if t else "none"),"choice_results":res,"method":m})
def grid(q,sols,m):
    R.append({"qid":q,"answer":str(sols[0]) if len(sols)==1 else ("multiple" if sols else "none"),"choice_results":None,"all_answers":[str(s) for s in sols],"method":m})
d,e=sp.symbols('d e')
V=lambda t:12*t+30
sols=[60-s for s in sp.solve(sp.Eq(V(d),V(60)-84),d) if 5<=s<=80]
grid("math-m1-03",sols,"solve V(d)=V(60)-84, decrease 60-d")
L=sp.symbols('L')
grid("math-m1-05",sp.solve(sp.Eq(L+16-sp.Rational(5,2),sp.Rational(87,2)),L),"L+16-2.5=43.5")
# m1-07: points read from figure
pts={1:3,2:5,3:7,4:9,5:11,6:13,7:15,8:17,9:19}
best=max(n for n,l in pts.items() if l<=14)
mc("math-m1-07",{c:v==best for c,v in zip("ABCD",[6,7,13,15])},"largest singer count whose shortest bench is at most 14 ft (figure)")
def ok(a,b,c):
    # equation must hold for both stated full-box combinations
    return a*10+b*9==c and a*16+b*5==c
mc("math-m1-14",{c:ok(*v) for c,v in zip("ABCD",[(3,2,48),(3,2,58),(2,3,47),(5,8,122)])},"both (10,9) and (16,5) satisfy the equation")
p,q=sp.symbols('p q')
s=sp.solve([p+q-75,2*p+q-105],[p,q],dict=True)
grid("math-m1-18",[t[q] for t in s if t[p]>0 and t[q]>0],"system p+q=75, 2p+q=105")
ch={"A":lambda x:F(3,4)*x,"B":lambda x:x-3,"C":lambda x:x+3,"D":lambda x:F(4,3)*x}
mc("math-m2-05",{c:all(9*f(x)==12*x for x in range(1,100)) for c,f in ch.items()},"9y=12x for all x")
print(json.dumps(R))
