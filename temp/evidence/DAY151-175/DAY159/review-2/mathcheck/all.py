import json
eqs={"A":lambda x,y:x+2*y==50,"B":lambda x,y:2*x-y==50,"C":lambda x,y:2*x+y==50,"D":lambda x,y:x+y==50}
res={k:all(f(x,50-2*x) for x in range(0,26)) for k,f in eqs.items()}
t=[k for k in res if res[k]]
print(json.dumps([{"qid":"math-m2-15","answer":t[0] if len(t)==1 else ("multiple" if t else "none"),"choice_results":res,"method":"test each equation on y=50-2x for every x=0..25"}]))
