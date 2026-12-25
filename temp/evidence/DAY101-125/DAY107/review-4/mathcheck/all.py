import json
from fractions import Fraction as F
import sympy as sp
out=[]
def mcq(q,choices,test,method):
    res={k:bool(test(v)) for k,v in choices.items()}
    t=[k for k in res if res[k]]
    ans=t[0] if len(t)==1 else ("none" if not t else "multiple")
    out.append({"qid":q,"answer":ans,"choice_results":res,"method":method})
def grid(q,sols,method):
    s=[str(v) for v in sols]
    out.append({"qid":q,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
# figure read: points (0,6), (4,22), (8,38)
m=F(22-6,4); b=F(6)
assert m*8+b==38
mcq("math-m1-04",{"A":F(6),"B":F(15,2),"C":F(9),"D":F(24)},lambda x:m*x+b==30,"line from figure C=4x+6 (thousands), set equal to 30")
x,y=sp.symbols('x y')
S=sp.solve([x*y-42,x*(y+3)-63],[x,y],dict=True)
grid("math-m1-11",sorted({s[x] for s in S}),"solve both area equations")
k=sp.symbols('k')
ks=sp.solve(sp.Eq(-sp.Integer(15)/k,-sp.Rational(5,3)),k)
grid("math-m1-12",[v for K in ks for v in sp.solve(15*0+K*y-1260,y)],"slope -15/k=-5/3 gives k; set x=0")
mcq("math-m1-13",{"A":24,"B":29,"C":39,"D":44},lambda h:2*5+1*h==34,"2*5+h=34")
mcq("math-m1-14",{"A":7,"B":12,"C":64,"D":81},lambda v:v==3**4,"R(3)=3^4")
X=sp.symbols('x')
f=lambda t:sp.Rational(1,2)*t+40
total=f(X)+f(0)
mcq("math-m2-20",{"A":X/2+40,"B":X+40,"C":X+80,"D":X/2+80},lambda g:sp.simplify(g-total)==0,"g(x)=f(x)+f(0), symbolic compare")
print(json.dumps(out,indent=1))
