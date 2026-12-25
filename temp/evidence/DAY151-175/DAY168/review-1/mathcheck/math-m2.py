import json, math, random, itertools
from fractions import Fraction as F
import sympy as sp

out=[]
def mcq(i,res,method):
    t=[k for k,v in res.items() if v]
    out.append({"qid":f"math-m2-{i:02d}","answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),
                "choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def grid(i,sols,method):
    s=[str(v) for v in sols]
    out.append({"qid":f"math-m2-{i:02d}","answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),
                "choice_results":None,"all_answers":s,"method":method})
x,t,a,b,c,L,p=sp.symbols('x t a b c L p')

# 1: n/2 leaves, each w*h cm^2 = w*h/10^4 m^2, g g/m^2
rnd=random.Random(1); samples=[(2*rnd.randint(1,500),rnd.randint(1,50),rnd.randint(1,50),rnd.randint(20,300)) for _ in range(50)]
def mass(n,w,h,g): return sum(F(w,100)*F(h,100)*g for _ in range(n//2))/1000
dens={"A":10**7,"B":200000,"C":20000,"D":2*10**7}
mcq(1,{k:all(F(n*w*h*g,d)==mass(n,w,h,g) for n,w,h,g in samples) for k,d in dens.items()},"exact unit conversion on random samples")

# 2
sol=sp.solve(sp.Eq(L-sp.Rational(2,3)*L,4),L)
mcq(2,{k:v in sol for k,v in {"A":sp.Rational(14,3),"B":6,"C":8,"D":12}.items()},"solve L/3=4")

# 3: build triangles numerically, intersect bisector rays, solve for angle A with BEC=29
def bec_and_a(A,B):
    C=180-A-B
    Bp=(0.0,0.0); Cp=(1.0,0.0)
    ab=math.sin(math.radians(C))/math.sin(math.radians(A))
    Ap=(ab*math.cos(math.radians(B)),ab*math.sin(math.radians(B)))
    d1=(math.cos(math.radians(B/2)),math.sin(math.radians(B/2)))
    ext=(180-C)/2  # angle ACD = 180 - C, ray CD along +x
    d2=(math.cos(math.radians(ext)),math.sin(math.radians(ext)))
    det=d1[0]*(-d2[1])+d2[0]*d1[1]
    s=(Cp[0]*(-d2[1]))/det
    E=(s*d1[0],s*d1[1])
    u=(Bp[0]-E[0],Bp[1]-E[1]); v=(Cp[0]-E[0],Cp[1]-E[1])
    return math.degrees(math.acos((u[0]*v[0]+u[1]*v[1])/math.hypot(*u)/math.hypot(*v)))
vals=set()
for B in (10,35,60,90,110):
    lo,hi=0.5,179.5-B
    for _ in range(100):
        m=(lo+hi)/2
        if bec_and_a(m,B)<29: lo=m
        else: hi=m
    vals.add(round(lo,6))
grid(3,[int(v) if v==int(v) else v for v in sorted(vals)],"coordinate construction of bisectors, bisection for A over several B")

# 4
r=F(-14,3)
mcq(4,{k:lo<r<hi for k,(lo,hi) in {"A":(4,5),"B":(-4,-3),"C":(-5,-4),"D":(-6,-5)}.items()},"x=-14/3")

# 5
f=sp.interpolate([(10,4),(20,6),(30,8)],x); inc=sp.simplify(f.subs(x,x+5)-f)
mcq(5,{k:inc==v for k,v in {"A":5,"B":sp.Rational(5,2),"C":2,"D":1}.items()},"linear interpolation, f(x+5)-f(x)")

# 6
def minv(av): 
    cp=sp.solve(sp.diff(x*(x-av),x),x)[0]; return (x*(x-av)).subs(x,cp)
mcq(6,{k:v>0 and minv(v)==-16 for k,v in {"A":64,"B":32,"C":16,"D":8}.items()},"vertex value equals -16")

# 7
data=[F(5,6),F(7,12),F(3,8),F(1,2),F(4,5)]; med=sorted(data)[2]
mcq(7,{k:v==med for k,v in {"A":F(3,8),"B":F(1,2),"C":F(7,12),"D":F(4,5)}.items()},"sort fractions")

# 8
res={}
for k,v in {"A":180,"B":90,"C":45,"D":F(18,5)}.items():
    res[k]=all(F(1,5)*av+F(1,5)*(v-av)==18 for av in (0,1,F(7,3)))
mcq(8,res,"0.2(a+b)=18")

# 9
ratio=sp.sqrt(sp.Rational(80,45)); other=sp.Rational(45,6)
assert other>=6
grid(9,[2*(6+other)*ratio],"linear scale sqrt(80/45), perimeter scaled")

# 10: intercepts read from figure (24,0),(0,16)
s=sp.solve([a*24-480, b*16-480],[a,b])
mcq(10,{k:s[b]==v for k,v in {"A":30,"B":24,"C":20,"D":16}.items()},"intercepts (24,0),(0,16) from figure")

# 11
fx=(3*x-5)/(x-2)
mcq(11,{k:len(sp.solve(sp.Eq(fx,v),x))==0 for k,v in {"A":3,"B":sp.Rational(5,2),"C":2,"D":sp.Rational(5,3)}.items()},"f(x)=v has no solution")

# 12
least=next(k for k in range(-1000,1000) if 196-12*k<0)
mcq(12,{k:v==least for k,v in {"A":2,"B":16,"C":17,"D":50}.items()},"smallest integer with negative discriminant")

# 13
total=40+sum(F(13,2) for _ in range(8))
grid(13,[total],"40+8*6.5 (total includes the initial 40 kg)")

# 14
h=-5*t**2+13*t+6
land=max(sp.solve(h,t))
ch={"A":(-(5*t-2)*(t+3),[-2,3,5,-1]),"B":(-(5*t+2)*(t-3),[5,2,-3]),"C":(-5*t*(t-sp.Rational(13,5))+6,[-5,sp.Rational(13,5),-sp.Rational(13,5),6]),"D":(-5*(t-sp.Rational(13,10))**2+sp.Rational(289,20),[-5,sp.Rational(13,10),-sp.Rational(13,10),sp.Rational(289,20)])}
mcq(14,{k:sp.expand(e-h)==0 and land in [abs(q) for q in cs] for k,(e,cs) in ch.items()},f"equivalence and landing time {land} appears as the constant in a factor or term")

# 15
grid(15,[P for P in range(0,1000) if 4*P-P==21],"search: shells=4*pearls and shells-pearls=21")

# 16
est=240*F(40-26,40)
mcq(16,{k:v==est for k,v in {"A":84,"B":156,"C":214,"D":226}.items()},"240*14/40")

# 17
run=4/sp.tan(sp.pi/6); base=6+2*run
mcq(17,{k:sp.simplify(base-v)==0 for k,v in {"A":6+8*sp.sqrt(3)/3,"B":6+4*sp.sqrt(3),"C":6+8*sp.sqrt(3),"D":22}.items()},"base=6+2*4/tan30")

# 18
s_=sp.symbols('s',positive=True); area=sum(s_*s_ for _ in range(6))
mcq(18,{k:sp.expand(v-area)==0 for k,v in {"A":4*s_**2,"B":6*s_**2,"C":s_**3,"D":6*s_**3}.items()},"six square faces")

# 19
grid(19,sp.solve(sp.Eq(sp.sqrt(x**2+6*x+30),x+4),x),"sympy solve radical equation")

# 20: zeros of f read from figure
Z=[-6,-2,3]
fz=lambda v: sp.prod([v-z for z in Z])
zeros=[v for v in range(-50,51) if fz(v)*fz(v-4)==0]
assert len(sp.Poly(fz(x)*fz(x-4),x).real_roots(multiple=False))==len(zeros)
mcq(20,{k:sum(zeros)==v for k,v in {"A":4,"B":2,"C":-5,"D":-16}.items()},f"distinct zeros {zeros}")

# 21
mcq(21,{k:(v+11)**2==F(36,25)*v**2 for k,v in {"A":F(25),"B":F(55),"C":F(66),"D":F(396,5)}.items()},"(L+11)^2=1.44 L^2")

# 22
pts=[(w,5*w-2*(12-w)) for w in range(13)]
slopes={pts[i+1][1]-pts[i][1] for i in range(12)}
grid(22,sorted(slopes),"slope of score vs wins")

def conv(o): return o
print(json.dumps(out,indent=1))
