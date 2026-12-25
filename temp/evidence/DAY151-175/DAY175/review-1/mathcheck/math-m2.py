import json, math, statistics
from fractions import Fraction as F
import sympy as sp

out=[]
def mcq(q,res,method):
    t=[k for k,v in res.items() if v]
    out.append({"qid":"math-m2-%02d"%q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":method})
def grid(q,sols,method):
    s=[str(v) for v in sols]
    out.append({"qid":"math-m2-%02d"%q,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
def check(ch,f): return {k:bool(f(v)) for k,v in ch.items()}
x,y,t,w,h,k,R,T,m,d=sp.symbols('x y t w h k R T m d',real=True)
L="ABCD"
def ch(*v): return dict(zip(L,v))

# 1: max of (x-1)^2 on [-3,2] via endpoints and critical points
f=(x-1)**2
pts=[-3,2]+[c for c in sp.solve(sp.diff(f,x),x) if -3<=c<=2]
mx=max(f.subs(x,p) for p in pts)
mcq(1,check(ch(25,16,4,1),lambda v:v==mx),"max over endpoints and critical points")
# 2
area=(w-2)*(h-2)
mcq(2,check(ch(w*h-2*w-2*h+4,w*h-2*w-2*h-4,w*h-w-h+1,w*h-4),lambda e:sp.expand(e-area)==0),"identity with (w-2)(h-2)")
# 3
a,b=sp.symbols('a b')
s=sp.solve([b-18,a*14+b-60],[a,b])
grid(3,[s[a]*19+s[b]],"solve linear model")
# 4
mcq(4,check(ch(36,16,12,8),lambda v:24-F(3,2)*v==F(24,2)),"height equation")
# 5: A(t)=4*r^t through (0,4),(2,9), increasing
r=[v for v in sp.solve(4*x**2-9,x) if v>0][0]
A=lambda u:4*r**u
def c5(v):
    return all(sp.simplify(A(u-1)-v*A(u))==0 for u in [1,sp.Rational(3,2),2,3,4])
mcq(5,check(ch(sp.Rational(3,2),sp.Rational(2,3),sp.Rational(8,13),sp.Rational(4,9)),c5),"A from figure points, test B=kA")
# 6: must be true for all increasing linear f with f(5)=0: f=s(x-5), s>0
s_=sp.symbols('s',positive=True)
fs=lambda u:s_*(u-5)
slopes=[F(1,100),F(1,2),F(1),F(2),F(100)]
conds=ch(lambda g:g(0)==5,lambda g:g(0)>0,lambda g:g(6)>0,lambda g:g(4)>0)
mcq(6,{k_:all(c(lambda u,s=s:s*(u-5)) for s in slopes) for k_,c in conds.items()},"all f=s(x-5), s>0 sampled")
# 7
H,Lb=sp.symbols('H Lb',positive=True)
s=sp.solve([H+Lb-150,sp.Rational(11,10)*H+sp.Rational(12,10)*Lb-169],[H,Lb],dict=True)
grid(7,[sp.Rational(11,10)*q[H]-sp.Rational(12,10)*q[Lb] for q in s],"solve tower/blade system")
# 8
mcq(8,check(ch((1,10),(1,4),(1,2),(3,4)),lambda p:p[1]-6==-2*(p[0]+1)),"substitute points")
# 9
grid(9,[v for v in sp.solve(sp.Rational(4,5)*t**2-20,t) if v>0],"positive root")
# 10: greatest x: feasible and nothing larger feasible
def feas(v): return sp.Rational(3*1,1)*v-10<=2*7
top=sp.solve(sp.Eq(3*x-10,14),x)[0]
assert feas(top) and not feas(top+sp.Rational(1,1000))
mcq(10,check(ch(sp.Rational(17,3),8,14,24),lambda v:feas(v) and not feas(v+sp.Rational(1,1000))),"feasibility y in [(3x-10)/2,7]")
# 11: coordinates for several base angles
def cde(beta):
    b=math.radians(beta); A_=(0,math.sin(b)); B=(-math.cos(b),0); C=(math.cos(b),0)
    # ray from A at 44 deg from AB toward AC
    ang=math.atan2(B[1]-A_[1],B[0]-A_[0])+math.radians(44)
    dx,dy=math.cos(ang),math.sin(ang); u=-A_[1]/dy
    D=(A_[0]+u*dx,0); assert B[0]<D[0]<C[0]
    AD=math.dist(A_,D); AC=math.dist(A_,C); assert AD<AC
    E=(A_[0]+(C[0]-A_[0])*AD/AC,A_[1]+(C[1]-A_[1])*AD/AC)
    v1=(C[0]-D[0],C[1]-D[1]); v2=(E[0]-D[0],E[1]-D[1])
    return math.degrees(math.acos((v1[0]*v2[0]+v1[1]*v2[1])/math.hypot(*v1)/math.hypot(*v2)))
vals=[cde(b) for b in (25,35,40,50,60,67)]
mcq(11,check(ch(22,44,46,68),lambda v:all(abs(z-v)<1e-8 for z in vals)),"coordinate model, several base angles")
# 12
side2=(2*10)**2/sp.Integer(2)
rem=100*sp.pi-side2
mcq(12,check(ch(400*sp.pi-200,100*sp.pi-100,sp.Integer(200),100*sp.pi-200),lambda v:sp.simplify(v-rem)==0),"circle minus inscribed square (diagonal 20)")
# 13
s=sp.solve([2*R+T-25,R*T-75],[R,T],dict=True)
grid(13,[q[R] for q in s if q[R]>6 and q[T]>0],"solve system, R>6")
# 14
e=(x-4)**2+(x-10)**2
def c14(v):
    c=sp.symbols('c')
    return bool(sp.solve(sp.Poly(sp.expand(e-2*(x-v)**2-c),x).coeffs(),c,dict=True))
mcq(14,check(ch(7,10,14,18),c14),"match coefficients")
# 15: build datasets matching the table
def make(n,mean,med,lo,hi,low):
    half=n//2
    # med = average of the two middle values (both equal med)
    base=[lo]+[lo]*(half-2)+[med,med]+[med]*(half-2)+[hi]
    extra=n*mean-sum(base)
    assert extra>=0
    idx=list(range(half+1,n-1)) if not low else list(range(1,half-1))+list(range(half+1,n-1))
    cap={i:(med if i<half else hi) for i in idx}
    order=idx if low else idx[::-1]
    for i in order:
        add=min(extra,cap[i]-base[i]); base[i]+=add; extra-=add
    assert extra==0
    base.sort()
    assert len(base)==n and sum(base)==n*mean and statistics.median(base)==med and base[0]==lo and base[-1]==hi
    return base
combos=[make(12,20,19,11,34,a_)+make(18,23,21,13,42,b_) for a_ in (False,True) for b_ in (False,True)]
means={F(sum(c),len(c)) for c in combos}; meds={statistics.median(c) for c in combos}; rng={max(c)-min(c) for c in combos}
det={"mean":len(means)==1,"median":len(meds)==1,"range":len(rng)==1}
sets=ch({"range"},{"mean","range"},{"mean","median"},{"mean","median","range"})
mcq(15,check(sets,lambda v:v=={n for n,z in det.items() if z}),"constructed consistent datasets; medians seen %s"%sorted(map(float,meds)))
# 16
mcq(16,check(ch(180,27,9,3),lambda v:v==F(9*20,60)),"unit conversion")
# 17: acute angle k*pi
cands=[F(n,180) for n in range(1,90)]
sol=[c for c in cands if abs(math.cos(float(c)*math.pi)-math.sin(math.pi/9))<1e-12]
grid(17,sol,"search acute angles; cos is injective there")
# 18
mcq(18,check(ch(10,12,20,25),lambda v:F(20+v,50+v)==F(3,5)),"ratio test")
# 19
mcq(19,check(ch(F(960),F(96,10),F(96,100),F(96,1000)),lambda v:v==F(12,10)*F(800,1000)),"area")
# 20
grid(20,[F(360*5,5+13)],"arc fraction of 360")
# 21
def c21(g):
    mm=g.coeff(x,1)
    return g.subs(x,0)==2*mm and g.subs(x,3)==35
mcq(21,check(ch(14*x+7,10*x+5,7*x+14,5*x+10),c21),"check intercept=2*slope and f(3)=35")
# 22
kv=sp.solve((2*x+k-(x**2+4*x+9)).subs(x,-3),k)[0]
roots=sp.solve(x**2+4*x+9-2*x-kv,x); assert len(roots)==2
mcq(22,check(ch(1,-1,-2,-5),lambda v:v!=-3 and v in roots),"find k then other root")
print(json.dumps(out,indent=1))
