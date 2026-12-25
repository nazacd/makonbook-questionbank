import json
from fractions import Fraction as F
from statistics import median
import sympy as sp
x,y,r,k,n,c,b,p,q,d,s=sp.symbols('x y r k n c b p q d s',real=True)
R=sp.Rational
out=[]
def mcq(i,res,method):
    t=[a for a,v in res.items() if v]
    ans=t[0] if len(t)==1 else ('none' if not t else 'multiple')
    out.append({"qid":"math-m2-%02d"%i,"answer":ans,"choice_results":res,"method":method})
def grid(i,vals,method):
    v=[str(a) for a in vals]
    out.append({"qid":"math-m2-%02d"%i,"answer":v[0] if len(v)==1 else ('none' if not v else 'multiple'),"choice_results":None,"all_answers":v,"method":method})
def ev(d_,f): return {a:bool(f(v)) for a,v in d_.items()}
eq=lambda a,b_: sp.simplify(a-b_)==0

# 1: interpret b(8)=22: input = rides, output = balance on card
bal=lambda m:40-F(9,4)*m
# claim: (rides, quantity, value)
cl={'A':(22,'balance',8),'B':(8,'balance',22),'C':(8,'spent',22),'D':(22,'per_ride',8)}
def c1(t):
    m,kind,v=t
    val={'balance':bal(m),'spent':40-bal(m),'per_ride':bal(m-1)-bal(m)}[kind]
    # must be true and be the statement encoded by b(8)=22
    return val==v and m==8 and kind=='balance'
mcq(1,ev(cl,c1),"b(8)=40-18=22; test each claim against input=rides, output=balance")
grid(2,sp.solve(sp.Eq(sp.sqrt(d/5),4),d),"solve sqrt(d/5)=4")
mcq(3,ev({'A':R(7,100),'B':R(7,10),'C':R(107,100),'D':R(7)},lambda v:eq((1+v/100)*x,R(107,100)*x)),"(1+p/100)x=1.07x")
def c4(v):
    g=v-4
    return g>0 and g*v+5==82
mcq(4,ev({'A':3,'B':7,'C':11,'D':15},c4),"groups=n-4, (n-4)n+5=82")
rate=F(6-2,8-0)
mcq(5,ev({'A':F(1,4),'B':F(1,2),'C':F(2),'D':F(4)},lambda v:v==rate),"slope from figure points (0,2),(8,6)")
grid(6,[F(3,8)*160],"3/8*160")
h=10
remain=500-500*(x/h)**3   # removed tip is similar cone with height x
mcq(7,ev({'A':500-5*x**2,'B':500-x**3/2,'C':500-50*x,'D':x**3/2},lambda v:eq(v,remain)),"500 minus similar tip 500(x/10)^3")
h_=sp.symbols('h'); e=sp.pi*r**2+2*sp.pi*r*h_
mcq(8,ev({'A':sp.pi*r*(r+2*h_),'B':sp.pi*r*(r+h_),'C':sp.pi*r*(r**2+2*h_),'D':sp.pi*r*(r+2*r*h_)},lambda v:sp.expand(v-e)==0),"expand each")
mcq(9,ev({'A':R(1,9),'B':R(3),'C':R(6),'D':R(9)},lambda v:eq((3*s)**2,v*s**2)),"area ratio")
def c10(v):
    sol=sp.solveset(v-3*x>=7,x,sp.S.Reals)
    return sol==sp.Interval(-sp.oo,4)
mcq(10,ev({'A':4,'B':5,'C':19,'D':33},c10),"solution set must equal (-oo,4]")
sol=sp.solve([7*p+2*q-31,2*p+7*q-14],[p,q])
mcq(11,ev({'A':R(17,5),'B':R(5),'C':R(17),'D':R(45)},lambda v:v==sol[p]-sol[q]),"solve system, p-q")
data=[F(a,100) for a in (120,125,130,130,140,145,1710)]
mean=sum(data)/7; med=median(data)
base=data[:-1]+[med]  # parcel replaced by a typical value
m2=sum(base)/7; md2=median(base)
assert mean>med and mean>m2 and med==md2
# counterexamples for C and D
odd=[1,5,5]; assert sum(odd)/3<median(odd)
near=[5,5,5]; 
mcq(12,{'A':bool(mean>med and mean>m2 and med==md2),'B':bool(med>md2 and mean==m2),'C':bool(sum(F(v) for v in odd)/3>median(odd)),'D':bool(F(sum(near),3)>median(near))},"reasoned: outlier moves mean not median (checked); odd count and min-near-median do not imply mean>median")
import math
def c13(f):
    for A in (0.2,0.5,0.9,1.2,1.4):
        B=math.pi/2-A
        if abs(f(math.sin(A),math.cos(A))-(math.tan(B)-math.cos(B)))>1e-12: return False
    return True
