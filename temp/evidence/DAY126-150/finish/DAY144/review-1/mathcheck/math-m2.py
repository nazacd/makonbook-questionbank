import json, math
from fractions import Fraction as F
from sympy import symbols, sqrt, Rational as R, simplify, expand, solve, Eq, Poly

x,y,k,n,t,r,s=symbols('x y k n t r s')
out=[]
def mcq(i,res,method):
    true=[c for c,v in res.items() if v]
    a=true[0] if len(true)==1 else ('none' if not true else 'multiple')
    out.append({"qid":"math-m2-%02d"%i,"answer":a,"choice_results":res,"method":method})
def grid(i,vals,method):
    vals=[str(v) for v in vals]
    a=vals[0] if len(vals)==1 else ('none' if not vals else 'multiple')
    out.append({"qid":"math-m2-%02d"%i,"answer":a,"choice_results":None,"all_answers":vals,"method":method})

# 1: line through both points
pts=[(-2,9),(6,9)]
ch={'A':lambda a,b:a==9,'B':lambda a,b:b==a+9,'C':lambda a,b:b==9*a,'D':lambda a,b:b==9}
mcq(1,{c:all(f(*p) for p in pts) for c,f in ch.items()},"substitute both points")
# 2: cost = 30 + 8*(people minus 2); equation must be equivalent
true=30+8*(n-2)-214
ch={'A':8*(n+2)+30-214,'B':8*(n-2)+30-214,'C':8*n-2+30-214,'D':30*(n-2)+8-214}
mcq(2,{c:solve(e,n)==solve(true,n) and expand(e-true)==0 for c,e in ch.items()},"compare with 30+8(n-2)=214")
# 3: curve read from figure: (0,50),(1,20); later points (2,8),(3,3.2)
a=50; b=F(20,a)
assert a*b**2==8 and a*b**3==F(16,5)
grid(3,[float(b)],"figure points (0,50),(1,20): b=20/50")
# 4
grid(4,[F(5,4)*12],"height = shadow*tan")
# 5
T=lambda v:15*v+40
mcq(5,{c:all(T(v+1)-T(v)==d for v in range(0,20)) for c,d in zip('ABCD',[15,25,40,55])},"T(x+1)-T(x)")
# 6
mcq(6,{c:F(60,90)==v/75 for c,v in zip('ABCD',[F(45),F(50),F(75),F(225,2)])},"similar triangles 60/90=h/75")
# 7
ch={'A':lambda t:16*0.5**t,'B':lambda t:80*0.5**(5*t),'C':lambda t:80*0.5**(t/5),'D':lambda t:80*0.5**(t-5)}
mcq(7,{c:all(math.isclose(f(5*m),80*0.5**m) for m in range(0,8)) for c,f in ch.items()},"match M after m half-lives at t=5m")
# 8: values read from the four figures
ys={'A':[18,16,14,12,10,8,6,4],
    'B':[18,17.8,17.2,16.2,14.6,12.2,8.8,4],
    'C':[18,13,9.6,7.4,6,5.2,4.8,4.6],
    'D':[4,9,12.4,14.6,16,16.8,17.2,17.4]}
def ok(v):
    d=[v[i+1]-v[i] for i in range(len(v)-1)]
    return all(e<0 for e in d) and all(abs(d[i+1])<abs(d[i])-1e-9 for i in range(len(d)-1))
mcq(8,{c:ok(v) for c,v in ys.items()},"reasoned: from figure points, decreasing with shrinking drops")
# 9: shaded y >= x/2+2 (through (-4,0),(0,2)); system empty iff no x,y with x/2+2<=y<=g(x)
g={'A':(F(1),-2),'B':(F(1,2),-1),'C':(F(1,2),2),'D':(F(1,2),4)}
def nosol(m,c):
    # exists x with (m-1/2)x + (c-2) >= 0 ?
    slope=m-F(1,2)
    return slope==0 and c-2<0
mcq(9,{k_:nosol(*v) for k_,v in g.items()},"system empty iff parallel line strictly below y=x/2+2")
# 10
vals=set(solve(3*s+9-54,s))
mcq(10,{c:vals=={v} for c,v in zip('ABCD',[15,18,21,45])},"solve for u=x^2+2x")
# 11
mcq(11,{c:v==2*6 for c,v in zip('ABCD',[12,8,6,3])},"2f(0)")
# 12
mcq(12,{c:v==40*F(7,10) for c,v in zip('ABCD',[10,12,28,52])},"40*0.7")
# 13
e=1/(x-7)-14/(x**2-49)
ch={'A':1/(x-7),'B':(x+21)/(x**2-49),'C':-13/(x**2-49),'D':1/(x+7)}
mcq(13,{c:simplify(e-v)==0 for c,v in ch.items()},"sympy simplify difference")
# 14
area=240*R(5,2)*R(8,5)
grid(14,[R(1728,10)*1000/area],"total watts / total area")
# 15
b_=symbols('b')
grid(15,solve(Eq(24*120+b_,R(3,2)*b_),b_),"solve Y(120)=1.5Y(0)")
# 16
mcq(16,{c:F(30+v,200+v)==F(3,5) for c,v in zip('ABCD',[90,120,150,225])},"(30+x)/(200+x)=0.6")
# 17
rate=F(540000-468000,3)
grid(17,[(540000-F(540000,3))/rate],"linear drain")
# 18
a_=symbols('a')
f=a_*(x+2)*(x-3)**2
av=solve(f.subs(x,0)-12,a_)[0]
v6=f.subs({a_:av,x:6})
mcq(18,{c:v6==v for c,v in zip('ABCD',[-192,-48,48,72])},"a(x+2)(x-3)^2 with f(0)=12")
# 19
grid(19,[float(F(38*8-26+62,8))],"adjust sum")
# 20: arc = 80-2r, area = r*arc/2
area=r*(80-2*r)/2
ch={'A':40*r-r**2/2,'B':40*r,'C':80*r-2*r**2,'D':40*r-r**2}
mcq(20,{c:expand(v-area)==0 for c,v in ch.items()},"sector area r*s/2 with s=80-2r")
# 21: coordinates, H at origin-shifted; apex x arbitrary (from figure ~9 of 24)
def fits(side,h=F(9)):
    A,B,C=(F(0),F(0)),(h,F(40)),(F(24),F(0))
    xe=h*side/40; xf=24-(24-h)*side/40
    return xf-xe==side
mcq(21,{c:fits(F(v)) for c,v in zip('ABCD',[12,15,20,25])},"width of triangle at height s equals s")
# 22
eqs=Poly(expand((x**2+k*x+n)*(x**2-k*x+n)-(x**4-21*x**2+36)),x).coeffs()
sols={sk for sk,sn in solve(eqs,[k,n]) if sk.is_positive and sn.is_negative}
mcq(22,{c:sols=={v} for c,v in zip('ABCD',[3,sqrt(15),sqrt(33),9])},"match coefficients, k>0, n<0")
print(json.dumps(out,indent=1))
