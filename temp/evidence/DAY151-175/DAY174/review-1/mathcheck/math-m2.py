import json
from fractions import Fraction as F
from sympy import *
x,y,n,m,p,q,r,s,a,b,c,k,d,t=symbols('x y n m p q r s a b c k d t',real=True)
out=[]
def mc(i,res,method):
    good=[L for L,v in res.items() if v]
    out.append({"qid":f"math-m2-{i:02d}","answer":good[0] if len(good)==1 else ("none" if not good else "multiple"),"choice_results":{L:bool(v) for L,v in res.items()},"method":method})
def gi(i,vals,method):
    vals=sorted(set(vals),key=str)
    out.append({"qid":f"math-m2-{i:02d}","answer":str(vals[0]) if len(vals)==1 else ("none" if not vals else "multiple"),"choice_results":None,"all_answers":[str(v) for v in vals],"method":method})
def ch(vals,test): return {L:test(v) for L,v in zip("ABCD",vals)}

# 1: 5 initial + one per complete group of 20
mc(1,ch([lambda N:F(N+5,20),lambda N:F(N,20)+5,lambda N:5*N+F(1,20),lambda N:20*N+5],
 lambda f:all(f(N)==5+sum(1 for i in range(1,N+1) if i%20==0) for N in range(0,2001,20))),"count lamps for n multiple of 20")
# 2
other=Rational(3,5)*m-Rational(1,4)*Rational(3,5)*m
mc(2,ch([Rational(9,20)*m,Rational(2,5)*m,Rational(7,20)*m,Rational(3,20)*m],lambda e:simplify(e-other)==0),"simplify")
# 3
sols=solve([y-(x**2-7),y-(4*x+5)],[x,y],dict=True)
pts={(S[x],S[y]) for S in sols}
assert len(pts)==2 and (6,29) in pts
mc(3,ch([(-2,-3),(-3,-2),(0,5),(3,2)],lambda P:P in pts-{(6,29)}),"solve system")
# 4
gi(4,solve(9*t-360,t),"9 equal angles sum 360")
# 5
h7=solve(x-Rational(3,2)*7-Rational(19,2),x)[0]
mc(5,ch([F(21,2),11,F(33,2),20],lambda v:v==h7),"substitute n=7")
# 6
data={0:180,2:166,4:155,6:142}
rate=F(data[6]-data[2],4); pred=data[6]+rate*3
mc(6,ch([118,121,124,136],lambda v:v==pred),"extrapolate with 2-6 h average rate")
# 7
area=5*2-1*F(3,2)
mc(7,ch([5,F(17,2),10,F(23,2)],lambda v:v==area),"face minus window")
# 8
S=solve([a*2+b-13,a*6+b-33],[a,b]); kv=S[a]*10+S[b]
mc(8,ch([503,80,73,53],lambda v:v==kv),"fit a,b then x=100")
# 9
def tri(P,Q,R): return abs((Q[0]-P[0])*(R[1]-P[1])-(R[0]-P[0])*(Q[1]-P[1]))/2
areas={tri((F(px,4),F(py,4)),(0,0),(17,0))+tri((F(px,4),F(py,4)),(17,12),(0,12)) for px in range(1,68) for py in range(1,48)}
assert len(areas)==1
mc(9,ch([51,102,153,204],lambda v:v in areas),"shoelace over many interior P (figure: PAB, PCD shaded)")
# 10
truth=lambda P:30-F(9,2)*P>=3
P_=[F(i,100) for i in range(0,1001)]
mc(10,ch([lambda P:30-F(9,2)*P<=3,lambda P:30+F(9,2)*P>=3,lambda P:30-F(9,2)*P>=3,lambda P:30-3*P>=F(9,2)],lambda f:all(f(v)==truth(v) for v in P_)),"compare solution sets")
# 11
R=symbols('R',positive=True)
rs=[v for v in solve(R**2+29*R-980,R) if v<29]
gi(11,[sqrt(29**2-v**2) for v in rs],"r^2+29r=980, h=sqrt(s^2-r^2)")
# 12
ps=solve(-14*(p-23),p)
mc(12,ch([23,9,0,-23],lambda v:[v]==ps),"solve")
# 13
A,B,C=symbols('A B C')
f=A*x**2+B*x+C
co=solve([f.subs(x,-7),f.subs(x,-3),f.subs(x,-5)-6],[A,B,C]); f=f.subs(co)
def one(K): return len(set(real_roots(Poly(2*f+K,x))))==1
mc(13,ch([-12,-6,-5,12],one),"fit parabola from graph, count distinct roots")
# 14
def mean(l): return sum(l)/4
new=mean([3*p+2,3*q-5,3*r+9,3*s+10])
mm=mean([p,q,r,s])
mc(14,ch([m+4,m+16,3*m+4,3*m+16],lambda e:simplify(e.subs(m,mm)-new)==0),"symbolic mean")
# 15
Pw=lambda v:Rational(400)*v/(v+6)**2
others=[v for v in solve(Pw(x)-Pw(4),x) if v>0 and v!=4]
mc(15,ch([6,8,9,16],lambda v:[v]==others),"solve P(r)=P(4)")
# 16
eq=[w for w in range(0,25) if 290-12*w==122+12*w]
mc(16,ch([84,24,14,7],lambda v:eq==[v]),"simulate weekly moves")
# 17
gi(17,solve(4*d-3*0-18,d),"d at t=0")
# 18
def ok(cv):
    eqs=Poly(expand(9*x**2-4*y**2+20*y+cv-(3*x+2*y-k)*(3*x-2*y+k)),x,y).coeffs()
    return len(solve(eqs,[k],dict=True))>0 if any(e!=0 for e in eqs) else True
mc(18,ch([-100,-25,5,25],ok),"match coefficients identically")
# 19
L,lo,hi=symbols('L lo hi')
S=solve([L-2*lo-2,L-hi-7,hi-lo-4],[L,lo,hi])
mc(19,ch([28,20,13,9],lambda v:v==S[L]),"linear system")
# 20
dist=sqrt((13+7)**2+(-16-5)**2)
assert dist>6+8
gi(20,[dist-14],"center distance minus radii")
# 21
fx=-5*x+6; gx=-5*x+18
inter=solve(fx-gx,x)
par=inter==[] ; yf=fx.subs(x,0); yg=gx.subs(x,0)
mc(21,{"A":len(inter)==1 and fx.subs(x,inter[0])==0,"B":len(inter)==1 and gx.coeff(x)==3*fx.coeff(x),"C":par and yg-yf==3,"D":par and yg==3*yf},"intersection, slopes, intercepts")
# 22
av=solve((3*a-24)**2-(3*(a+5)-24)**2,a)
gi(22,[abs(3*v-24) for v in av],"solve h(a)=h(a+5)")
print(json.dumps(out,indent=1))
