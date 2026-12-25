import json
import sympy as sp
x,w,t=sp.symbols('x w t')
q={i['qid']:i for i in json.load(open('/home/user/makonbook-questionbank/work/DAY115r1/in/mathcheck/all.json'))}
def pick(res):
    ok=[k for k,v in res.items() if v]
    return ok[0] if len(ok)==1 else ('multiple' if ok else 'none')
out=[]
target=4*x*w+6*x*(w-35)
ch={'A':10*x*w-35*x,'B':10*x*w-210,'C':10*x*w-210*x,'D':10*x*w+210*x}
r={k:sp.expand(v-target)==0 for k,v in ch.items()}
out.append({"qid":"math-m1-02","answer":pick(r),"choice_results":r,"method":"symbolic expansion of each choice minus the given expression"})
E=sp.Rational(3,2)*t*(14-t)
# set time: first positive time after rising at which elevation returns to 0
setting=min(s for s in sp.solve(E,t) if s>0)
ch={'A':sp.Integer(7),'B':sp.Integer(14),'C':sp.Integer(21),'D':sp.Rational(147,2)}
r={k:bool(E.subs(t,v)==0 and v==setting and all(E.subs(t,v*sp.Rational(i,1000))>0 for i in range(1,1000))) for k,v in ch.items()}
out.append({"qid":"math-m1-14","answer":pick(r),"choice_results":r,"method":"first positive zero of E(t), with E>0 on the whole interval before it"})
assert {o['qid'] for o in out}==set(q)
print(json.dumps(out,indent=1))
