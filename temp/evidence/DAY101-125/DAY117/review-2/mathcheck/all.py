import json, sympy as sp
x=sp.symbols('x',real=True); out=[]
roots=set(sp.solve(3*x**2-21*x,x))
ch={"A":{7},"B":{-7,0},"C":{-7,7},"D":{0,7}}
res={k:set(map(sp.Integer,v))==roots for k,v in ch.items()}
ok=[k for k,v in res.items() if v]
out.append({"qid":"math-m1-19","answer":ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),"choice_results":res,"method":"solve 3x^2-21x=0 and compare full root set to each choice"})
# prism: shared edge 6, the two faces have other edges b, c
b,c=sp.symbols('b c',positive=True)
vals=sorted({2*(6*s[b]+6*s[c]+s[b]*s[c]) for s in sp.solve([6*b-54,6*c-90],[b,c],dict=True)})
out.append({"qid":"math-m2-08","answer":str(vals[0]) if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":[str(v) for v in vals],"method":"other edges from 6b=54, 6c=90; SA=2(6b+6c+bc)"})
print(json.dumps(out,indent=1))
