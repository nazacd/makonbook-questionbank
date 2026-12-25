import json
x,y=40,20
r1=(x+y==60); r2=(x==3*y)
res={"A":r1 and r2,"B":not r1 and not r2,"C":r1 and not r2,"D":r2 and not r1}
t=[k for k in res if res[k]]
print(json.dumps([{"qid":"math-m2-05","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":"evaluate both equations at (40,20) and test each statement"}]))
