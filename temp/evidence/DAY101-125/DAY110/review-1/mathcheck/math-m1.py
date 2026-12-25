import json
from fractions import Fraction as F
import sympy as sp
x,y,k,w,c,b,h,n=sp.symbols('x y k w c b h n',real=True)
R=[]
def mcq(q,res,method):
    t=[a for a,v in res.items() if v]
    R.append({"qid":"math-m1-%02d"%q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":{a:bool(v) for a,v in res.items()},"method":method})
def grid(q,sols,method):
    s=[str(v) for v in sols]
    R.append({"qid":"math-m1-%02d"%q,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
def ch(d,f): return {a:f(v) for a,v in zip("ABCD",d)}

grid(1,[s for s in sp.solve(sp.Eq(2*w+2*(w+5),34),w) if s>0],"perimeter 2w+2(w+5)=34")
# 2: figure labels angle KMN=55, exterior MNT=130
def q2(v):
    N=180-130
    return v>0 and v+55+N==180
mcq(2,ch([75,65,55,50],q2),"interior N=180-130, triangle angle sum")
# 3
ks=sp.solve(sp.Eq((3*x**2-6*k*x+14*k).subs(x,sp.solve(sp.diff(3*x**2-6*k*x+14*k,x),x)[0]),8),k)
assert len(ks)==2
mcq(3,ch([sp.Rational(14,3),4,sp.Rational(8,3),-sp.Rational(14,3)],lambda v:sp.simplify(sum(ks)-v)==0),"vertex value=8, sum of roots %s"%ks)
grid(4,sp.solve((18*h+50)/sp.Integer(2)-(9*h+c),c),"half of 18h+50 equals 9h+c")
pts={0:28,10:36,20:46,30:60,40:66,50:72}  # read from figure
rate=F(pts[30]-pts[10],20)
mcq(5,ch([F(24),F(12),F("2.4"),F("1.2")],lambda v:v==rate),"(60-36)/20 from figure (1990 is x=30, 1970 is x=10)")
mcq(6,ch([(2,2),(3,1),(-2,-9),(-1,-8)],lambda p:p[1]>3*p[0]-4),"test inequality")
f=lambda t:7*t-12
grid(7,[f(1+4)],"g(1)=f(5)")
# 8: compare solution sets of each system with the situation
true={(cc,bb) for cc in range(97) for bb in range(97) if 3*cc+2*bb==96 and cc==2*bb}
sysd=[lambda c,b:3*c+2*b==96 and c==2*b,lambda c,b:3*c+2*b==96 and b==2*c,lambda c,b:2*c+3*b==96 and c==2*b,lambda c,b:2*c+3*b==96 and b==2*c]
mcq(8,ch(sysd,lambda s:{(cc,bb) for cc in range(97) for bb in range(97) if s(cc,bb)}==true),"brute-force solution sets against situation")
mcq(9,ch([27,63,83,90],lambda v:v==90*F(7,10)**1),"M(1)")
data=[(2,44),(5,110),(8,176)]
rates={F(q2_[1]-p[1],q2_[0]-p[0]) for p in data for q2_ in data if p!=q2_}
grid(10,list(rates),"slope between table rows")
def q11(L):
    H=L-3
    return H>0 and L*H-6==34
mcq(11,ch([4,5,7,8],q11),"L(L-3)-6=34")
mcq(12,ch([(-9,3),(12,0),(3,33),(3,-9)],lambda p:p[1]==-7*p[0]+12),"substitute")
inc=sp.pi*(4+2)**2-sp.pi*4**2
mcq(13,ch([20*sp.pi,16*sp.pi,9*sp.pi,4*sp.pi],lambda v:sp.simplify(v-inc)==0),"pi(6^2-4^2)")
mcq(14,ch([25,22,19,16],lambda W:W+(W-6)==38),"w+(w-6)=38")
P,Q=(-2,1),(6,7)
H,K=F(P[0]+Q[0],2),F(P[1]+Q[1],2); N=(P[0]-H)**2+(P[1]-K)**2
assert (Q[0]-H)**2+(Q[1]-K)**2==N
mcq(15,ch([11,19,31,106],lambda v:v==H+K+N),"center midpoint, n=r^2")
def nsol(v):
    s=set()
    for e in (x**2-10*x+16-v, x**2-10*x+16+v):
        s|=set(sp.real_roots(sp.Poly(e,x)))
    return len(s) if v>=0 else 0
mcq(16,ch([0,9,16,25],lambda v:nsol(v)==3),"count distinct real roots of both branches")
def q17(e):
    for kv in [sp.Rational(1,3),sp.Integer(1),sp.Rational(5,2),sp.Integer(7)]:
        a,bb=kv,sp.Integer(1) # BC=k, AC=1
        sinB=bb/sp.sqrt(a*a+bb*bb)
        if sp.simplify(e.subs(k,kv)-sinB)!=0: return False
    return True
mcq(17,ch([k/sp.sqrt(k**2+1),1/k,1/sp.sqrt(k**2+1),1/(k+1)],q17),"BC=k, AC=1, sinB=AC/AB")
flights=[(i<35, i<12 or 35<=i<35+16) for i in range(80)]
assert sum(a for a,_ in flights)==35 and sum(l for _,l in flights)==28 and sum(a and l for a,l in flights)==12
pr=F(sum(not a and not l for a,l in flights),80)
mcq(18,ch([F(63,80),F(51,80),F(39,80),F(29,80)],lambda v:v==pr),"count neither over 80")
# 19: figure curve starts (0,120), levels off at 40
model=40+80*sp.exp(-sp.log(sp.Rational(10,3))*x/2)  # fit through (0,120), approx (2,64)
lim=sp.limit(model,x,sp.oo)
mcq(19,ch([0,12,40,120],lambda v:v==lim),"figure: curve levels off at horizontal asymptote y=40 (fit 40+80*0.3^(x/2), limit)")
roots=set(sp.solve(x**2-10*x+7,x))
mcq(20,ch([7,18,32,72],lambda v:{5+sp.sqrt(v),5-sp.sqrt(v)}=={sp.radsimp(r) for r in roots}),"compare root sets")
grid(21,sp.solve(sp.Eq(4*x-12,sp.Rational(5,2)*x),x),"4x-12=2.5x")
area=F(12*250**2,1000**2)
grid(22,[area],"12*(250 m)^2 in km^2")
print(json.dumps(R,indent=1))
