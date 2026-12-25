import json
from fractions import Fraction as F
# enumerate nonnegative integer ball counts satisfying 9a-9m=117
d={a-m for a in range(1000) for m in range(1000) if 9*a-9*m==117}
assert d=={F(117,9)}
s=sorted(str(v) for v in d)
print(json.dumps([{"qid":"math-m2-06","answer":s[0],"choice_results":None,"all_answers":s,"method":"all integer (a,m) with 9a-9m=117 give a-m=13"}]))
