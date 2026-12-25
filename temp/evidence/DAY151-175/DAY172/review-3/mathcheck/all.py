import json
b=lambda n:3*2**n
first=next(n for n in range(1,1000) if b(n)>40)
ch={"A":4,"B":5,"C":7,"D":14}
res={k:v==first for k,v in ch.items()}
ok=[k for k in res if res[k]]
print(json.dumps([{"qid":"math-m1-12","answer":ok[0] if len(ok)==1 else ("multiple" if ok else "none"),"choice_results":res,"method":"search positive integers for first n with 3*2^n > 40"}]))
