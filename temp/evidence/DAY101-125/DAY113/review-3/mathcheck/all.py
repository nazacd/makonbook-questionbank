import json
from sympy import symbols, solve, Eq
out=[]
def mc(q,r,m):
    w=[k for k in r if r[k]]
    out.append(dict(qid=q,answer=w[0] if len(w)==1 else ("multiple" if w else "none"),choice_results=r,method=m))
# m1-04: guess fixed at 64, penalty 21 = distance to actual count n; solutions are candidate actual counts
sols=[n for n in range(0,1000) if abs(n-64)==21]; assert sols==[43,85]
mc("math-m1-04",dict(A=False,B=False,C=True,D=False),"reasoned: guess (64) and penalty (21) are given; unknown n is the actual count, solutions 43 and 85")
c,w=symbols('c w')
h=solve([Eq(c+2*w,78),Eq(c,w)],[c,w])[c]
mc("math-m1-08",{k:bool(h==v) for k,v in dict(A=26,B=39,C=52,D=78).items()},"solve c+2w=78 with c=w")
# m2-02: read from figure at day 5: refrigerated 40, room 10
diff=40-10
mc("math-m2-02",{k:diff==v for k,v in dict(A=5,B=10,C=30,D=40).items()},"figure values at t=5: 40-10")
print(json.dumps(out))
