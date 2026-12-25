import json
from fractions import Fraction as F
import sympy as sp
x,h,s,w,p,a,t=sp.symbols('x h s w p a t')
R=sp.Rational
out=[]
def mc(q,res,method):
    ok=[k for k,v in res.items() if v]
    ans=ok[0] if len(ok)==1 else ('none' if not ok else 'multiple')
    out.append({"qid":f"math-m2-{q:02d}","answer":ans,"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def gr(q,sols,method):
    sols=list(sols)
    ans=str(sols[0]) if len(sols)==1 else ('none' if not sols else 'multiple')
    out.append({"qid":f"math-m2-{q:02d}","answer":ans,"choice_results":None,"all_answers":[str(v) for v in sols],"method":method})

# 1: segments read from figure
A=lambda T: F(21,2)/35*T
B=lambda T: 14-F(14,35)*T
vA=F(21,2)/35*60; vB=F(14,35)*60
mc(1,{"A":vA==6 and vB==6,"B":A(6)==20 and B(6)==20,"C":A(20)==6 and B(20)==6,
      "D":A(20)-A(0)==6 and B(0)-B(20)==6},"evaluate both graphed lines (from figure) and speeds for each statement")
# 2
e=(x+11)**2-121
mc(2,{k:sp.expand(x*v-e)==0 for k,v in {"A":x,"B":x+22,"C":x-11,"D":x+242}.items()},"x*factor equals expression identically")
# 3
mc(3,{k:v+F(15,100)*v==46 for k,v in {"A":F(6),"B":F("39.1"),"C":F(40),"D":F("52.9")}.items()},"m + 0.15m = 46")
# 4: angle sum; shortest side opposite the smallest angle
mc(4,{k:v+75+75==180 and v<75 for k,v in {"A":F(30),"B":F("37.5"),"C":F(105),"D":F(150)}.items()},"triangle angle sum 180, tip is smallest angle")
# 5
ch={"A":lambda H:20*H+150,"B":lambda H:155*H+20,"C":lambda H:150*H+20,"D":lambda H:600*H+20}
mc(5,{k:f(0)==20 and f(4)==620 and f(2)==320 for k,f in ch.items()},"segment from (0,20) to (4,620) read from figure")
# 6
gr(6,sp.solve(6*p-51,p),"solve 0 = 6p - 51")
# 7
res={}
for k,v in {"A":R(-3,2),"B":R(2,5),"C":R(5,3),"D":R(5,2)}.items():
    res[k]=(v+2)/(v-1)==(v+8)/(v+1)
assert sp.solve((x+2)/(x-1)-(x+8)/(x+1),x)==[R(5,2)]
mc(7,res,"substitute each choice; sympy solve confirms single solution")
# 8
L,W=sp.symbols('L W',positive=True)
gr(8,[sp.simplify(((L*R(135,100))*(W*R(80,100))-L*W)/(L*W)*100)],"(1.35)(0.80)-1 as percent")
# 9
gr(9,[R(360,96)*20],"360*20/96 degrees")
# 10: exact membership on fine grid including endpoints
pts=[F(i,12) for i in range(-240,241)]
truth=[-7<=3*v+5<17 for v in pts]
ch={"A":lambda v:-12<=v<4,"B":lambda v:-4<=v<12,"C":lambda v:-4<v<=4,"D":lambda v:-4<=v<4}
mc(10,{k:[f(v) for v in pts]==truth for k,f in ch.items()},"compare solution sets on rational grid with endpoints")
# 11
data=sorted([14]*7+[15]*6+[16]*2+[17]*8+[18]*2)
assert len(data)==25
med=F(data[12])
mc(11,{k:v==med for k,v in {"A":F(15),"B":F("15.68"),"C":F(16),"D":F(17)}.items()},"13th of 25 sorted values")
# 12
d=sp.sqrt(8**2+15**2)*R(1,2)
mc(12,{k:v==d for k,v in {"A":R(34),"B":R(17),"C":R(23,2),"D":R(17,2)}.items()},"hypotenuse of 8,15 cm (figure) times 0.5 km/cm")
# 13
gr(13,sp.solve(2*50+4*50*(1-p/100)-264,p),"2*50 + 4*50(1-p/100) = 264")
# 14
y=40-R(1,10)*10**2
mc(14,{k:v==y for k,v in {"A":30,"B":38,"C":39,"D":300}.items()},"evaluate Y(10)")
# 15: each equation must hold exactly at the true small-cone count only
true=[n for n in range(27) if 7*n+12*(26-n)==242]
assert len(true)==1
ch={"A":7*s+12*s-242,"B":7*s+12*(26-s)-242,"C":7*s+12*(s-26)-242,"D":12*s+7*(26-s)-242}
model=7*s+12*(26-s)-242
mc(15,{k:sp.solve(v,s)==sp.solve(model,s) and sp.solve(v,s)==[true[0]] for k,v in ch.items()},"model: s small, 26-s large, revenue 242")
# 16
sol=sp.solve(1.0*0+R(3,2)*t+14-(-R(1,2)*t+90),t)
gr(16,[R(3,2)*v+14 for v in sol if 0<=v<=45],"set equations equal, t in [0,45]")
# 17
roots=sp.solve(9*x**2-30*x+25-49,x); g=max(roots)
mc(17,{k:v==g for k,v in {"A":R(-2,3),"B":R(5,3),"C":R(7,3),"D":R(4)}.items()},"greater root of the quadratic")
# 18
ratio=R(166-22,214-22)
T12=22+(214-22)*ratio**3
near=sp.floor(T12+R(1,2))
mc(18,{k:v==near for k,v in {"A":103,"B":100,"C":81,"D":70}.items()},"difference from 22 multiplies by 3/4 every 4 min")
# 19
sols=[v for v in sp.solve((36-2*w)*(22-w)-570,w) if v>0 and 2*v<36 and v<22]
gr(19,[2*v for v in sols],"(36-2w)(22-w)=570, wider = 2w, 0<w<18")
# 20
gr(20,[v for v in sp.solve(sp.Eq((2*a**2-5*a-12)/(a-4),20),a) if v!=4],"solve f(a)=20 with a != 4")
# 21
mc(21,{k:-3*v+28==v for k,v in {"A":F(-14),"B":F(7),"C":F(28,3),"D":F(14)}.items()},"-3x+28 = x")
# 22
P=sp.Poly(4*x**4-37*x**2+9,x)
def ok(e):
    q,r=sp.div(P,sp.Poly(e,x),domain='QQ')
    return r.is_zero and q.degree()==2 and all(c.is_integer for c in q.all_coeffs())
mc(22,{k:ok(v) for k,v in {"A":2*x**2+5*x+3,"B":2*x**2+5*x-3,"C":2*x**2+7*x-3,"D":4*x**2+4*x+1}.items()},"polynomial division with integer quadratic quotient")
print(json.dumps(out,indent=1))
