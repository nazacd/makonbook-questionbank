import json
from fractions import Fraction as F
a=F(180-52,4)
assert 52+4*a==180
v=lambda n:n*(n+5)
d=v(12)-v(11)
print(json.dumps([{"qid":q,"answer":str(x),"choice_results":None,"all_answers":[str(x)],"method":m} for q,x,m in [("math-m1-02",a,"five angles on a straight edge sum to 180"),("math-m2-03",d,"V(12)-V(11)")]]))