mcq(13,ev({'A':lambda r,s:r/s-r,'B':lambda r,s:r/s-s,'C':lambda r,s:s/r-r,'D':lambda r,s:s/r-s},c13),"numeric test over several acute A, B=90-A")
g=2*x**2+b*x+c
bs=sp.solve(g.subs(x,-3)-g.subs(x,11),b)
vals=[]
for bv in bs:
    gg=g.subs(b,bv); xv=sp.solve(sp.diff(gg,x),x)[0]
    vals+=sp.solve(gg.subs(x,xv)+5,c)
grid(14,vals,"symmetry gives b, minimum -5 gives c")
yint=sp.solve((4*x-7*y-21).subs(x,0),y)[0]
def c15(e_):
    a,bb=e_.coeff(x),e_.coeff(y)
    return 4*a+(-7)*bb==0 and e_.subs({x:0,y:yint})==0
mcq(15,ev({'A':7*x-4*y-12,'B':7*x+4*y+12,'C':7*x+4*y-12,'D':4*x+7*y+21},c15),"perpendicular normals and same y-intercept")
a_,b_,c_=sp.symbols('a_ b_ c_')
f=a_*x**2+b_*x+c_
so=sp.solve([f.subs(x,i)-v for i,v in enumerate((9,4,5,12))],[a_,b_,c_],dict=True)
assert len(so)==1
f5=f.subs(so[0]).subs(x,5)
mcq(16,ev({'A':25,'B':26,'C':38,'D':44},lambda v:v==f5),"fit quadratic to all four points, evaluate at 5")
pts=sp.solve([x**2+y**2-169,y-x**2+13],[x,y],dict=True)
P=list({(s_[x],s_[y]) for s_ in pts}); assert len(P)==3
area=abs((P[1][0]-P[0][0])*(P[2][1]-P[0][1])-(P[2][0]-P[0][0])*(P[1][1]-P[0][1]))/2
grid(17,[sp.nsimplify(area)],"solve intersections, shoelace area")
diff=R(3)/(x+4)-R(5)/(x**2-16)
num=sp.Poly(sp.cancel(diff*(x**2-16)),x)
ab=sum(num.all_coeffs())
mcq(18,ev({'A':10,'B':-2,'C':-6,'D':-14},lambda v:v==ab),"combine fractions, numerator 3x-17")
def nosol(kv,nv):
    e_=sp.expand(kv*(x-4)+x-6*x-nv)
    return e_.coeff(x)==0 and e_!=0
grid_=[(kv,nv) for kv in range(-30,31) for nv in range(-60,61) if nosol(kv,nv)]
conds={'A':lambda kv,nv:kv==5 and nv==-20,'B':lambda kv,nv:kv==5 and nv!=-4,'C':lambda kv,nv:kv==5 and nv!=-20,'D':lambda kv,nv:kv==6 and nv!=-24}
mcq(19,{a:all(f_(*t) for t in grid_) for a,f_ in conds.items()},"enumerate (k,n) with no solution; statement must hold for all")
# figure: AD=6, DB=14, AE=8, angle AED = angle ABC, shared angle A => AED ~ ABC
AC=sp.symbols('AC')
EC=sp.solve(sp.Eq(R(8,6+14),R(6)/AC),AC)[0]-8
mcq(20,ev({'A':R(7),'B':R(21,2),'C':R(15),'D':R(56,3)},lambda v:v==EC),"AA similarity: AE/AB=AD/AC")
grid(21,[m for m in range(0,200) if F(1,9)+m*F(1,18)==1],"search count with angles summing to pi")
grid(22,[6*m+5 for m in range(0,1000) if 6*m+5==4*m+23],"search pack size")
out.sort(key=lambda o:o['qid'])
print(json.dumps(out,indent=1,default=str))
