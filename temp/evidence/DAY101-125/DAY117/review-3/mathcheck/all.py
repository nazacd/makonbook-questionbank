import json
from fractions import Fraction as F
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    return {"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":m}
B0=F(400000)
steps={"A":lambda b:b+20000,"B":lambda b:b-16000,"C":lambda b:b+F(5,100)*B0,"D":lambda b:b+F(5,100)*b}
res={}
for k,f in steps.items():
    s=[B0]
    for i in range(20): s.append(f(s[-1]))
    ratios={s[i+1]/s[i] for i in range(20)}
    res[k]=len(ratios)==1 and ratios!={1}
out=[mcq("math-m1-19",res,"simulate 20 years; exponential iff constant ratio not equal to 1")]
total=12*6
out.append(mcq("math-m2-15",{k:8*v==total for k,v in dict(A=4,B=9,C=10,D=12).items()},"8p=12*6"))
print(json.dumps(out))
