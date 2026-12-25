import json
from fractions import Fraction as F
from sympy import symbols, solve, Rational as R, sqrt, simplify, expand, Eq, S, nsimplify, log, expand_log, powsimp, radsimp
out=[]
def mcq(i,res,m):
    t=[k for k,v in res.items() if v]
    out.append({"qid":"math-m2-%02d"%i,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":m})
def grid(i,vals,m):
    s=[str(v) for v in vals]
    out.append({"qid":"math-m2-%02d"%i,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":m})
x,y,n,h,k,m=symbols('x y n h k m')
data=[(0,17),(1,28),(2,39),(3,50)]
mcq(1,{c:all(f(a)==b for a,b in data) for c,f in dict(A=lambda n:11*n+17,B=lambda n:17*n+11,C=lambda n:11*n+28,D=lambda n:28*n+17).items()},"test every table row")
grid(2,[F(20**2,25)],"L(20)")
grid(3,[v for v in solve(8**2+x**2-17**2,x) if v>0],"right triangle, positive root")
ks=solve(Eq(k*n+9,h),k)[0]
mcq(4,{c:simplify(e-ks)==0 for c,e in dict(A=h/n-9,B=(h+9)/n,C=(h-9)/n,D=h-9-n).items()},"solve kn+9=h")
s=solve([5*x+y-61,2*x+y-28],[x,y])
mcq(5,{c:v==s[x] for c,v in dict(A=6,B=11,C=17,D=33).items()},"solve system, x-coordinate")
# figure read: points and best-fit line through about (90,107),(150,67)
pts=[(90,105),(100,95),(110,85),(120,115),(130,75),(140,75),(150,60)]
res=sorted(((abs(t-(107+F(67-107,60)*(v-90))),t) for v,t in pts),reverse=True)
assert res[0][0]>2*res[1][0]
grid(6,[res[0][1]],"largest absolute residual from line read off figure")
a,b=symbols('a b')
f=lambda t:a*t+b
sol=solve([expand(f(x+4)-f(x)+14),f(6)-2*f(8)],[a,b],dict=True)[0]
mcq(7,{c:sol[b]==v for c,v in dict(A=-35,B=7,C=14,D=35).items()},"solve slope and intercept")
# fold: vertex B onto A; crease is perpendicular bisector of AB
from sympy import Point, Line, Segment, Polygon
A,B,C=Point(0,0),Point(14,0),Point(7,7*sqrt(3))
M=A.midpoint(B)
assert C.distance(A)==14 and C.distance(B)==14 and Line(A,B).perpendicular_line(M).contains(C)
per=A.distance(M)+M.distance(C)+C.distance(A)
mcq(8,{c:simplify(per-v)==0 for c,v in dict(A=7+7*sqrt(3),B=14+7*sqrt(3),C=21+7*sqrt(2),D=21+7*sqrt(3)).items()},"reflect across crease; folded shape is triangle A-M-C")
rs=[r for r in set(solve(x**4-7*x**2-144,x)) if r.is_real]
ss=sum(r**2 for r in rs)
mcq(9,{c:ss==v for c,v in dict(A=32,B=25,C=16,D=7).items()},"real roots, sum of squares")
mcq(10,{c:(q<4*p-5 and p+q>6) for c,(p,q) in dict(A=(4,5),B=(3,7),C=(5,1),D=(2,6)).items()},"test both strict inequalities")
a0,b0,c0=symbols('a0 b0 c0')
sol=solve([4*a0+7*b0-95,4*c0+7*(b0-6)-95],[a0,c0],dict=True)[0]
d=simplify(sol[c0]-sol[a0])
mcq(11,{c:d==v for c,v in dict(A=R(24,7),B=R(21,2),C=-R(24,7),D=-R(21,2)).items()},"c-a from line equation")
mp=symbols('mp',positive=True)
mcq(12,{c:simplify((mp**5)**3*mp**2-mp**e)==0 for c,e in dict(A=17,B=10,C=25,D=30).items()},"exponent rules")
grid(13,solve(sqrt(R(3,2)*h)-12,h),"solve sqrt(1.5h)=12")
g=x**2+4-7
mcq(14,{c:expand(e-g)==0 for c,e in dict(A=(x-7)**2+4,B=x**2-3,C=x**2+11,D=-7*x**2+4).items()},"vertical shift down 7")
def med(v):
    s=sorted(v);return F(s[2]+s[3],2)
mcq(15,{c:med([21,8,v,17,3,14])==13 for c,v in dict(A=15,B=13,C=12,D=11).items()},"median with each x")
L=12;W=F(40,2)-L;pop=1500*L*W
mcq(16,{c:pop==v for c,v in dict(A=18000,B=60000,C=144000,D=504000).items()},"area times density")
kk=F(15,6)
mcq(17,{c:all(fn(F(t))==kk*t for t in range(0,8)) for c,fn in dict(A=lambda t:F(2,5)*t,B=lambda t:F(5,2)*t,C=lambda t:9*t,D=lambda t:t+9).items()},"direct proportion y=kx")
C_=180-58-47
mcq(18,{c:5*v==C_ for c,v in dict(A=F(47,5),B=F(58,5),C=15,D=75).items()},"angle T = angle C = 180-A-B")
cx,cy=-2,5;rp=4
assert expand((x-cx)**2+(y-cy)**2-rp**2-(x*x+y*y+4*x-10*y+13))==0
dist=sqrt((10-cx)**2+(10-cy)**2)
# exactly one common point, neither inside the other => external tangency d = rp + rq
mcq(19,{c:bool(dist==rp+sqrt(v)) for c,v in dict(A=289,B=169,C=153,D=81).items()},"external tangency d=r_P+r_Q")
xp=symbols('xp',positive=True)
e=powsimp((xp**4)**R(1,3)*sqrt(xp)/xp**R(1,6),force=True)
grid(20,[e.as_base_exp()[1]],"combine exponents")
# figure read: f vertex (1,5) through (0,4); g through (0,0),(-1,1)
fa=4-5
roots=solve(fa*(x-1)**2+5-(-x),x)
assert sorted(roots)==[-1,4]
grid(21,[sum(roots)],"intersections of curves read from figure")
p,q=symbols('p q',positive=True)
# similarity ratio CD/AB = sqrt(16/36); side triangles = 36*ratio
r=sqrt(R(16,36))
grid(22,[36+16+2*36*r],"diagonal segments ratio = sqrt of area ratio")
print(json.dumps(out,default=str,indent=1))
