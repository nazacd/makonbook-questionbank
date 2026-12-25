import json
from fractions import Fraction as F
from sympy import symbols, solve, Rational, Abs
out=[]
def grid(q,vals,m):
    u=sorted(set(vals))
    out.append({"qid":q,"answer":str(u[0]) if len(u)==1 else ("none" if not u else "multiple"),"choice_results":None,"all_answers":[str(v) for v in u],"method":m})
# m1-11: r positive whole rows, 5r photos per row, 180 total
grid("math-m1-11",[r for r in range(1,181) if r*(5*r)==180 and 5*r*r==180],"exhaustive search over positive integer rows with r*(5r)=180")
# m1-12: all nonnegative integer sales pairs giving 900, pairs differing by 10 adults
sales=[(a,int(s)) for a in range(76) for s in [F(900-12*a,8)] if s>=0 and s.denominator==1]
grid("math-m1-12",[sf-ss for af,sf in sales for asat,ss in sales if asat-af==10],"enumerate integer (a,s) with 12a+8s=900; difference in s when a rises by 10")
# m1-22
k=symbols('k'); ks=solve(k*4-12,k); assert len(ks)==1
ch={"A":F(30),"B":F(60),"C":F(75),"D":F("187.5")}
res={c:bool(v==ks[0]*25) for c,v in ch.items()}
t=[c for c in res if res[c]]
out.append({"qid":"math-m1-22","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":"solve k*2^2=12, test each choice against k*5^2"})
# m2-13
x=symbols('x'); P,Q,M=2*x-7,5*x+4,4*x-3
sols=solve((P+Q)/2-M,x)
grid("math-m2-13",[abs((Q-P).subs(x,s)) for s in sols],"solve (P+Q)/2=M for x, then |Q-P|")
print(json.dumps(out,indent=1))
