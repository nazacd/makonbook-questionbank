import json
from fractions import Fraction as F
import sympy as sp

x,a,k,s,t=sp.symbols('x a k s t')
out=[]
def mcq(q,res,method):
    true=[c for c,v in res.items() if v]
    ans=true[0] if len(true)==1 else ('none' if not true else 'multiple')
    out.append({"qid":"math-m1-%02d"%q,"answer":ans,"choice_results":res,"method":method})
def grid(q,vals,method):
    vals=[str(v) for v in vals]
    ans=vals[0] if len(vals)==1 else ('none' if not vals else 'multiple')
    out.append({"qid":"math-m1-%02d"%q,"answer":ans,"choice_results":None,"all_answers":vals,"method":method})
def sols(e,v=x): return set(sp.solve(e,v))

# 1
true=sols(sp.Eq(sp.Rational(1,4)*(9+17+x+12),14))
eqs={"A":sp.Eq(38+x,14),"B":sp.Eq((38+x)/4,14),"C":sp.Eq((38+x)/3,14),"D":sp.Eq(sp.Rational(38,4)+x,14)}
mcq(1,{c:sols(e)==true for c,e in eqs.items()},"solution set of each equation vs mean-of-four condition")
# 2
g=sp.solve([a*36+5-23,a*36+5-k],[a,k],dict=True)
grid(2,[d[k] for d in g],"solve 36a+5=23 and 36a+5=k")
# 3
grid(3,[r+d for r in [9] for d in range(0,1000) if F(r,1)*7==3*d],"search dry days with 9:d = 3:7")
# 4
r=sp.Symbol('r',nonnegative=True)  # r = sqrt(x)
real=set(v**2 for v in sp.solve(r+9-4,r))
mcq(4,{"A":real=={-5},"B":real==set(),"C":real=={25},"D":real=={-5,5}},"substitute r=sqrt(x)>=0")
# 5
deg=t*360/(2*sp.pi)
mcq(5,{c:sp.simplify(e-deg)==0 for c,e in {"A":sp.pi*t/180,"B":180*t,"C":360*t/sp.pi,"D":180*t/sp.pi}.items()},"2*pi rad = 360 deg")
# 6
(v,)=sols(sp.Eq(-3*(x-1),-12))
mcq(6,{c:-3*v==n for c,n in {"A":-15,"B":-12,"C":4,"D":5}.items()},"solve then evaluate -3x")
# 7
fall,spring=F(135,100),F(1)
mcq(7,{"A":fall==spring*(1+F(135,10000)),"B":fall==spring*(1+F(135,100)),"C":fall==spring*(1+F(35,100)),"D":spring==fall*F(135,100)},"reasoned: compare f=1.35s at s=1 with each percent statement")
# 8 figure: angle A=angle D, angle B=angle E, AB=DE, AC=13, BC=15 -> ASA, A<->D, B<->E, C<->F
corr={'A':'D','B':'E','C':'F'}
sides={frozenset('AC'):13,frozenset('BC'):15}
grid(8,[n for p,n in sides.items() if frozenset(corr[c] for c in p)==frozenset('EF')],"figure read; ASA correspondence gives EF=BC")
# 9
mcq(9,{c:sp.solveset(sp.Eq(n*x,7),x,sp.S.Reals)==sp.S.EmptySet for c,n in {"A":-7,"B":-1,"C":0,"D":7}.items()},"solveset kx=7 for each k")
# 10 figure points (0,80),(30,40),(60,20): exponential y=80*(1/2)**(x/30)
y=lambda m:80*F(1,2)**(m//30)
assert (y(0),y(30),y(60))==(80,40,20)
hrs=[0,60,120,180]
def all_(f): return all(f(y(m),y(m+60)) for m in hrs)
mcq(10,{"A":all_(lambda p,q:q==p*F(1,60)),"B":all_(lambda p,q:q==p/2),"C":all_(lambda p,q:q==p-60),"D":all_(lambda p,q:q==p/4)},"figure read; halving every 30 min, compare hourly change")
# 11
given={1:9,2:16,3:23,4:32}
def ok(v):
    d=dict(given); d[4]=v
    return d[2]-d[1]==d[3]-d[2]==d[4]-d[3]
mcq(11,{c:ok(n) and n!=given[4] for c,n in {"A":7,"B":30,"C":32,"D":37}.items()},"linearity with equal unit steps, value differs from miscopied one")
# 12
lines={"A":(6,-2),"B":(3,9),"C":(-4,-5),"D":(8,4)}
mcq(12,{c:F(yi-0,0-xi)>0 for c,(xi,yi) in lines.items()},"slope from intercepts")
# 13
grid(13,sp.solve(k*4+6-38,k),"solve P(4)=38")
# 14
grid(14,[v for v in sp.solve(x**2-14*x,x) if v!=0],"solve, exclude 0")
# 15
data=[(10,80),(20,160),(40,320)]
mcq(15,{c:all(f(n)==d for n,d in data) for c,f in {"A":lambda n:8*n,"B":lambda n:80*n,"C":lambda n:n+70,"D":lambda n:F(n,8)}.items()},"test data in each equation")
# 16
I=sp.solveset(-(x-2)**2+24>=sp.Rational(87,4),x,sp.Interval(0,4))
mcq(16,{c:I.measure==sp.Rational(v) for c,v in {"A":"1/2","B":"3/2","C":"9/4","D":"3"}.items()},"solve inequality on [0,4]")
# 17
ratio=sp.sqrt(sp.Rational(225,100))
mcq(17,{c:n==64*ratio**3 for c,n in {"A":96,"B":144,"C":216,"D":729}.items()},"volume scales by cube of length ratio")
# 18
pts=[(-2,1),(0,3),(3,4)]
mcq(18,{c:all(f(p,q) for p,q in pts) for c,f in {"A":lambda p,q:q<2*p+5,"B":lambda p,q:q<=3*p+5,"C":lambda p,q:q<=2*p+5,"D":lambda p,q:q<=-p+6}.items()},"test all points")
# 19
(xi,)=sols(5*x-40)
grid(19,[sp.Rational(-3,4)*(0-xi)],"x-intercept of p, slope -3/4")
# 20
P=6*x**2+5*x-10; D=2*x-1
mcq(20,{c:sp.simplify(e-P/D)==0 for c,e in {"A":3*x+4-14/D,"B":3*x+4+6/D,"C":3*x+1-11/D,"D":3*x+4-6/D}.items()},"symbolic identity")
# 21
(tm,)=sp.solve(400+300*t-(3400-600*(t-1)),t)
assert tm>=1
mcq(21,{c:400+300*tm==n for c,n in {"A":1400,"B":1600,"C":1800,"D":1900}.items()},"solve meeting time")
# 22
kk=sp.symbols('kk',positive=True)
A=sp.Matrix([0,0]); AB=kk/sp.tan(sp.pi/6); B=sp.Matrix([AB,0]); E=sp.Matrix([AB,kk])
u=E/E.norm()
Fp=sp.simplify(2*(B.dot(u))*u-B)
dist=sp.simplify(Fp[0])  # AD lies on x=0
mcq(22,{c:sp.simplify(e-dist)==0 for c,e in {"A":kk*sp.sqrt(3)/2,"B":3*kk/2,"C":kk/2,"D":kk*sp.sqrt(3)}.items()},"coordinates: reflect B over AE, distance to AD")
print(json.dumps(out,indent=1))
