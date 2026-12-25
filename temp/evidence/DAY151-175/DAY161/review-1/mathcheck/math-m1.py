import json
from fractions import Fraction as F
import sympy as sp
out=[]
x,y,t,h=sp.symbols('x y t h',real=True)
def mc(n,res,method):
    ok=[k for k,v in res.items() if v]
    out.append(dict(qid="math-m1-%02d"%n,answer=ok[0] if len(ok)==1 else ("none" if not ok else "multiple"),choice_results={k:bool(v) for k,v in res.items()},method=method))
def grid(n,vals,method):
    vals=[str(v) for v in vals]
    out.append(dict(qid="math-m1-%02d"%n,answer=vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),choice_results=None,all_answers=vals,method=method))

# 1: angles P=38,Q=71; side opposite each angle by law of sines
P,Q=38,71;R=180-P-Q
s=lambda a:sp.sin(sp.pi*a/180)
side={'QR':s(P),'PR':s(Q),'PQ':s(R)}
eq=lambda a,b:abs(sp.N(side[a]-side[b],50))<sp.Float('1e-40')
mc(1,{'A':not(eq('PQ','QR')or eq('PR','QR')or eq('PQ','PR')),'B':eq('PQ','QR'),'C':eq('PR','QR'),'D':eq('PQ','PR')},"law of sines from angles 38,71,71")
# 2
xp=sp.symbols('xp',positive=True)
ch={'A':7*xp+6,'B':7*xp+36,'C':49*xp+6,'D':7*xp+42}
mc(2,{k:sp.expand(v**2-(49*xp**2+84*xp+36))==0 for k,v in ch.items()},"square each side length")
f=lambda v:v*v-3*v
grid(3,[f(11)-f(8)],"evaluate f(x)=x^2-3x")
target=sp.sqrt(20)+sp.sqrt(245)
ch={'A':sp.sqrt(265),'B':9*sp.sqrt(10),'C':9*sp.sqrt(5),'D':53*sp.sqrt(5)}
mc(4,{k:abs(sp.N(v-target,60))<sp.Float('1e-50') for k,v in ch.items()},"high precision comparison")
spend=14*x+20*y-620
def sameline(e):
    pts=[(a,F(620-14*a,20)) for a in range(0,45,5)]
    pts2=[(a,b+1) for a,b in pts]
    return all(e(a,b) for a,b in pts) and not any(e(a,b) for a,b in pts2)
