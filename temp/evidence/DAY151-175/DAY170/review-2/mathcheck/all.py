import json
import sympy as sp
def pick(r):
    w=[k for k in r if r[k]]
    return w[0] if len(w)==1 else ("multiple" if w else "none")
out=[]
p=sp.symbols('p')
prices=[s for s in sp.solve(sp.Eq(p*(40-2*p),150),p) if 0<s<20]
assert len(prices)==2
jars=40-2*max(prices)
r={k:bool(v==jars) for k,v in {"A":5,"B":10,"C":15,"D":30}.items()}
out.append({"qid":"math-m1-18","answer":pick(r),"choice_results":r,"method":"p(40-2p)=150 gives prices %s; jars at higher price %s"%(prices,jars)})
r={k:bool(sp.simplify(70*sp.sqrt(m)-56*sp.sqrt(m+9))==0) for k,m in {"A":45,"B":36,"C":25,"D":16}.items()}
out.append({"qid":"math-m1-20","answer":pick(r),"choice_results":r,"method":"substitute each mass into 70sqrt(m)=56sqrt(m+9)"})
s,d,k=sp.symbols('s d k')
sols=sp.solve(sp.Eq(15*(s+1)+5*(d-k),90).subs(d,(90-15*s)/sp.Integer(5)),k)
out.append({"qid":"math-m2-06","answer":str(sols[0]),"choice_results":None,"all_answers":[str(x) for x in sols],"method":"solve for decrease k when s increases by 1"})
w,q=sp.symbols('w q')
sol=sp.solve([4*w+3*q-270,2*w+3*q-150],[w,q],dict=True)
v=[str(x[w]+x[q]) for x in sol]
out.append({"qid":"math-m2-10","answer":v[0],"choice_results":None,"all_answers":v,"method":"solve linear system %s"%sol[0]})
print(json.dumps(out))
