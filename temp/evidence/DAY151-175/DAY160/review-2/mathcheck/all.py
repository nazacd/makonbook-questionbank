import json
ineq={"A":lambda y:y>45,"B":lambda y:y>45+y,"C":lambda y:y>45-y,"D":lambda y:45-y>y}
res={k:all(f(y)==(y>45-y) for y in range(0,46)) for k,f in ineq.items()}
t=[k for k in res if res[k]]
print(json.dumps([{"qid":"math-m2-02","answer":t[0] if len(t)==1 else ("multiple" if t else "none"),"choice_results":res,"method":"for every y=0..45 compare inequality truth with yes > no (no=45-y)"}]))
