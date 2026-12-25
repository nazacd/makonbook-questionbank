import json
from fractions import Fraction as F
import sympy as sp
x,y,k,n,w,d=sp.symbols('x y k n w d')
R=sp.Rational
out=[]
def mc(i,res,method):
    t=[c for c in "ABCD" if res[c]]
    out.append({"qid":f"math-m1-{i:02d}","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),
                "choice_results":{c:bool(res[c]) for c in "ABCD"},"method":method})
def gi(i,vals,method):
    vals=[str(v) for v in vals]
    out.append({"qid":f"math-m1-{i:02d}","answer":vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),
                "choice_results":None,"all_answers":vals,"method":method})
def ch(**kw): return kw

# 01 linear mass model
b,m=sp.symbols('b m'); s=sp.solve([b+50*m-50,b+80*m-62],[b,m])
mc(1,{c:v==s[b] for c,v in ch(A=12,B=30,C=42,D=50).items()},"solve empty+count*mass system")
# 02 smallest integer bus count
need=min(i for i in range(1,100) if 48*i>=310)
enough=lambda i:48*i>=310
mc(2,{"A":all(not enough(i) for i in range(7,100)),
      "B":need==6 and enough(6),
      "C":need==7 and enough(7),
      "D":False},"reasoned: exhaustive integer search gives minimum 7 buses; D constrains riders per bus, which the inequality does not")
# 03 10 hangers, 9 gaps
mc(3,{c:0+9*v==108 for c,v in ch(A=F(9),B=F(10),C=F(108,10),D=F(12)).items()},"first-to-last spans 9 equal gaps")
# 04 factorization into linear factors
p=49*x+x**3-14*x**2
mc(4,{c:sp.expand(e-p)==0 for c,e in ch(A=x*(x-7)**2,B=x*(x+7)**2,C=x*(x-7)*(x+7),D=x*(x-49)*(x-1)).items()},"expand each and compare")
# 05
mc(5,{c:v*10000==18400 for c,v in ch(A=F("0.184"),B=F("1.84"),C=F("18.4"),D=F(184)).items()},"unit conversion")
# 06 graph transformations
g=5*x**2; f=lambda u:u**2
def vertex():
    xv=sp.solve(sp.diff(g,x),x)[0]; return (xv,g.subs(x,xv))
V=vertex()
T={"A":(f(x)+5,(0,5)),"B":(5*f(x),(0,0)),"C":(f(x-5),(5,0)),"D":(f(x/5),(0,0))}
mc(6,{c:sp.expand(e-g)==0 and V==v for c,(e,v) in T.items()},"compare transformed formula and vertex with g")
# 07
T=ch(A=(n-8)/24,B=n/24-8,C=(n+8)/24,D=(n-24)/8)
mc(7,{c:sp.simplify(e.subs(n,24*w+8)-w)==0 for c,e in T.items()},"substitute n=24w+8, must return w")
# 08 boom coordinates
a=sp.atan(R(5,12)); bb=sp.atan(R(3,4))
Q=(65*sp.cos(a),65*sp.sin(a)); Rr=(65*sp.sin(bb),65*sp.cos(bb))
d2=sp.nsimplify(sp.simplify((Q[0]-Rr[0])**2+(Q[1]-Rr[1])**2))
mc(8,{c:sp.simplify(v**2-d2)==0 for c,v in ch(A=2*sp.sqrt(65),B=sp.Integer(27),C=3*sp.sqrt(130),D=sp.Integer(48)).items()},f"coordinates of Q and R, QR^2={d2}")
# 09
C=sp.Integer(180)/n+15
share=sp.Integer(180)/n; per_person=sp.simplify(C-share)
mc(9,{"A":False,"B":False,"C":per_person==15,"D":sp.simplify(n*C-15)==0},"reasoned: 180/n is the shared rental, constant 15 is per-person materials")
# 10
xs=(5-2)*180-(98+121+126+79)
mc(10,{c:v==xs for c,v in ch(A=64,B=106,C=108,D=116).items()},"pentagon angle sum 540 (angles read from figure)")
# 11
av=sp.solve(sp.Eq(-4*x+6,26),x)[0]; kv=av*3+6
mc(11,{c:v==kv for c,v in ch(A=21,B=6,C=-5,D=-9).items()},"solve a from (-4,26), evaluate at 3")
# 12
tot=5*2*d+3*2*(d+6)
mc(12,{c:sp.expand(e-tot)==0 for c,e in ch(A=8*d+18,B=16*d+6,C=16*d+36,D=16*d+96).items()},"sum of round trips")
# 13 curve read from figure: (0,0),(1,128),peak 200,(4,128),(5,0)
a2,b2,c2=sp.symbols('a2 b2 c2')
q=lambda u:a2*u*u+b2*u+c2
s=sp.solve([q(0),q(1)-128,q(5)],[a2,b2,c2]); P=q(x).subs(s)
assert P.subs(x,4)==128
top=sp.solve(sp.diff(P,x),x)[0]; assert P.subs(x,top)==200
mc(13,{c:v==top for c,v in ch(A=R(1),B=R(5,2),C=R(5),D=R(200)).items()},"vertex of the parabola matching the figure's points")
# 14
T=ch(A=y/6,B=y-6,C=y+6,D=6*y)
mc(14,{c:all(e.subs(y,6*t)==t for t in range(-10,11)) for c,e in T.items()},"x from y=6x, tested on points")
# 15
p_,g_=sp.symbols('p g')
s=sp.solve([3*p_+5*g_-R("95.5"),6*p_+7*g_-149],[p_,g_])
gi(15,[s[g_]-s[p_]],f"linear system, paper={s[p_]}, glass={s[g_]}")
# 16
th=sp.symbols('theta')
sols=[t for t in sp.solve(sp.Eq(20+10*th,32),th) if 0<t<2*sp.pi]
gi(16,sols,"perimeter 2r + r*theta = 32 (6/5 = 1.2)")
# 17
tab={2:7,5:13,9:33,12:40}
r=F(tab[9]-tab[5],9-5)
mc(17,{c:F(v)==r for c,v in ch(A="0.2",B="3.3",C="4",D="5").items()},"(y(9)-y(5))/4")
# 18
def meets(kk):
    return sp.solve(sp.Eq(R(3,5)*x+R(6,5),kk*x+3),x)==[6]
mc(18,{c:meets(R(v)) for c,v in ch(A="0.3",B="0.8",C="1.8",D="4.8").items()},"intersection x-coordinate equals 6")
# 19
gi(19,[84-R(84,3)],"cylinder minus one third (cone)")
# 20
xs_=sp.solve(x**2+(8-2)**2-100,x)
gi(20,[max(xs_)-min(xs_)],"substitute y=8")
# 21
ang=15*(2+R(24,60))*sp.pi/180
mc(21,{c:sp.simplify(v-ang)==0 for c,v in ch(A=sp.pi/10,B=14*sp.pi/75,C=sp.pi/5,D=2*sp.pi/5).items()},"15 deg/h * 2.4 h in radians")
# 22
gi(22,[t for t in range(2,1000) if t*(t-1)==90],"n(n-1)=90 ordered home games, exhaustive search")
print(json.dumps(out,indent=1))
