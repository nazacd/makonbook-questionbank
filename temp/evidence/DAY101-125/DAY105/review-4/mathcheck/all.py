import json
sols=[r for r in range(0,100) if 3**r==243]
assert len(sols)==1
print(json.dumps([{"qid":"math-m1-16","answer":str(sols[0]),"choice_results":None,"all_answers":[str(s) for s in sols],"method":"exhaustive search of 3^r=243 (strictly increasing, unique)"}]))
