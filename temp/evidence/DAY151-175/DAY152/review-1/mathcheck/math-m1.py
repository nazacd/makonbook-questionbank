import json, itertools, math
from fractions import Fraction as F
import sympy as sp
out=[]
x,y,k,v=sp.symbols('x y k v')
def mcq(i,res,method):
    t=[c for c,ok in res.items() if ok]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    out.append({"qid":f"math-m1-{i:02d}","answer":a,"choice_results":{c:bool(o) for c,o in res.items()},"method":method})
def grid(i,vals,method):
    vals=[str(s) for s in vals]
    a=vals[0] if len(vals)==1 else ("none" if not vals else "multiple")
    out.append({"qid":f"math-m1-{i:02d}","answer":a,"choice_results":None,"all_answers":vals,"method":method})

mcq(1,{c:F(s)==F(9,100)*400 for c,s in zip("ABCD",["3.6","36","360","364"])},"9/100*400 exactly")
tri=lambda s:all(s[i]+s[(i+1)%3]>s[(i+2)%3] for i in range(3))
mcq(2,{c:tri(s) for c,s in zip("ABCD",[(5,9,14),(6,7,14),(8,13,20),(9,12,21)])},"strict triangle inequality")
t=sp.symbols('t')
grid(3,sp.solve(sp.Rational(15,60)*t-40,t),"solve (15/60) t = 40")
def height(n):
    h=6
    for _ in range(n): h+=3
    return h
mcq(4,{c:all(f(n)==height(n) for n in range(0,50)) for c,f in zip("ABCD",[lambda n:9*n,lambda n:6*n+3,lambda n:3*n+6,lambda n:3*n-6])},"simulate courses on footing")
cells={(0,0),(1,0),(-1,0),(0,1),(0,-1)}
unit={(4*a+i,4*b+j) for a,b in cells for i in range(4) for j in range(4)}
mcq(5,{c:s==len(unit) for c,s in zip("ABCD",[80,48,20,16])},"count unit squares of 5 tiles")
grid(6,[F(12**2,20)],"H(12)=144/20 = 36/5 (7.2)")
grid(7,[F(2,5)*35+9],"f(35)")
# figure: line through (0,-2),(3,4)
m=F(4-(-2),3); line=lambda X:m*X-2
mcq(8,{c:line(p)==q for c,(p,q) in zip("ABCD",[(20,42),(20,40),(20,38),(20,8)])},"line through figure dots (0,-2),(3,4)")
P=[23,24,25,26,27];Q=[15,20,25,30,35]
mean=lambda d:F(sum(d),len(d)); var=lambda d:sum((z-mean(d))**2 for z in d)/len(d)
mp,mq,vp,vq=mean(P),mean(Q),var(P),var(Q)
mcq(9,{"A":mp==mq and vp<vq,"B":mp==mq and vp>vq,"C":mp==mq and vp==vq,"D":mp<mq and vp==vq},"exact mean and variance")
grid(10,[a for a in range(0,53) if sum(a+2*i for i in range(4))==52],"search front row size")
def nosol(K):
    A=sp.Matrix([[K+1,6],[4,K-1]]); Ab=A.row_join(sp.Matrix([9,6]))
    return A.rank()<Ab.rank()
cands=set(sp.solve((k+1)*(k-1)-24,k))|set(range(-50,51))
S={K for K in cands if nosol(K)}
mcq(11,{c:S==s for c,s in zip("ABCD",[{-5,5},{-1,1},{5},{-5}])},f"rank test; no-solution set {S}")
w=sp.symbols('w',positive=True); W=sp.solve(4*w*w-100,w)
mcq(12,{c:W==[sp.Rational(s)] for c,s in zip("ABCD",["5","25/2","20","25"])},"solve 4w^2=100, w>0")
cnt={n:len(list(itertools.product(range(1,7),repeat=n))) for n in range(1,7)}
mcq(13,{c:all(f(n)==cnt[n] for n in cnt) for c,f in zip("ABCD",[lambda n:6*n,lambda n:6**n,lambda n:n**6,lambda n:n+6])},"enumerate ordered roll lists")
# figure: best-fit line through (0,2),(16,22)
fit=lambda X:F(2)+F(22-2,16)*X
mcq(14,{c:fit(s)==12 for c,s in zip("ABCD",[2,6,8,17])},"best-fit line read from figure (0,2),(16,22)")
grid(15,sp.solve(sp.Eq(3/(x-4),7/(x+8)),x),"solve rational equation")
pts=sp.solve(x**2+7**2-25**2,x); L=max(pts)-min(pts)
mcq(16,{c:L==s for c,s in zip("ABCD",[24,48,50,64])},"chord of radius-25 circle at distance 7")
grid(17,[p for p in range(0,1000) if 8*p-6==90],"search 8p-6=90")
a,b,c=sp.symbols('a b c')
num=sp.expand(sp.cancel((x+2)*(a*x+b+c/(x+2))))
sol=sp.solve(sp.Poly(num-(2*x**2+7*x+9),x).coeffs(),[a,b,c],dict=True)
tot=sum(sol[0].values())
mcq(18,{ch:tot==s for ch,s in zip("ABCD",[2,3,5,8])},f"coefficient match {sol[0]}")
assert 12**2+35**2==37**2
grid(19,[F(35,12)],"figure: tan x = opposite 35 / adjacent 12")
data={20:800,50:1250,80:800}
mcq(20,{c:all(f(F(X))==V for X,V in data.items()) for c,f in zip("ABCD",[lambda X:15*X+500,lambda X:X*X/2,lambda X:X*(100-X),lambda X:X*(100-X)/2])},"test all table rows")
p,q=sp.symbols('p q'); f=lambda z:p*z+q
psol=sp.solve(f(1)+f(5)-26,q)[0]; f3=sp.expand(f(3).subs(q,psol))
mcq(21,{c:f3==s for c,s in zip("ABCD",[13,26,39,78])},"linear f with f(1)+f(5)=26")
beads=lambda n:sum(range(1,n+1))
mcq(22,{c:all(g(n)==beads(n+3)-beads(n) for n in range(1,50)) for c,g in zip("ABCD",[lambda n:6,lambda n:3*n,lambda n:3*n+3,lambda n:3*n+6])},"row-sum difference for n=1..49")
print(json.dumps(out,indent=1,default=str))
