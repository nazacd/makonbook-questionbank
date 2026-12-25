import json
from fractions import Fraction as F
import sympy as sp
x,y,d,t,p,k,n=sp.symbols('x y d t p k n')
R=sp.Rational
out=[]
def mcq(i,res,method):
    true=[c for c,v in res.items() if v]
    ans=true[0] if len(true)==1 else ('none' if not true else 'multiple')
    out.append({"qid":"math-m1-%02d"%i,"answer":ans,"choice_results":{c:bool(v) for c,v in res.items()},"method":method})
def grid(i,vals,method):
    vals=list(dict.fromkeys(str(v) for v in vals))
    ans=vals[0] if len(vals)==1 else ('none' if not vals else 'multiple')
    out.append({"qid":"math-m1-%02d"%i,"answer":ans,"choice_results":None,"all_answers":vals,"method":method})

# 1: P(1,5), Q(3,2) read from figure
m=F(2-5,3-1)
mcq(1,{c:v==m for c,v in dict(A=F(-3),B=F(-3,2),C=F(-2,3),D=F(3,2)).items()},"slope from grid points (1,5),(3,2)")

# 2: compare each description with 6<=d<6.5 on a fine exact sample including endpoints
S=[F(i,1000) for i in range(5500,7001)]
tray=[6<=v<F(13,2) for v in S]
desc={'A':lambda v:6<=v<F(13,2),'B':lambda v:6<v<=F(13,2),'C':lambda v:6<=v<=F(13,2),'D':lambda v:6<v<F(13,2)}
mcq(2,{c:[f(v) for v in S]==tray for c,f in desc.items()},"exact sample of diameters including endpoints")

f3=lambda v:(2*v-7)*(v+3)
mcq(3,{c:f3(v)==0 for c,v in dict(A=F(-7),B=F(-7,2),C=F(3),D=F(7,2)).items()},"substitute each input")

target=(5*x**3-2*x)+(x**2+6*x)-x**3
mcq(4,{c:sp.expand(v-target)==0 for c,v in dict(A=4*x**3+7*x**2-2*x,B=4*x**3+x**2+4*x,C=4*x**3+x**2+8*x,D=x**2+4*x+5).items()},"polynomial identity")

est=F(12+8,300+100)*45000
mcq(5,{c:v==est for c,v in dict(A=2250,B=2700,C=3600,D=5400).items()},"pooled proportion 20/400 times 45000")

# 6: coordinates, E outside square
A,B,C,D=(0,1),(1,1),(1,0),(0,0)
A,B,C=[sp.Matrix(v) for v in (A,B,C)]
E=sp.Matrix([1+sp.sqrt(3)/2,R(1,2)])
assert all(sp.simplify((P-Q).norm()-1)==0 for P,Q in [(B,C),(B,E),(C,E)])
u,v=A-B,E-B
ang=sp.acos(sp.simplify(u.dot(v)/(u.norm()*v.norm())))*180/sp.pi
mcq(6,{c:sp.simplify(ang-val)==0 for c,val in dict(A=105,B=135,C=150,D=180).items()},"coordinates of square plus outward equilateral triangle; angle ABE")

G=lambda m_:2000-45*m_
assert G(12)==1460
mcq(7,{'A':G(12)==1460,'B':(2000-G(12))==1460,'C':G(1460)==12,'D':all(G(i-1)-G(i)==1460 for i in range(1,13))},"reasoned: G gives glaze left; each interpretation tested against G")

grid(8,[s for s in sp.solve(x**2-R(144,100),x) if s>0],"positive root of x^2=1.44")

# 9: the meeting point satisfies west crew position y=0.7d and east crew position y=18-0.5d
true_d=R(18)/(R(7,10)+R(5,10)); true=(true_d,R(7,10)*true_d)
W,Ea=R(7,10),R(5,10)
systems=dict(A=[y-W*d,y-Ea*d],B=[y-W*d,y-18-Ea*d],C=[y-18+W*d,y-Ea*d],D=[y-W*d,y-18+Ea*d])
mcq(9,{c:sp.solve(s,[d,y],dict=True)==[{d:true[0],y:true[1]}] for c,s in systems.items()},"system solution must equal the physical meeting day and point")

# 10
f10=sp.expand(4*(x+1)+3)
assert sp.expand(f10.subs(x,x-1)-(4*x+3))==0
grid(10,[f10.subs(x,5)],"f(x)=4x+7")

mcq(11,{c:v==F(60,75) for c,v in dict(A=F(4,5),B=F(5,4),C=F(8),D=F(15)).items()},"I(75)=60/75")

grid(12,[s for s in range(0,100) if 74-14-6*s==12],"search shelves: 74-14-6s=12")

vol=R(4,3)*sp.pi*R(9,2)**3
mcq(13,{c:sp.simplify(vol-v)==0 for c,v in dict(A=27*sp.pi,B=R(243,2)*sp.pi,C=R(729,2)*sp.pi,D=972*sp.pi).items()},"(4/3)pi(4.5)^3")

eqs=dict(A=3*x+7*y,B=3*x-7*y,C=7*x+3*y,D=7*x-3*y)
mcq(14,{c:all(e.subs({x:a,y:b})==0 for a,b in [(0,0),(-6,14)]) for c,e in eqs.items()},"substitute both points")

sols=sp.solve([y-(x-3)**2,y-(x+7)**2],[x,y],dict=True)
pts={(s[x],s[y]) for s in sols}
mcq(15,dict(A=len(pts)==0,B=pts=={(2,1)},C=pts=={(-2,5)},D=pts=={(-2,25)}),"solve system")

grid(16,sp.solve(R(16,10)*(1-p/100)-R(112,100),p),"1.6(1-p/100)=1.12")

a=sp.symbols('a')
sol=sp.solve(a+5*a+3*a-108,a)
grid(17,[max(s,5*s,3*s) for s in sol],"a+5a+3a=108")

tab=[(1,F(4,5)),(2,F(16,5)),(3,F(36,5))]
c8=F(4,5)
mcq(18,{c:all(fn(i)==v for i,v in tab) for c,fn in dict(A=lambda i:c8*i,B=lambda i:F(8,5)*i,C=lambda i:c8*i**2,D=lambda i:c8*4**(i-1)).items()},"test each table row")

# 19: P at origin, D at (q,0), C at (q+15,0); A=(q,12), B=(q+15,20) collinear with P
q=sp.symbols('q',positive=True)
qs=sp.solve(12*(q+15)-20*q,q)
PB=sp.sqrt((qs[0]+15)**2+400)
mcq(19,{c:sp.simplify(PB-v)==0 for c,v in dict(A=R(119,2),B=R(85,2),C=R(75,2),D=R(51,2)).items()},"collinearity of P,A,B then distance PB")

cx,cy=-3,4
lines=dict(A=(2,-2),B=(2,-10),C=(-2,-2),D=(-2,5))
mcq(20,{c:m_*cx+b==cy for c,(m_,b) in lines.items()},"line must pass through center (-3,4)")

c=sp.log(4,3)
Y=sp.Integer(3)**(2*c+1)
mcq(21,{k_:abs(sp.N(Y-v,50))<sp.Float('1e-40') for k_,v in dict(A=9,B=19,C=24,D=48).items()},"3^(2log_3 4+1), 50-digit evaluation")

slope=(F(8)-F(7,2))/(10-4)
ks=4+(17-F(7,2))/slope
assert 4<=ks<=30
grid(22,[ks],"linear through (4,3.5),(10,8); solve h=17")
print(json.dumps(out,indent=1))
