import json, math, random
from fractions import Fraction as F
import sympy as sp
x,y,d,k,a,p = sp.symbols('x y d k a p')
out=[]
def mc(q, res, method):
    t=[c for c,v in res.items() if v]
    ans=t[0] if len(t)==1 else ('none' if not t else 'multiple')
    out.append({"qid":f"math-m1-{q:02d}","answer":ans,"choice_results":res,"method":method})
def gi(q, vals, method):
    vals=[str(v) for v in vals]
    ans=vals[0] if len(vals)==1 else ('none' if not vals else 'multiple')
    out.append({"qid":f"math-m1-{q:02d}","answer":ans,"choice_results":None,"all_answers":vals,"method":method})

# 1: figure: p = angle between rays +x and up-t at line a; q = between rays -x and down-t at line b
def ang(u,v): return math.degrees(math.acos((u[0]*v[0]+u[1]*v[1])/math.hypot(*u)/math.hypot(*v)))
S=[]
for th in [20,37,45,58,60,75,110,140]:
    t=(math.cos(math.radians(th)),math.sin(math.radians(th)))
    S.append((ang((1,0),t), ang((-1,0),(-t[0],-t[1]))))
eq={"A":lambda p,q:p+q-90,"B":lambda p,q:p+q-180,"C":lambda p,q:p-q,"D":lambda p,q:p-2*q}
mc(1,{c:all(abs(f(*s))<1e-9 for s in S) for c,f in eq.items()},"alternate exterior angles from figure, tested at several transversal slopes")
# 2
least=next(n for n in range(1,100) if n*26>=90+72)
mc(2,{c:int(v)==least for c,v in zip("ABCD",[3,4,6,7])},"least n with 26n >= 162")
# 3
pts=[(-2,1),(1,7),(3,11)]
m=F(7-1,3); b=1-m*(-2); assert all(m*X+b==Y for X,Y in pts)
mc(3,{c:m*(X-4)+b==Y for c,(X,Y) in zip("ABCD",[(-1,11),(3,15),(7,11),(7,15)])},"test y = f(x-4)")
# 4
s1=2400*F(5,4); add=s1*F(11,10)-s1
mc(4,{c:v==add for c,v in zip("ABCD",[240,300,900,3300])},"10% of length after first season")
# 5
L,W,H=12,9,3; area=L*W+2*L*H+2*W*H
mc(5,{c:v==area for c,v in zip("ABCD",[234,252,324,342])},"top plus four sides")
# 6
fs={"A":5*x+12,"B":12*x+5,"C":x/5+12,"D":-5*x+12}
mc(6,{c:sp.simplify(f.subs(x,x+1)-f-5)==0 for c,f in fs.items()},"f(x+1)-f(x)=5")
# 7
tab=[(0,8),(10,13),(20,18)]
fs={"A":x/2,"B":5*x+8,"C":8*x+sp.Rational(1,2),"D":x/2+8}
mc(7,{c:all(f.subs(x,X)==Y for X,Y in tab) for c,f in fs.items()},"test table rows")
# 8
common=sorted(set(sp.solve((x-7)*(x+3),x))&set(sp.solve((x-7)*(x+11),x)))
gi(8,common,"intersection of zero sets")
# 9
gi(9,[(F(9,2)+3)*12],"(4.5+3)*12")
# 10
r,bn=sp.symbols('r bn')
sol=sp.solve([2*r+bn-37,r+bn-23],[r,bn],dict=True)
gi(10,[s[r] for s in sol],"solve 2r+b=37, r+b=23 from figure")
# 11
data=[(5,2),(15,8),(20,6),(25,3),(30,9),(35,10),(40,9),(45,13),(50,12),(55,12)]
res={X:abs(Y-(F(1,5)*X+2)) for X,Y in data}
mx=max(res.values()); far=[X for X in res if res[X]==mx]
mc(11,{c:far==[v] for c,v in zip("ABCD",[15,25,45,55])},"points and line y=0.2x+2 read from figure; largest |residual|")
# 12
f=sp.Rational(1,2)*(x-4)**2+3
assert [f.subs(x,i) for i in (0,2,4,6,8)]==[11,5,3,5,11]
gi(12,[sp.minimum(f,x,sp.Interval(0,8))],"parabola read from figure, minimum on [0,8]")
# 13
tn=F(3*2,3*7)
mc(13,{c:v==tn for c,v in zip("ABCD",[F(2,7),F(6,7),F(18,7),F(7,2)])},"scaled legs ratio")
# 14
hi=[61,68,57,72,64]
gi(14,[max(hi)-min(hi)],"max-min of highs")
# 15
T=d/60+d/40
fs={"A":2*d/100,"B":2*d/50,"C":5*d/120,"D":100*d}
mc(15,{c:sp.simplify(e-T)==0 for c,e in fs.items()},"d/60+d/40")
# 16
E=(5*x**3+9*x)+(4*x**2-3*x)
fs={"A":5*x**3+4*x**2+6*x,"B":5*x**3+4*x**2+12*x,"C":9*x**3+6*x,"D":9*x**5+6*x}
mc(16,{c:sp.expand(e-E)==0 for c,e in fs.items()},"polynomial identity")
# 17
A,B,C=sp.symbols('A B C')
q=A*x**2+B*x+C
s=sp.solve([q.subs(x,0)-4,q.subs(x,3)+5,sp.diff(q,x).subs(x,3)],[A,B,C],dict=True)[0]
f=q.subs(s)
mc(17,{c:len(sp.solveset(f+sp.Rational(v,2)-7,x,sp.S.Reals))==1 for c,v in zip("ABCD",[6,8,12,24])},"fit from vertex and y-intercept; count real roots per k")
# 18
carts={"A":(11,12),"B":(8,17),"C":(16,8),"D":(7,14)}
mc(18,{c:3*X+5*Y<=100 and Y>=2*X for c,(X,Y) in carts.items()},"test both inequalities")
# 19
tot=sp.rad(75)+3*sp.pi/8
mc(19,{c:sp.simplify(v*sp.pi-tot)==0 for c,v in zip("ABCD",[sp.Rational(7,12),sp.Rational(19,24),sp.Rational(29,24),sp.Rational(19,12)])},"75 deg in radians plus 3pi/8")
# 20
s=sp.solve([q.subs(x,0)-8,q.subs(x,6)-8,q.subs(x,3)-26],[A,B,C],dict=True)[0]
f=q.subs(s); assert s[A]<0
mc(20,{c:len(sp.solveset(f-v,x,sp.Interval(0,6)))==2 for c,v in zip("ABCD",[3,6,20,26])},"count solutions on [0,6]")
# 21
z=sp.solve(-3*p**2+48*p-117,p)
assert len(z)==2
gi(21,[sum(z)/2],"average of the two zeros")
# 22
m=F(5-1,4+2); b=1-m*(-2)
f=sp.Rational(m.numerator,m.denominator)*x+sp.Rational(b.numerator,b.denominator)
gi(22,sp.solve(f.subs(x,3*a)-2*f.subs(x,a),a),"line through labeled points; solve f(3a)=2f(a)")
print(json.dumps(out,indent=1))
