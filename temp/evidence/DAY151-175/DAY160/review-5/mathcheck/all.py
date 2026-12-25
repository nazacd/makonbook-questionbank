import json, sympy as sp
q=json.load(open('/home/user/makonbook-questionbank/work/DAY160r4/in/mathcheck/all.json'))
out=[]
c,k=sp.symbols('c k')
M=(11*c+3*k)/(c+3)
for it in q:
    assert it['qid']=='math-m1-22'
    ks=sp.solve(sp.Eq(M.subs(c,9),sp.Rational(27,2)),k)
    assert len(ks)==1
    sols=sp.solve(sp.Eq(M.subs(k,ks[0]),12),c)
    sols=[s for s in sols if s.is_integer and s>=0]
    out.append({"qid":it['qid'],"answer":str(sols[0]) if len(sols)==1 else "multiple","choice_results":None,"all_answers":[str(s) for s in sols],"method":"solve M(9)=27/2 for k (=%s), then M(c)=12 for c"%ks[0]})
print(json.dumps(out,indent=1))
