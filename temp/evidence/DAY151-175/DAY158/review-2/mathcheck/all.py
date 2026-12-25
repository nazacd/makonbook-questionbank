import json, sympy as sp
out=[]
d=sp.symbols('d',positive=True)
sols=sp.solve(sp.Eq(sp.pi*d/4,6*sp.pi),d)
out.append({"qid":"math-m1-19","answer":str(sols[0]) if len(sols)==1 else "multiple","choice_results":None,"all_answers":[str(s) for s in sols],"method":"arc between adjacent of 4 equally spaced points = pi*d/4 = 6pi"})
# f(3)f(-3)=49 with a,b>0; test each y-intercept over many b
a=sp.symbols('a',positive=True)
bs=[sp.Rational(1,3),sp.Rational(1,2),1,2,sp.Rational(7,3),10]
ch={"A":sp.Integer(49),"B":sp.Rational(49,2),"C":sp.Integer(7),"D":sp.Integer(1)}
res={k:all((v*b**3)*(v*b**-3)==49 for b in map(sp.sympify,bs)) for k,v in ch.items()}
# completeness: all positive a satisfying the condition
roots=sp.solve(sp.Eq((a*2**3)*(a*sp.Rational(1,2**3)),49),a)
assert roots==[7]
t=[k for k in res if res[k]]
out.append({"qid":"math-m2-09","answer":t[0] if len(t)==1 else ("multiple" if t else "none"),"choice_results":res,"method":"f(0)=a; test a=choice in f(3)f(-3)=49 for several b>0; only a=7 solves"})
print(json.dumps(out))
