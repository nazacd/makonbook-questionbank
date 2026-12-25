import json, math, statistics
from fractions import Fraction as F
import sympy as sp
out=[]
def mc(n,res,method):
    t=[k for k,v in res.items() if v]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    out.append({"qid":"math-m1-%02d"%n,"answer":a,"choice_results":res,"method":method})
def gr(n,vals,method):
    vals=[str(v) for v in vals]
    a=vals[0] if len(vals)==1 else ("none" if not vals else "multiple")
    out.append({"qid":"math-m1-%02d"%n,"answer":a,"choice_results":None,"all_answers":vals,"method":method})
def ev(ch,pred):
    return {k:bool(pred(v)) for k,v in ch.items()}
x,n,s,r,p=sp.symbols('x n s r p')
L4='ABCD'
def D(*v): return dict(zip(L4,v))

# 1: points read from the figure
pts=[(3,10),(4,20),(5,25),(6,30),(6,15),(7,25),(8,20),(9,35),(9,15),(10,10),(11,5)]
c=sum(1 for _,v in pts if v>20)
mc(1,ev(D(4,5,6,11),lambda v:v==c),"count figure points with y>20")
# 2
mc(2,ev(D(14,38,76,152),lambda v:v+v==76 and 0<v<76),"page bisects 76 deg angle")
# 3: false for every x = no solution
mc(3,ev(D(-4+7*x,7*x+9,9*x-4,9*x+6),lambda e:sp.solveset(7*x-4-e,x,sp.S.Reals)==sp.S.EmptySet),"solution set of 7x-4-rhs is empty")
# 4
g=F(8,100)*350
mc(4,ev(D(F(28),F('43.75'),F(258),F(2800)),lambda v:v==g),"proportion 8/100 * 350")
# 5
A=sp.pi*sp.Rational(10,2)**2
mc(5,ev(D(5*sp.pi,10*sp.pi,20*sp.pi,25*sp.pi),lambda v:sp.simplify(v-A)==0),"area with diameter 10")
# 6 conceptual, checked against the system solution
w,f=sp.symbols('w f'); sol=sp.solve([w+f-20,3*w+2*f-48],[w,f])
W,Fh=sol[w],sol[f]; hours=3*W+2*Fh
mc(6,D(bool(W+Fh==48),False,bool(hours==48),bool(3*W-2*Fh==48)),"reasoned: 3w+2f is total sewing hours = 48 (B misreads coefficients as counts)")
# 7
final=2*(3*n+5)+(n-4)
mc(7,ev(D(7*n+1,7*n+14,8*n+2,7*n+6),lambda e:sp.expand(e-final)==0),"expand 2(3n+5)+(n-4)")
# 8
t=sp.symbols('t',real=True)
dom=sp.solveset(90-3*t>=0,t,sp.Interval(0,sp.oo))
gr(8,[dom.sup],"largest t>=0 with 90-3t>=0")
# 9
Lf=lambda q:900-4*q*q
d=Lf(5)-Lf(6)
mc(9,D(Lf(6)==44, Lf(6)-Lf(5)==44, False, Lf(5)-Lf(6)==44),"reasoned: L(5)-L(6)=%d means predicted loans drop 44 from $5 to $6"%d)
# 10
base=[31,12,19,58,25]
mc(10,ev(D(0,19,25,29),lambda v:statistics.median(base+[v])==statistics.median(base)),"median with added value")
# 11
roots=set(sp.solve(3*x**2-2-8*x,x))
def pair(a,b,k,den): return [(a+k*sp.sqrt(b))/den,(a-k*sp.sqrt(b))/den]
ch=D(pair(-4,22,1,3),pair(4,10,1,3),pair(4,22,2,3),pair(4,22,1,3))
mc(11,ev(ch,lambda pr:all(sp.simplify(3*v**2-2-8*v)==0 for v in pr) and pr[0]!=pr[1]),"substitute both values into 3x^2-2=8x")
# 12: line (0,50)-(100,300) read from figure
tt=sp.symbols('tt')
gr(12,sp.solve(50+sp.Rational(300-50,100)*tt-250,tt),"solve line from graph = 250")
# 13
mc(13,ev(D(sp.Rational(2,5)*s,sp.Rational(5,2)*s,s+6,10*s),lambda e:all(e.subs(s,v)==sp.Rational(10,4)*v for v in (0,1,4,7))),"scale 10 km per 4 cm")
# 14
def ok14(c):
    a1,a3,a5=11-c,20-c,56-c
    if a1==0: return False
    q=F(a3,a1)  # b^2
    if q<=1 or F(a5,a3)!=q: return False
    b=sp.sqrt(sp.Rational(q.numerator,q.denominator)); a=sp.Rational(a1)/b
    return all(sp.simplify(a*b**k+c-v)==0 for k,v in ((1,11),(3,20),(5,56)))
mc(14,ev(D(2,3,8,11),ok14),"each c tested for a common ratio b>1")
# 15
mc(15,ev(D(F('0.53'),F('0.65'),F('0.77'),F('0.89')),lambda v:20*(F('0.12')+v)==F('15.40')),"total cost check")
# 16
mc(16,ev(D(sp.Integer(45),sp.Rational(135,2),sp.Integer(135),sp.Integer(225)),lambda v:4*v*sp.pi/180==3*sp.pi),"arc length r*theta")
# 17
AB,BE,EC=60,80,200
CD=sp.Rational(AB*EC,BE)
B=(0,0);Ap=(0,AB);Cp=(BE+EC,0);Dp=(BE+EC,-CD)
gr(17,[sp.sqrt((Dp[0]-Ap[0])**2+(Dp[1]-Ap[1])**2)],"coordinates with similar triangles, distance AD")
# 18
gr(18,[tb for tb in range(15) if 3*(14-tb)+4*tb==47],"exhaustive over table count")
# 19
P=lambda u:500*sp.Rational(6,5)**(u/3)
k=sp.symbols('k')
vals={sp.nsimplify((P(sp.Integer(u)+6)/P(sp.Integer(u))-1)*100) for u in (0,3,6,9)}
gr(19,sorted(vals),"ratio P(t+6)/P(t)")
# 20
m=sp.Rational(42-21,55-22)
gr(20,[21-m*22],"line y-intercept")
# 21 conceptual
Ln=lambda u:64*sp.Rational(1,2)**(sp.Rational(u,12))
mc(21,D(all(sp.simplify(Ln(u+12)/Ln(u))==sp.Rational(1,2) for u in range(13)),
        all(sp.N(Ln(u)-Ln(u+1)-12)==0 for u in range(12)),
        bool(sp.N(Ln(1)-12)==0),
        all(sp.simplify(Ln(u+1)/Ln(u))==sp.Rational(1,2) for u in range(12))),"reasoned: exponent n/12 means halving per 12 frets (choices tested numerically)")
# 22: compare each equation's validity on actual situations
ch=D(lambda r:(F(84,r-2),F(84,r)+7), lambda r:(F(84,r),F(84,r-2)+7), lambda r:(F(84,r+2),F(84,r)+7), lambda r:(F(r-2,84),F(r,84)+7))
true_r=[q for q in range(3,85) if 84%q==0 and 84%(q-2)==0 and 84//(q-2)-84//q==7]
def ok22(eq):
    sols=[]
    for q in range(3,85):
        a,b=eq(q)
        if a==b: sols.append(q)
    return bool(true_r) and sols==true_r
mc(22,ev(ch,ok22),"integer solutions of each equation equal the situation's r=%s"%true_r)
print(json.dumps(out,indent=1))
