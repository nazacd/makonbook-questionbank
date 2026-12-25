import json
from fractions import Fraction as F
import sympy as sp
# m1-18: rates per hour, 20 minutes
t=F(20,60); n=24*t+42*t
# m2-22: coordinates (x east, y north); bearings from figure: SA 30 deg E of N, AB 60 deg E of S
d=sp.pi/180
A=(500*sp.sin(30*d),500*sp.cos(30*d))
B=(A[0]+1200*sp.sin(60*d),A[1]-1200*sp.cos(60*d))
SB=sp.sqrt(sp.simplify(sp.expand(B[0]**2+B[1]**2)))
ch={"A":700,"B":100*sp.sqrt(109),"C":1300,"D":1700}
res={k:bool(sp.simplify(SB-v)==0) for k,v in ch.items()}
w=[k for k in res if res[k]]
print(json.dumps([
 {"qid":"math-m1-18","answer":str(n),"choice_results":None,"all_answers":[str(n)],"method":"(24+42) per hour times 1/3 hour, exact"},
 {"qid":"math-m2-22","answer":w[0] if len(w)==1 else ("multiple" if w else "none"),"choice_results":res,"method":"coordinates from bearings, exact distance SB=%s"%SB}]))
