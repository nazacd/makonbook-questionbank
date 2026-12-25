import json, statistics, random, math, itertools
from fractions import Fraction as F
import sympy as sp
x,y,k,n,f,m,v,E,p,t,h,K=sp.symbols('x y k n f m v E p t h K')
out=[]
def mcq(i,res,method):
    res={c:bool(r) for c,r in res.items()}; T=[c for c,r in res.items() if r]
    out.append({"qid":f"math-m2-{i:02d}","answer":T[0] if len(T)==1 else ("none" if not T else "multiple"),"choice_results":res,"method":method})
def grid(i,vals,method):
    vals=[str(a) for a in vals]
    out.append({"qid":f"math-m2-{i:02d}","answer":vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":vals,"method":method})
def eq(a,b): return sp.simplify(a-b)==0
R=sp.Rational

med=statistics.median([F(a) for a in [30,9,12,41,10,27,24,47,33,21,44,38]])
mcq(1,{c:med==F(s) for c,s in dict(A="22.5",B="25.5",C="28.5",D="33").items()},"median of 12 values")
cost=lambda N:60+4*(N+2)
mcq(2,{c:all(g(N)==cost(N) for N in range(1,50)) for c,g in dict(A=lambda n:4*n+60,B=lambda n:4*n+62,C=lambda n:4*n+68,D=lambda n:64*n+128).items()},"compare with 60+4(n+2) for many n")
mcq(3,{c:10**(a-1)==1000 for c,a in dict(A=3,B=4,C=100,D=101).items()},"substitute")
d=sp.solve(x-8-3,x)[0]-sp.solve(x+8-3,x)[0]
mcq(4,{c:d==a for c,a in dict(A=6,B=8,C=11,D=16).items()},"solve both, subtract")
vals=[F(i,2) for i in range(-30,31) if i]
pairs=[(a,b) for a in vals for b in vals if a<b]
mcq(5,{c:all(g(a,b) for a,b in pairs) for c,g in dict(A=lambda a,b:-3*a<-3*b,B=lambda a,b:a*a<b*b,C=lambda a,b:1/a>1/b,D=lambda a,b:a-7<b-7).items()},"exhaustive counterexample search (D is also an order-preserving identity)")
mcq(6,{c:3*F(s)+2*(F(s)+1)==47 for c,s in dict(A="8.8",B="9",C="9.8",D="10").items()},"3p+2(p+1)=47")
N=120; grid(7,[F(N,8)+2],"counselors 120/8 plus 2 cooks")
tab={0:0,1:35,2:60,3:75}; grid(8,[F(tab[3]-tab[1],2)],"average rate of change")
def c9(K_):
    s=sp.solve([4*x+3*y-K_-9,x+2*y-K_+3],[x,y]); return s[x]==s[y]
mcq(9,{c:c9(a) for c,a in dict(A=3,B=6,C=12,D=21).items()},"solve system for each k")
A=sp.atan(R(7,24)); tb=sp.tan(sp.pi/2-A)
mcq(10,{c:abs(sp.N(tb-a,50))<1e-40 for c,a in dict(A=R(24,7),B=R(24,25),C=R(17,24),D=R(7,24)).items()},"tan of complement")
ch=dict(A=lambda E,m:sp.sqrt(E/(2*(m+10))),B=lambda E,m:sp.sqrt(2*E/(m+10)),C=lambda E,m:2*sp.sqrt(E/(m+10)),D=lambda E,m:sp.sqrt(2*E/m-10))
def c11(g):
    for M in [1,5,50,70]:
        for V in [1,2,7]:
            En=R(1,2)*(M+10)*V**2
            if not eq(g(En,sp.Integer(M)),V): return False
    return True
mcq(11,{c:c11(g) for c,g in ch.items()},"substitute E from known m,v")
dots={1:.913,2:.830,3:.751,4:.676,5:.605,6:.538,7:.474,8:.415,9:.360,10:.308}  # read from figure
sm=min(s for s,q in dots.items() if q<0.5)
mcq(12,{c:sm==a for c,a in dict(A=3,B=5,C=6,D=7).items()},"first plotted dot below 0.5 (read from figure)")
mins=F(40*5)*(F("4.2")-F("1.2"))/F("2.5")/60
mcq(13,{c:mins==a for c,a in dict(A=240,B=25,C=10,D=4).items()},"volume / rate / 60")
random.seed(1)
counts=set()
for _ in range(2000):
    a=-F(random.randint(1,500),random.randint(1,50)); b=F(random.randint(-500,500),random.randint(1,20))
    c=11-a*16+4*b
    D=b*b-4*a*c
    counts.add(2 if D>0 else 1 if D==0 else 0)
mcq(14,{"A":counts=={2},"B":counts=={1},"C":counts=={0},"D":len(counts)>1},"a<0 with f(-4)=11>0 forces positive discriminant; random search")
def tot(F_,rows): return sum(F_+2*i for i in range(rows))
ch=dict(A=lambda f,n:2*n*(f+4*n-1),B=lambda f,n:2*n*(f+4*n-2),C=lambda f,n:2*n*(f+n-1),D=lambda f,n:2*n*(f+4*n))
mcq(15,{c:all(g(a,b)==tot(a,3*b)-tot(a,b) for a in range(1,15) for b in range(1,15)) for c,g in ch.items()},"row-by-row sums")
mcq(16,{"A":False,"B":True,"C":False,"D":False},"reasoned: sampling variability explains differing means of random samples")
pts=[(-3,2),(5,8)]
mcq(17,{c:all(g(a,b) for a,b in pts) for c,g in dict(A=lambda x,y:4*x-3*y==-18,B=lambda x,y:3*x-4*y==17,C=lambda x,y:3*x-4*y==-17,D=lambda x,y:3*x+4*y==-1).items()},"both points on line")
# alternate interior angle CAB = x+20; CA=CB so CBA = x+20
sols=[s for s in sp.solve(2*x+2*(x+20)-180,x) if s>0]
grid(18,sols,"parallel lines and isosceles triangle angle sum")
b=sp.symbols('b',positive=True)
B=[s for s in sp.solve((b-9)**2+12**2-13**2,b) if s>9]
grid(19,[R(1,2)*(9+s)*12 for s in B],"bottom base from right triangle 12,13")
ys=sp.symbols('ys',real=True)
disc=sp.discriminant(x**2+10*x+ys**2-14*ys+58,x)
grid(20,[max(sp.solve(disc,ys))],"max y with real x")
mcq(21,{c:sp.simplify(100*2**(R(s)/5)-3200*R(1,2)**(R(s)/5))==0 for c,s in dict(A="25/2",B="15",C="25",D="50").items()},"equate exponentials")
s=sp.solve(sp.Poly(x**3-(x-2)**3-(6*(x-h)**2+K),x).coeffs(),[h,K],dict=True)
grid(22,[d_[h]+d_[K] for d_ in s],"match coefficients of x^3-(x-2)^3")
print(json.dumps(out,indent=1))
