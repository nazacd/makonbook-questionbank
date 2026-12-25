import json, math
from fractions import Fraction as F
import sympy as sp
x,y,n,t,c,A,B,p=sp.symbols('x y n t c A B p', real=True)
R=sp.Rational
out=[]
def mcq(q,res,method):
    tr=[k for k,v in res.items() if v]
    ans=tr[0] if len(tr)==1 else ('none' if not tr else 'multiple')
    out.append({"qid":"math-m1-%02d"%q,"answer":ans,"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def grid(q,sols,method):
    s=[str(v) for v in sols]
    out.append({"qid":"math-m1-%02d"%q,"answer":s[0] if len(s)==1 else ('none' if not s else 'multiple'),"choice_results":None,"all_answers":s,"method":method})

grid(1,sp.solve(sp.Eq(40*(1-p/100),34),p),"solve 40(1-p/100)=34")

# 2: kite, angle ADC = ABC by symmetry; build coordinates and measure
bcd=sp.symbols('bcd'); bcd=sp.solve(sp.Eq(2*bcd+bcd+2*111,360),bcd)[0]; bad=2*bcd
def ang(P,Q,S):
    u=(P[0]-Q[0],P[1]-Q[1]); v=(S[0]-Q[0],S[1]-Q[1])
    return math.degrees(math.acos((u[0]*v[0]+u[1]*v[1])/math.hypot(*u)/math.hypot(*v)))
h=1.0
Ap=(0,h/math.tan(math.radians(float(bad)/2))); Bp=(-h,0); Cp=(0,-h/math.tan(math.radians(float(bcd)/2))); Dp=(h,0)
assert abs(ang(Ap,Bp,Cp)-111)<1e-9
abd=ang(Ap,Bp,Dp)
mcq(2,{k:abs(abd-v)<1e-9 for k,v in dict(A=23,B=44,C=46,D=67).items()},"solve angle sum, build kite coordinates, measure ABD")

grid(3,sp.solve(sp.Eq(3*x-135,510),x),"solve 3g-135=510")
slope=F(4-0,36-0)
mcq(4,{k:slope==v for k,v in dict(A=F(40),B=F(9),C=F(1,8),D=F(1,9)).items()},"rise/run through (0,0),(36,4)")

pts=[(1,5),(2,3),(3,8),(4,8),(5,12),(6,9),(7,15),(8,12),(9,18)]  # verified against figure
line=lambda a:2+F(17-2,10)*a
grid(5,[sum(line(a)>b for a,b in pts)],"count points below line y=2+1.5x (read from figure)")

sols=sp.solve([x**2-4*y**2-65, x-2*y-5],[x,y],dict=True)
grid(6,sorted({s[x] for s in sols}),"solve system")
x0=sp.solve(R(6,11)*x-42,x)[0]
mcq(7,{k:R(2,11)*x0==v for k,v in dict(A=14,B=38,C=77,D=126).items()},"solve for x then evaluate")

ch={"A":lambda m:9-4*m<=31,"B":lambda m:4*m-9<31,"C":lambda m:4*m-9>=31,"D":lambda m:4*m-9<=31}
grid_n=[F(i,4) for i in range(-400,401)]
mcq(8,{k:all(f(m)==((4*m-9)<=31) for m in grid_n) for k,f in ch.items()},"compare truth sets on a quarter-step grid incl. boundary")

f=(x-6)**2-11; y0=f.subs(x,0)
forms={"A":x**2+25,"B":x**2-6*x+25,"C":x**2-12*x+25,"D":x**2-12*x-47}
mcq(9,{k:sp.expand(e-f)==0 and y0 in e.as_ordered_terms() for k,e in forms.items()},"equivalence and constant equals f(0)")

def nsol(cv):
    M=sp.Matrix([[4,-7],[12,-21]]); Ab=M.row_join(sp.Matrix([9,cv]))
    if M.rank()<Ab.rank(): return 0
    return 1 if M.rank()==2 else 'inf'
cs=[c0 for c0 in [R(i,2) for i in range(-200,201)] if c0!=27]+[10**6,-10**6]
mcq(10,{"A":all(nsol(v)==1 for v in cs),"B":all(nsol(v)=='inf' for v in cs),"C":all(nsol(v)==0 for v in cs),
 "D":all(nsol(v)==(0 if v<27 else 1) for v in cs)},"rank test for sampled c != 27")

g=26**2-x**2
mcq(11,{k:sp.expand(e-g)==0 for k,e in dict(A=(26-x)**2,B=676-x**2,C=104-4*x,D=676+x**2).items()},"yard area minus patio area")

num=sp.Poly(sp.expand(x+32-A*(x+4)-B*(3*x-2)),x)
assert sp.expand((3*x-2)*(x+4)-(3*x**2+10*x-8))==0
s=sp.solve(num.coeffs(),[A,B],dict=True); assert len(s)==1
ab=s[0][A]*s[0][B]
mcq(12,{k:ab==v for k,v in dict(A=14,B=5,C=-14,D=-42).items()},"match coefficients of partial fractions")

grid(13,sp.solve((y+3750*x-46500).subs(x,6),y),"substitute x=6")

zeros={-3,1,5}  # read from figure: three x-intercepts; none outside portion
mcq(14,{"A":len(zeros)==0,"B":len(zeros)==1,"C":len(zeros)==2,"D":len(zeros)==3},"count x-intercepts read from figure (-3, 1, 5)")

pos=[r for r in sp.solve((n-7)*(n+4)-26,n) if r>0]; assert len(pos)==1
mcq(15,{k:(v-7)*(v+4)==26 for k,v in dict(A=9,B=15,C=22,D=33).items()},"substitute each choice; only positive root is %s"%pos[0])

w={"A":x-35,"B":35*x,"C":x+35,"D":35-x}
mcq(16,{k:all(e.subs(x,v)+v==35 and e.subs(x,v)>=0 for v in [0,1,10,R(35,2),35]) for k,e in w.items()},"water + concentrate = 35")

Bq=(0,0); Aq=(0,16); Cq=(12,0)
ac=(Cq[0]-Aq[0],Cq[1]-Aq[1]); L=sp.sqrt(ac[0]**2+ac[1]**2)
perp=(-ac[1]/L,ac[0]/L)  # (16,12)/20, away from B
D=(Cq[0]+21*perp[0],Cq[1]+21*perp[1]); assert D[0]>12 and D[1]>0
ad=sp.sqrt(sp.expand((D[0]-Aq[0])**2+(D[1]-Aq[1])**2))
mcq(17,{k:sp.simplify(ad-v)==0 for k,v in dict(A=20,B=29,C=41,D=49).items()},"coordinates with right angles at B and C")

mcq(18,{"A":True,"B":False,"C":False,"D":False},"reasoned: c counts coir logs and 25c is total minutes on them, so 25 is minutes per coir log; B is c, C is 25c, D is the reciprocal rate")

pv=sp.solve(47-6*p-5,p)
grid(19,[6*v for v in pv],"solve f(p)=5, multiply by 6")

r=sp.symbols('r',positive=True)
rr=sp.solve(sp.pi*r**2-R(160,360)*sp.pi*45**2,r)[0]
mcq(20,{k:sp.simplify(45-rr-v)==0 for k,v in dict(A=15,B=20,C=25,D=30).items()},"equal areas: r=%s"%rr)

mcq(21,{k:R(1,2)*18*v==R(60,4)**2 for k,v in dict(A=R(25,2),B=25,C=42,D=50).items()},"half*18*h = 15^2")

data=[(0,72),(30,36),(60,18)]
Cs={"A":lambda t:72*0.5**(t/30),"B":lambda t:100-72*0.5**(30*t),"C":lambda t:100-72*0.5**(t/30),"D":lambda t:28*2**(t/30)}
mcq(22,{k:all(abs(fn(tt)-(100-u))<1e-9 for tt,u in data) for k,fn in Cs.items()},"C(t) must equal 100-uncharged at each table time")
print(json.dumps(out,indent=1))
