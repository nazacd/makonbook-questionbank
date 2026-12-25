import json
from sympy import Rational as R, sqrt, symbols, solve, simplify
out=[]
# m1-08: c(n)=3.5n+14 is the counter reading; counter not reset before the river
c=lambda n:R(7,2)*n+14
ch={
 "A":c(35)==6,                 # reading is 6 after 35 turns
 "B":c(0)==35,                 # reading is 35 before any turns
 "C":c(6)-c(0)==35,            # distance rolled along river in 6 turns is 35 cm
 "D":c(6)==35,                 # reading is 35 after 6 turns
}
t=[k for k,v in ch.items() if v]
out.append({"qid":"math-m1-08","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":ch,
 "method":"reasoned: c is the counter reading (includes 14 cm from before the river); each claim tested against c, river distance = c(6)-c(0)=21"})
# m2-15: 0.5*sqrt(p+112) - 0.5*sqrt(p) = 2, p>=0
p=symbols('p',nonnegative=True)
f=R(1,2)*sqrt(p+112)-R(1,2)*sqrt(p)-2
sols=[s for s in solve(f,p) if s>=0 and simplify(f.subs(p,s))==0]
brute=[n for n in range(0,100001) if abs(float(f.subs(p,n)) if n<400 else 0.5*(n+112)**.5-0.5*n**.5-2)<1e-12]
assert brute==sols
out.append({"qid":"math-m2-15","answer":str(sols[0]) if len(sols)==1 else ("none" if not sols else "multiple"),"choice_results":None,
 "all_answers":[str(s) for s in sols],"method":"solve 0.5*sqrt(p+112)-0.5*sqrt(p)=2 exactly; integer search agrees"})
print(json.dumps(out,indent=1))
