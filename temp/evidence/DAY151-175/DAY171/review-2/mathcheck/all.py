import json
from fractions import Fraction as F
import sympy as sp
res=[]
def mcq(q,fn,method):
    r={k:bool(fn(k)) for k in "ABCD"}
    t=[k for k in r if r[k]]
    res.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":r,"method":method})
def grid(q,sols,method):
    s=[str(v) for v in sols]
    res.append({"qid":q,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})

# figure: line (0,200)-(8,1000)
d=lambda t:200+100*t
t=sp.symbols("t")
a=sp.solve(sp.Eq(200+100*t,500),t)[0]; b=sp.solve(sp.Eq(200+100*t,800),t)[0]
I={"A":(0,3),"B":(3,6),"C":(5,8),"D":(6,8)}
mcq("math-m1-01",lambda k:I[k]==(a,b),"times when d=500 and d=800")
area=144*sp.pi-7*9*sp.pi
mcq("math-m1-13",lambda k:sp.simplify({"A":63,"B":81,"C":123,"D":135}[k]*sp.pi-area)==0,"144pi-7*9pi (7 radius-3 circles fit in radius 9)")
# each situation: (blue per card, white per card, total, unit of total)
S={"A":(10,6,150,"buttons"),"B":(6,10,150,"cards"),"C":(6,10,150,"buttons"),"D":(6,6+10,150,"buttons")}
def t14(k):
    p,q,T,u=S[k]
    for x in range(0,30):
        for y in range(0,30):
            sit=(p*x+q*y==T) if u=="buttons" else (x+y==T)
            if sit!=(6*x+10*y==150): return False
    return True
mcq("math-m1-14",t14,"compare solution sets of each situation with 6x+10y=150")
# dot values read from figure
p=dict(zip(range(1,11),[.913,.830,.751,.676,.605,.538,.474,.415,.360,.308]))
least=min(n for n in p if p[n]<0.5)
mcq("math-m2-12",lambda k:{"A":3,"B":5,"C":6,"D":7}[k]==least,"first dot below 0.5 read from figure")
n,k_=sp.symbols("n k")
ks=sp.solve(sp.Poly(sp.together(k_/(2*n+1)-k_/(2*n+3)-sp.Integer(180)/((2*n+1)*(2*n+3))).as_numer_denom()[0],n).coeffs(),[k_],dict=True)
assert len(ks)==1
grid("math-m2-22",[sum(F(180,(2*i+1)*(2*i+3)) for i in range(1,7))],"exact sum n=1..6, k=%s"%ks[0][k_])

print(json.dumps(res,indent=1))
