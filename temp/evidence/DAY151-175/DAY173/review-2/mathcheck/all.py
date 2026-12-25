import json
from fractions import Fraction as F
import sympy as sp
R=[]
def mc(q,res,m):
    t=[k for k,v in res.items() if v]
    R.append({"qid":q,"answer":t[0] if len(t)==1 else ("multiple" if t else "none"),"choice_results":res,"method":m})
x=sp.symbols('x')
mean=(4*x+8*(x-9))/12
ch={"A":x-sp.Rational(3,4),"B":x-3,"C":x-sp.Rational(9,2),"D":x-6}
mc("math-m1-10",{c:sp.expand(e-mean)==0 for c,e in ch.items()},"mean of 4 strips x and 8 strips x-9")
a=F("14.2")
data={"A":("13.5","0.9"),"B":("15.1","0.7"),"C":("14.9","0.8"),"D":("12.8","1.5")}
mc("math-m1-13",{c:not(abs(a-F(m))<=F(e)) for c,(m,e) in data.items()},"true = actual mean outside sample mean +/- margin")
mc("math-m1-16",{c:v+10==3*v for c,v in zip("ABCD",[5,15,20,30])},"t+10=3t")
print(json.dumps(R))
