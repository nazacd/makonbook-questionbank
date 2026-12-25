import json
from sympy import symbols, solve, Rational as R, acos, sin, simplify
out=[]
t=symbols('t')
sols=solve(2*13+3*t-62,t)
sols=[s for s in sols if s>=0]
out.append({"qid":"math-m1-12","answer":str(sols[0]) if len(sols)==1 else "none","choice_results":None,"all_answers":[str(s) for s in sols],"method":"substitute h=13 into 2h+3t=62 and solve for t"})
theta=acos(R(8,17))
height=simplify(68*sin(theta))
ch={"A":R(255,2),"B":R(60),"C":R(36),"D":R(32)}
res={k:bool(simplify(v-height)==0) for k,v in ch.items()}
ok=[k for k in res if res[k]]
out.append({"qid":"math-m2-17","answer":ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),"choice_results":res,"method":"height = 68*sin(acos(8/17)), tube is the hypotenuse"})
print(json.dumps(out,indent=1))