mc(5,{'A':sameline(lambda a,b:20*a+14*b==620),'B':sameline(lambda a,b:14*a+20*b==620),'C':sameline(lambda a,b:34*(a+b)==620),'D':sameline(lambda a,b:F(a,14)+b/20==620)},"compare solution sets with 14x+20y=620")
# 6 points read from figure
ys=[11.8,10.7,10.9,9.6,9.9,8.7,8.8,7.7,7.8,6.8,6.7,5.7,5.8,4.9,4.6]
pts=[(i+1,F(str(v))) for i,v in enumerate(ys)]
n=len(pts);mx=F(sum(p[0] for p in pts),n);my=sum(p[1] for p in pts)/n
m=sum((a-mx)*(b-my) for a,b in pts)/sum((a-mx)**2 for a,b in pts)
ch={'A':F(12),'B':F(1,2),'C':F(-1,2),'D':F(-2)}
best=min(ch,key=lambda k:abs(ch[k]-m))
mc(6,{k:k==best for k in ch},"least-squares slope from figure points = %.4f"%float(m))
# 7: quadratic through (1,68),(4,68) with initial height 4 read from figure
a,b,c=sp.symbols('a b c')
sol=sp.solve([a+b+c-68,16*a+4*b+c-68,c-4],[a,b,c])
q=sol[a]*t**2+sol[b]*t+sol[c]
I=sp.solveset(q>68,t,sp.Interval(0,sp.oo))
grid(7,[I.measure],"solve h(t)>68 for quadratic fit to graph (vertex value %s)"%q.subs(t,sp.Rational(5,2)))
mc(8,{k:(320-v)-v==90 for k,v in {'A':230,'B':205,'C':160,'D':115}.items()},"other-this=90")
T=lambda v:62-44*sp.Rational(1,2)**sp.Rational(v,12)
mc(9,{'A':62-T(0)==44,'B':T(0)==44,'C':all(T(k+12)-T(k)==44 for k in (0,12,24)),'D':62-T(12)==44},"evaluate model at t=0,12,...")
inside=sp.sqrt(15**2+8**2)
grid(10,[21-inside],"longest segment in cylinder is sqrt(h^2+d^2)")
D=sp.symbols('D',positive=True)
grid(11,sp.solve(sp.pi*(D/2)**2-sp.pi*7**2-72*sp.pi,D),"area difference equation")
data=[(0,500),(3,440),(6,380)]
rates={F(data[i+1][1]-data[i][1],data[i+1][0]-data[i][0]) for i in range(2)}
assert len(rates)==1; r=rates.pop()
mc(12,{'A':r==-60,'B':r==-20,'C':r==20,'D':data[0][1]==380},"rate from table")
ch={'A':(3,4),'B':(4,3),'C':(5,1),'D':(5,8)}
mc(13,{k:v[1]==5*v[0]-17 and v[1]==-2*v[0]+11 for k,v in ch.items()},"substitute into both")
area=8*F(5,2)*50
mc(14,{k:v==area for k,v in {'A':125,'B':140,'C':400,'D':1000}.items()},"8*2.5*50")
base=sp.solveset(x/6-5>=4,x,sp.S.Reals)
ch={'A':x>=sp.Rational(3,2),'B':x>=54,'C':x<=sp.Rational(3,2),'D':x<=54}
mc(15,{k:sp.solveset(v,x,sp.S.Reals)==base for k,v in ch.items()},"compare solution sets")
v=lambda d:sp.Rational(31,10)*sp.sqrt(d)
d16=v(sp.Rational(144,100))-v(sp.Rational(64,100))
assert d16.is_Rational
grid(16,[float(F(str(d16)))],"v(1.44)-v(0.64) exact = %s"%d16)
# 17 coordinates
B=(0,0);C=(28,0)
px,py=sp.symbols('px py',real=True)
sols=sp.solve([px**2+py**2-17**2,(px-28)**2+py**2-25**2],[px,py],dict=True)
grid(17,sorted({s_[py].__abs__()/s_[px] for s_ in sols}),"coordinates of A with B at origin")
k_=F(11-(-8),1)
mc(18,{k:v==k_ for k,v in {'A':19,'B':11,'C':3,'D':-8}.items()},"slope from two points")
AR,RC,AB=5,11,13
AP=AR;BP=AB-AP;BQ=BP;CQ=RC
per=AB+(BQ+CQ)+(AR+RC)
a_,b_,c_=BQ+CQ,AR+RC,AB
assert a_+b_>c_ and a_+c_>b_ and b_+c_>a_
mc(19,{k:v==per for k,v in {'A':29,'B':45,'C':48,'D':58}.items()},"equal tangent lengths, perimeter=%d"%per)
rem=(1-F(35,100))*(1-F(20,100))*100
mc(20,{k:v==rem for k,v in {'A':7,'B':45,'C':48,'D':52}.items()},"0.65*0.80")
w=sp.symbols('w')
L=2*w+1; ws=sp.solve(L+w-31,w)[0]
mc(21,{k:v==L.subs(w,ws) for k,v in {'A':10,'B':20,'C':21,'D':22}.items()},"solve l=2w+1, l+w=31")
S=set(sp.solve(5*x**3-80*x,x))
mc(22,{k:set(v)==S for k,v in {'A':[-4,0,4],'B':[-4,4],'C':[0,4],'D':[0,16]}.items()},"solve cubic over reals")
print(json.dumps(out,indent=1))
