import json
A=lambda s:6*s**2
dec=A(30)-A(20)
res={k:v==dec for k,v in {"A":600,"B":3000,"C":5400,"D":7800}.items()}
w=[k for k in res if res[k]]
print(json.dumps([{"qid":"math-m2-18","answer":w[0] if len(w)==1 else ("multiple" if w else "none"),"choice_results":res,"method":"A(30)-A(20)=%d"%dec}]))
