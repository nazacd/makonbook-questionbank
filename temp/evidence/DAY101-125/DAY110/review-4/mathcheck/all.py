import json
from fractions import Fraction as F
import sympy as sp
out=[]
def mcq(q,res,method):
    t=[k for k in res if res[k]]
    out.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
d=lambda t:F(34,100)*t
assert d(5)==F(17,10)
# point (5,1.7): t=5 seconds, d=1.7 km
mcq("math-m1-12",{
 "A":False, # claims 5 km takes 1.7 s; model gives d(1.7)!=5
 "B":d(1)==F(17,10),
 "C":False, # duration of audibility is not modeled
 "D":d(5)==F(17,10)},"reasoned: point (t,d)=(5,1.7) means about 1.7 km traveled after 5 s; A swaps quantities, B rate is 0.34 km/s, C audibility not modeled")
assert d(F(17,10))!=5
L=sp.symbols('L')
s=sp.solve(sp.Eq(L/2-L/5,sp.Rational(27,2)),L)
out.append({"qid":"math-m1-22","answer":str(s[0]),"choice_results":None,"all_answers":[str(v) for v in s],"method":"L/2 - L/5 = 13.5"})
S=sp.symbols('s')
total=S+2*S
mcq("math-m2-02",{k:sp.simplify(v-total)==0 for k,v in {"A":S+2,"B":sp.Rational(3,2)*S,"C":2*S,"D":3*S}.items()},"T = s + 2s, symbolic compare")
x=sp.symbols('x')
mean=sp.Add(2*x+11,3*x-2,4*x+9)/3
mcq("math-m2-05",{k:sp.expand(v-mean)==0 for k,v in {"A":3*x+18,"B":9*x+6,"C":3*x+6,"D":9*x+18}.items()},"mean of three expressions, symbolic compare")
print(json.dumps(out,indent=1))
