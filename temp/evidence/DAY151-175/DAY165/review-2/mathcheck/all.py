import json
c={"A":(20,90),"B":(20,120),"C":(90,20),"D":(10,204)}
res={k:h+6*t==210 for k,(t,h) in c.items()}
x=[k for k in res if res[k]]
print(json.dumps([{"qid":"math-m1-06","answer":x[0] if len(x)==1 else ("multiple" if x else "none"),"choice_results":res,"method":"substitute each (t,h) into h+6t=210"}]))
