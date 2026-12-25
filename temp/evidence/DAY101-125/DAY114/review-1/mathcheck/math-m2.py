import json, math
from fractions import Fraction as F
from sympy import Rational as R, symbols, solve, pi, sqrt, simplify, div, expand, Poly

x,a,b,c,r,k,s,n,m,t,p,h = symbols('x a b c r k s n m t p h')
out=[]
def mc(q,res,method):
    true=[L for L,v in res.items() if v]
    ans=true[0] if len(true)==1 else ('none' if not true else 'multiple')
    out.append({"qid":f"math-m2-{q:02d}","answer":ans,"choice_results":{L:bool(v) for L,v in res.items()},"method":method})
def gr(q,vals,method):
    vals=[str(v) for v in vals]
    ans=vals[0] if len(vals)==1 else ('none' if not vals else 'multiple')
    out.append({"qid":f"math-m2-{q:02d}","answer":ans,"choice_results":None,"all_answers":vals,"method":method})
def ch(d,f): return {L:f(v) for L,v in d.items()}
L4=lambda *v: dict(zip("ABCD",v))

# 1
d=(7*3-4)-(2*3-11)
mc(1,ch(L4(0,12,22,30),lambda v:v==d),"f(3)-g(3) evaluated")
# 2
hf=lambda d:5*F(112,100)**d
ds=range(0,15)
mc(2,L4(all(hf(i+1)==hf(i)*F(112,100) and (hf(i+1)-hf(i))/hf(i)==F(12,100) for i in ds),
        all((hf(i+1)-hf(i))/hf(i)==F(112,100) for i in ds),
        all(hf(i+1)-hf(i)==F(112,100) for i in ds),
        hf(0)==F(112,100)),"reasoned: each statement tested against h(d) exactly")
# 3: exists x,y with 3x/2-5/2 < y < ax+b  iff  exists x with (a-3/2)x+b+5/2>0
def nosol(A,B): return A==F(3,2) and not (B+F(5,2)>0)
grid=[(F(i,2),F(j,4)) for i in range(-10,11) for j in range(-40,41)]
T=F(3,2); U=F(-5,2)
sets=L4(lambda A,B:A==T and B<U, lambda A,B:A==T and B<=U, lambda A,B:A==T and B>=U, lambda A,B:A==T)
mc(3,ch(sets,lambda S:all(S(A,B)==nosol(A,B) for A,B in grid)),"solution set of (a,b) giving empty system compared on a rational grid including boundary")
# 4
sol=set(solve(x*(x+14)+49,x))
mc(4,ch(L4({7},{-7},{-7,7},{-14,0}),lambda v:v==sol),"solve quadratic; compare full solution set")
# 5
mc(5,ch(L4(pi/20,pi/10,pi/5,2*pi/5),lambda v:simplify(10*v-2*pi)==0),"10 equal angles sum to 2*pi")
# 6
sols=[(g,v) for g in range(0,100) for v in range(0,100) if 64*g+76*v==1008 and 64*v+76*g==1008+84]
gr(6,sorted({g+v for g,v in sols}),"exhaustive search over wagon counts")
# 7
exprs=L4(lambda P,H:P*H, lambda P,H:F(P*H,5), lambda P,H:F(5*P,H), lambda P,H:F(5*H,P))
mc(7,ch(exprs,lambda e:all(e(P,H)==F(P,5)*H for P in (7,10,33) for H in (1,2,9,13))),"rate p/5 times h, tested on several values")
# 8
sl=solve(Poly(expand(3*x**3-8*x**2+5*x+9-((a*x**2+b*x+c)*(x-2)+r)),x).coeffs(),[a,b,c,r],dict=True)
gr(8,[z[r] for z in sl],"match coefficients")
# 9: parabola read from figure: (0,0), vertex (6,3), (12,0)
co=solve([c, 36*a+6*b+c-3, 144*a+12*b+c, -b/(2*a)-6],[a,b,c],dict=True)[0]
y2=co[a]*4+co[b]*2+co[c]
mc(9,ch(L4(R(4,3),R(5,3),R(2),R(8,3)),lambda v:v==y2),"fit parabola to figure points, evaluate at 2")
# 10
mc(10,ch(L4(122,18,14,10),lambda v:F(42,v+4)==3),"substitute each choice")
# 11
mc(11,ch(L4(143,2125,2250,2375),lambda v:F(v,18)==125),"sum/18=125")
# 12
side=[z for z in solve(R(1,3)*s**2*9-588,s) if z>0]
gr(12,[4*z for z in side],"V=s^2*h/3, perimeter 4s")
# 13
mc(13,ch(L4(15,23,42,45),lambda v:v*3+12==57),"substitute x=3")
# 14
C=F(100); B=C*F(60,100); A=B*F(125,100); pv=(C/A-1)*100
mc(14,ch(L4(12,15,25,33),lambda v:v==math.floor(pv+F(1,2))),f"p={pv}, rounded")
# 15
gr(15,solve((3*k-15)-R(-1,2)*(k+2),k),"slope equation")
# 16
gr(16,[z for z in solve(2*s**2+4*s*7-102,s) if z>0],"surface area 2s^2+28s=102, positive root")
# 17: tip at 0, post at 12, tower center at 12+48
H=F(9)*(12+48)/12
mc(17,ch(L4(36,45,57,80),lambda v:F(v,60)==F(9,12)),"similar triangles, tower 60 ft from shadow tip")
# 18 (angles from figure: Q=76, R=30)
psr=180-30-F(180-76-30,2)
mc(18,ch(L4(113,90,76,67),lambda v:v==psr),"angle sum with bisected angle P")
# 19
ratio=F(21,60)/F(14,100)
mc(19,ch(L4(F(4,10),F(6,10),F(15,10),F(25,10)),lambda v:v==ratio),"conditional probability ratio")
# 20
fs=L4((5,6),(-5,6),(R(1,5),6),(-R(1,5),6))
mc(20,ch(fs,lambda f:f[0]*5==-1 and f[1]==6),"slope product -1 and f(0)=6")
# 21 hours after 6:00
G=lambda t:47+F(10,2)*t; Cl=lambda t:68-F(4,2)*t
mc(21,ch(L4(F(1),F(3,2),F(3),F(7)),lambda v:G(v)==Cl(v)),"linear models equal; choices as hours after 6:00")
# 22
g=3*x**2+5*x+4-11
mc(22,ch(L4(3*x**2+5*x-7,3*x**2+5*x-15,3*x**2+5*x+15,3*x**2-6*x+4),lambda v:expand(v-g)==0),"f(x)-11")
print(json.dumps(out,indent=1))
