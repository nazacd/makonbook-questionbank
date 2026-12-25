import json, math
from fractions import Fraction as F
from sympy import symbols, solve, Eq, Rational as R, sqrt, simplify, expand
out=[]
def mc(q,r,m):
    w=[k for k in r if r[k]]
    out.append(dict(qid=q,answer=w[0] if len(w)==1 else ("multiple" if w else "none"),choice_results=r,method=m))
c,e,w,g,d=symbols('c e w g d')
tot=c+R(7,4)*c+R(5,2)*c
mc("math-m1-02",{k:simplify(tot-v*c)==0 for k,v in dict(A=R(21,4),B=R(35,8),C=R(17,4),D=R(13,6)).items()},"sum c+7c/4+5c/2")
ratio=F(6,96-6)
mc("math-m1-05",{k:ratio==F(a,b) for k,(a,b) in dict(A=(1,15),B=(1,16),C=(1,90),D=(15,1)).items()},"6:(96-6)")
# m1-14: compare each equation's solution set with the true model over a grid
ch=dict(A=lambda e,w:12*e+8*w==256,B=lambda e,w:8*e+12*w+20==236,C=lambda e,w:12*e+8*w+20==236,D=lambda e,w:20*(e+w)+20==236)
truth=lambda e,w:12*e+8*w+20==236
pts=[(a,b) for a in range(60) for b in range(60)]
mc("math-m1-14",{k:all(f(*p)==truth(*p) for p in pts) for k,f in ch.items()},"equation solution set matches 12e+8w+20=236")
def rows(r): return 16*r+12==18*r-10
mc("math-m1-17",{k:rows(v) for k,v in dict(A=1,B=11,C=22,D=188).items()},"substitute each r into both equations")
months=(F(320)*F(105,100)-F(320)*F(90,100))/F(3,2)
assert months.denominator==1
out.append(dict(qid="math-m1-20",answer=str(months),choice_results=None,all_answers=[str(months)],method="336-1.5m=288"))
# m2-14: duck fraction p satisfies 0.88(1-p)+1.08p=1.03
mc("math-m2-14",{k:F(88,100)*(1-p)+F(108,100)*p==F(103,100) for k,p in dict(A=F(1,4),B=F(2,5),C=F(3,5),D=F(3,4)).items()},"weighted percent change")
chord=2*sqrt(25**2-(25-10)**2)
mc("math-m2-17",{k:simplify(chord-v)==0 for k,v in dict(A=10*sqrt(21),B=40,C=30,D=20).items()},"chord at distance 25-10 from center, radius 25")
print(json.dumps(out))
