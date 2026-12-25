import json
from fractions import Fraction as F
import sympy as sp
def pick(r):
    w=[k for k in r if r[k]]
    return w[0] if len(w)==1 else ("multiple" if w else "none")
out=[]
r={k:sp.simplify(10*sp.sin(sp.pi*v/180)-5)==0 and 0<v<90 for k,v in {"A":60,"B":45,"C":30,"D":15}.items()}
r={k:bool(v) for k,v in r.items()}
out.append({"qid":"math-m1-17","answer":pick(r),"choice_results":r,"method":"10*sin(angle)=5 vertical leg over hypotenuse"})
# m1-18: points read from figure image
x=sp.symbols('x')
def line(p,q): return p[1]+sp.Rational(q[1]-p[1],q[0]-p[0])*(x-p[0])
tested=line((0,10),(12,70)); untested=line((0,60),(12,0))
sols=sp.solve(sp.Eq(tested,untested),x)
vals=[str(tested.subs(x,s)) for s in sols]
out.append({"qid":"math-m1-18","answer":vals[0],"choice_results":None,"all_answers":vals,"method":"intersection of lines read from graph, at x=%s"%sols[0]})
# m2-10: enumerate whole-number census ages
pairs=[(7*s,s) for s in range(1,200) if 7*s+10==3*(s+10)]
ans=set()
for m,s in pairs:
    diff=m-s
    ans|={a for a in range(diff,300) if a==2*(a-diff)}
r={k:v in ans for k,v in {"A":70,"B":60,"C":45,"D":30}.items()}
out.append({"qid":"math-m2-10","answer":pick(r),"choice_results":r,"method":"census ages %s; twice-as-old age %s"%(pairs,sorted(ans))})
# m2-13
b=sp.symbols('b')
sols=[s for s in sp.solve(sp.Eq(6/(24-b)-6/b,sp.Rational(3,8)),b) if 0<s<24]
out.append({"qid":"math-m2-13","answer":str(sols[0]),"choice_results":None,"all_answers":[str(s) for s in sols],"method":"6/(24-b)-6/b=3/8 with 0<b<24"})
print(json.dumps(out))
