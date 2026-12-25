import json, math
from fractions import Fraction as F
import sympy as sp
x,y,t,r,n,f,k=sp.symbols('x y t r n f k',real=True)
out=[]
def mcq(q,res,m):
    true=[c for c,v in res.items() if v]
    a=true[0] if len(true)==1 else ('none' if not true else 'multiple')
    out.append({"qid":"math-m2-%02d"%q,"answer":a,"choice_results":{c:bool(v) for c,v in res.items()},"method":m})
def grid(q,sols,m):
    s=[str(v) for v in sols]
    a=s[0] if len(s)==1 else ('none' if not s else 'multiple')
    out.append({"qid":"math-m2-%02d"%q,"answer":a,"choice_results":None,"all_answers":s,"method":m})

# 1: what does the 10 mean; compare each reading with the model's own quantities
d=lambda u:F(4,100)*(10-u)**2
level=sp.solve(sp.Rational(4,100)*(10-t)**2,t)
rates={(d(F(i,10))-d(F(i+1,10)))*10 for i in range(100)}
mcq(1,{"A":level==[10],"B":d(0)==10,"C":rates=={10},"D":d(10)==10},"reasoned: d(t)=0 only at t=10; d(0)=4, d(10)=0, fall rate is not constant")
# 2
mcq(2,{c:4*v-1==3*(v+2) for c,v in zip("ABCD",[3,7,9,27])},"test 4x-1=3(x+2)")
# 3
mcq(3,{c:v==110*2**3 for c,v in zip("ABCD",[660,880,990,1760])},"F(3)=110*2^3")
# 4
grid(4,sp.solve(sp.Eq(14,n*8),n),"14=8n")
# 5
ch={"A":-3*t,"B":120-3*t,"C":240+3*t,"D":240-3*t}
mcq(5,{c:sp.expand(h+3*t-240)==0 for c,h in ch.items()},"heights sum to 240 identically")
# 6
m=F(80)
for _ in range(3): m-=F(5,100)*80
mcq(6,{c:v==m for c,v in zip("ABCD",[68,65,12,4])},"subtract 5% of 80 three times")
# 7
ch={"A":sp.Rational(-5,2),"B":sp.Rational(2,5),"C":sp.Rational(5,2),"D":sp.Integer(5)}
mcq(7,{c:sp.expand(2*v**2-(2*k+5)*v+5*k)==0 for c,v in ch.items()},"substitute; must vanish identically in k")
# 8
p=sp.Poly((x+4)*(x+5),x).all_coeffs()
grid(8,[p[2]-p[1]],"expand, c-b")
# 9 : compare solution sets over all possible f
conds={"A":lambda v:F(v,250)<=F(3,100),"B":lambda v:F(4+v,250)<=F(3,100),"C":lambda v:F(4+v,100)<=F(3,100),"D":lambda v:F(4,150)+F(v,100)<=F(3,100)}
truth=[F(4+v,150+100)<=F(3,100) for v in range(101)]
mcq(9,{c:[g(v) for v in range(101)]==truth for c,g in conds.items()},"match solution set over f=0..100")
# 10
ch={"A":lambda u:80*0.5**u,"B":lambda u:80*0.5**(8*u),"C":lambda u:80*(1/8)**(u/2),"D":lambda u:80*0.5**(u/8)}
mcq(10,{c:all(math.isclose(g(8*j),80/2**j,rel_tol=1e-12) for j in range(6)) for c,g in ch.items()},"halves every 8 days")
# 11
sols=[(c,240-c) for c in range(241) if F(11,10)*c+F(8,10)*(240-c)==240*F(1025,1000)]
finals=[F(11,10)*c for c,b in sols]
mcq(11,{c:finals==[v] for c,v in zip("ABCD",[198,180,60,48])},"search planned color pages; final=1.1c")
# 12
grid(12,[v for v in range(0,10000) if F(6*14+9*v,6+v)==11],"search mean=11")
# 13 coordinates
def pt(h): a=math.radians(90-30*h); return (math.cos(a),math.sin(a))
O,A,B=(0,0),pt(2),pt(7)
u=(O[0]-A[0],O[1]-A[1]); v=(B[0]-A[0],B[1]-A[1])
ang=math.degrees(math.acos((u[0]*v[0]+u[1]*v[1])/math.hypot(*u)/math.hypot(*v)))
assert abs(ang-round(ang))<1e-9
grid(13,[round(ang)],"coordinates, angle at mark 2")
# 14
ch={"A":sp.Integer(-5),"B":5*x-20,"C":-5*x+20,"D":-5*x}
mcq(14,{c:sp.sympify(g).subs(x,-4)==-sp.sympify(g).subs(x,4) for c,g in ch.items()},"test f(-4)=-f(4)")
# 15 figure: line k through (0,1),(4,3)
slope=F(3-1,4-0); perp=-1/slope
ch={"A":(1,2,10),"B":(2,1,1),"C":(2,1,11),"D":(2,-1,5)}
mcq(15,{c:F(-a,b)==perp and a*4+b*3==e for c,(a,b,e) in ch.items()},"perpendicular to k (figure) through P(4,3)")
# 16 figure: sides 25,25, base 14
h=sp.symbols('h',positive=True)
grid(16,[sp.Rational(1,2)*14*s for s in sp.solve(h**2+7**2-25**2,h)],"altitude bisects base; area")
# 17
s=sp.symbols('s')
sol=sp.solve(sp.Eq((s+sp.Rational(3,2))/12,sp.Rational(2,3)),s)
mcq(17,{c:sol==[v] for c,v in zip("ABCD",[sp.Rational(33,2),sp.Rational(19,2),8,sp.Rational(13,2)])},"(s+1.5)/12=2/3")
# 18
P=lambda u:48000+F(27000-48000,2)*u
ratio=sp.sqrt(sp.Rational(27000,48000)); assert ratio==sp.Rational(3,4)
Q=lambda u:48000*F(3,4)**u
a,b,c_,d_=P(1),Q(1),P(4),Q(4)
mcq(18,{"A":a>b and c_>d_,"B":b>a and d_>c_,"C":a>b and d_>c_,"D":b>a and c_>d_},"linear and exponential fits at t=1,4")
# 19
mcq(19,{c:F(v,36)==F(15,20) for c,v in zip("ABCD",[24,27,31,48])},"test proportion")
# 20
grid(20,[F(6,10)*(21-1)/8],"20 gaps*0.6 / radius 8")
# 21 figure: points read from graph
pts={-2:-5,0:-2,2:1}
assert F(pts[0]-pts[-2],2)==F(pts[2]-pts[0],2)
mcq(21,{c:v==pts[-2]+pts[2] for c,v in zip("ABCD",[-4,-2,1,6])},"f(-2)+f(2) read from figure")
# 22
rp=sp.symbols('rp',positive=True)
grid(22,sp.solve(2*sp.pi*rp**2+2*sp.pi*rp*5-48*sp.pi,rp),"positive root")
print(json.dumps(out,indent=1))
