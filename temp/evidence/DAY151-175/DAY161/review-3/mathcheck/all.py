import json
from fractions import Fraction as F
import sympy as sp
R=[]
def mcq(q,res,method):
    t=[k for k,v in res.items() if v]
    R.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def grid(q,sols,method):
    s=[str(x) for x in sols]
    R.append({"qid":q,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
t=sp.symbols("t")
fs=dict(A=6*t-42,B=6*t+42,C=-6*t+42,D=-6*t-42)
mcq("math-m1-18",{k:bool(f.subs(t,0)<0 and sp.diff(f,t)>0) for k,f in fs.items()},"need r(0)<0 and positive constant rate")
b,m=sp.symbols("b m")
s=sp.solve([3*b+2*m-215,7*b+6*m-515],[b,m])
mcq("math-m1-21",{k:s[b]+s[m]==v for k,v in dict(A=10,B=65,C=75,D=85).items()},"solve system, b+m")
def ok(c):
    a=F(120)/c; l=F(120)/(c+F(1,2))
    return a-l==12
mcq("math-m1-22",{k:ok(F(v)) for k,v in dict(A="2",B="2.5",C="5",D="10").items()},"120/c - 120/(c+0.5) = 12")
before=F(25,100)*60
grid("math-m2-01",[(before+6)/60*100],"15+6 of 60 as a percent")
# canoes c, kayaks c+3
c=[c for c in range(0,20) if 36*c+24*(c+3)+18==330]
assert len(c)==1; c=c[0]
e=330-24*(c+c+3)
mcq("math-m2-10",{k:e==v for k,v in dict(A=18,B=30,C=48,D=66).items()},"solve canoe count, replace with kayaks")
sin=sp.Rational(720,26*30); cos=sp.sqrt(1-sin**2)
mcq("math-m2-17",{k:sp.simplify(cos-v)==0 for k,v in dict(A=sp.Rational(5,13),B=sp.Rational(5,12),C=sp.Rational(13,15),D=sp.Rational(12,13)).items()},"area = ab sin(theta), acute cos")
mcq("math-m2-19",{k:(3*x+y==17) and not (x-2*y==1) for k,(x,y) in dict(A=(3,1),B=(5,2),C=(4,5),D=(5,4)).items()},"first true, second false")
print(json.dumps(R,indent=1))
