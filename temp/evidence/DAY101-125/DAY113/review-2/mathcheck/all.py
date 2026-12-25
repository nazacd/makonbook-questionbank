import json
from fractions import Fraction as F
out=[]
# m1-07: linear price through (4, 9.50) with slope 1.75
price=lambda w:F("9.50")+F("1.75")*(w-4)
v=price(10)
s=str(v.numerator) if v.denominator==1 else str(float(v))
out.append({"qid":"math-m1-07","answer":s,"choice_results":None,"all_answers":[s],"method":"exact linear model 9.50+1.75*(10-4)"})
# m2-03: (x,y)=(7,5), x = quarts matte, y = quarts gloss, 95x+110y=1215
x,y=7,5
assert 95*x+110*y==1215
# each choice as (quantity unit, matte value, gloss value)
claims={"A":("area",7,5),"B":("quarts",5,7),"C":("quarts",7,5),"D":("coverage",7,5)}
def ok(kind,m,g):
    if kind=="quarts": return (m,g)==(x,y) and 95*m+110*g==1215
    if kind=="area": return m+g==1215   # areas covered would have to total 1215 sq ft
    return (m,g)==(95,110)              # per-quart coverage is given by the coefficients
res={k:ok(*c) for k,c in claims.items()}
hit=[k for k,val in res.items() if val]
out.append({"qid":"math-m2-03","answer":hit[0] if len(hit)==1 else ("none" if not hit else "multiple"),"choice_results":res,"method":"reasoned: x,y are quarts and 95,110 are coverage per quart; each choice checked against 95x+110y=1215"})
print(json.dumps(out,indent=1))
