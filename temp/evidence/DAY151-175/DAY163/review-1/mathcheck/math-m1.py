import json
from fractions import Fraction as F
from statistics import median
import sympy as sp

R=[]
x=sp.symbols('x',real=True)
def mc(i,res,method):
    t=[k for k,v in res.items() if v]
    R.append({"qid":"math-m1-%02d"%i,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),
              "choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def gr(i,vals,method):
    vals=[str(v) for v in vals]
    R.append({"qid":"math-m1-%02d"%i,"answer":vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),
              "choice_results":None,"all_answers":vals,"method":method})
def ch(d,f): return {k:f(v) for k,v in zip("ABCD",d)}

# 1: j direction (1,0), k direction at angle d; parallel iff co-interior angles sum to 180
def par(o):
    # ray directions: transversal at 112 deg from j's rightward ray; at k the interior angle o on same side
    k_dir=(o-(180-112))%180   # inclination of k relative to j
    return k_dir==0
mc(1,ch([22,56,68,112],par),"same-side interior angles: inclination of k relative to j must be 0")

# 2
def q2(g):
    return all(g(F(a))==F(2*a+6,2) for a in range(-10,11))
mc(2,ch([lambda a:4*a+12,lambda a:2*a+3,lambda a:a+6,lambda a:a+3],q2),"test (a,b/2) on g for many a")

# 3
gr(3,[n for n in range(1,1000) if 9+F(8,10)*(n-1)==17],"search n: 9+0.8(n-1)=17")
# 4
n=sp.symbols('n')
p=sp.symbols('p',positive=True)
e=sp.powdenest((p**sp.Rational(1,4))**20,force=True)
gr(4,[e.as_base_exp()[1]],"sympy exponent")
# 5
mc(5,ch([lambda t:3*t+640,lambda t:3*t+1090,lambda t:F(109,15)*t+640,lambda t:450*t+640],
        lambda f:f(0)==640 and f(150)==1090 and f(75)==F(640+1090,2)),"check endpoints and linearity")
# 6
mc(6,ch([F(5),F(15,7),F(-5),F(-15)],lambda c:-2*c+15==-5*c),"substitute")
# 7
g=sp.expand(x**2-8*x+3+2*x)
gr(7,sp.solve(sp.diff(g,x),x),"vertex of g by derivative")
# 8
N=[64,72,51,58,61];S=[44,37,66,69,53]
mn,ms=median(N),median(S);rn,rs=max(N)-min(N),max(S)-min(S)
mc(8,{"A":mn>ms and rs>rn,"B":mn>ms and rn>rs,"C":ms>mn and rs>rn,"D":ms>mn and rn>rs},"compute medians and ranges")
# 9
r,Rr,h=sp.symbols('r R h',positive=True)
V=sp.pi*Rr**2*h-sp.pi*r**2*h
mc(9,ch([sp.pi*h*(Rr-r)**2,sp.pi*h*(Rr**2-r**2),sp.pi*h**2*(Rr**2-r**2),sp.pi*(Rr**2-r**2)],lambda c:sp.simplify(c-V)==0),"symbolic equivalence")
# 10 points and line read from figure
pts=[(10,7),(15,6),(20,3),(25,9),(30,7),(40,14),(45,8),(50,13)]
cnt=sum(1 for a,b in pts if b-(2+F(a,5))>2)
mc(10,ch([5,4,3,2],lambda v:v==cnt),"count residuals > 2 from figure data")
# 11
mc(11,ch([F(1,10),F(1,25),F(-10),F(-25)],lambda v:v==F(5)**-2),"5^-2")
# 12
def q12(f): return all(f(2*a+4,a) for a in range(0,30))
mc(12,ch([lambda s,a:s==4*a+2,lambda s,a:s==2*a+4,lambda s,a:s==2*a-4,lambda s,a:a==2*s+4],q12),"test pairs satisfying s=2a+4")
# 13
gr(13,[3*k-2 for k in range(1,1000) if k*(3*k-2)==176],"search positive integer rows")
# 14
ratio=sp.Rational(3,2)**sp.Rational(30,8)/sp.Rational(3,2)**sp.Rational(6,8)
mc(14,ch([sp.Rational(3,2),sp.Rational(9,4),sp.Rational(5,2),sp.Rational(27,8)],lambda v:sp.simplify(ratio-v)==0),"1.5^((30-6)/8)")
# 15
mc(15,{"A":True,"B":False,"C":False,"D":False},"reasoned: 9a+6c is ticket revenue in dollars and >=540 makes 540 the minimum revenue goal")
# 16
mc(16,ch([5,3,2,-5],lambda v:v*v-3*v==10),"substitute")
# 17
need=F(85,100)*900-F(60,100)*900
mc(17,ch([765,540,225,135],lambda v:v==need),"(0.85-0.60)*900")
# 18 line through (0,3),(2,0) read from figure
m=F(0-3,2-0)
def q18(k):
    m2=-k/8; b2=F(5,8)
    return m2==m and b2!=3
mc(18,ch([F(-12),F(-16,3),F(16,3),F(12)],q18),"parallel distinct lines; slope -3/2 from figure")
# 19
un=0
for i in range(3):
  for j in range(3):
    for k in range(3):
      for c in (i,j,k):
        un+=(c!=0)+(c!=2)
gr(19,[un],"enumerate faces of 27 unit cubes")
# 20
rem=sp.pi*9**2*sp.Rational(360-40,360)
mc(20,ch([9*sp.pi,16*sp.pi,72*sp.pi,288*sp.pi],lambda v:sp.simplify(v-rem)==0),"sector area 320/360 of radius 9")
# 21
AC=12+12*sp.sqrt(3)
bx,by=sp.symbols('bx by',positive=True)
sol=sp.solve([by-bx*sp.tan(sp.pi/4),by-(AC-bx)*sp.tan(sp.pi/6)],[bx,by],dict=True)[0]
tot=sp.sqrt(sol[bx]**2+sol[by]**2)+sp.sqrt((AC-sol[bx])**2+sol[by]**2)
s2,s3=sp.sqrt(2),sp.sqrt(3)
mc(21,ch([12*s2+12*s3,24+12*s2,24+12*s3,12*s2+24*s3],lambda v:abs(sp.N(v-tot,50))<sp.Float('1e-40')),"coordinates of B, sum of chain lengths")
# 22
a,b,c=sp.symbols('a b c')
vals=[]
for s in sp.solve([4*a-2*b+c,36*a+6*b+c,c-b**2/(4*a)+8],[a,b,c],dict=True):
    if s[a]>0: vals.append(100*s[a]+10*s[b]+s[c])
gr(22,vals,"fit parabola with roots -2,6 and minimum -8, evaluate at 10")
print(json.dumps(R,indent=1))
