import json, math
from fractions import Fraction as F
import sympy as sp
x,y,t,p,a,b,r,h,k,n=sp.symbols('x y t p a b r h k n')
R=sp.Rational
out=[]
def mc(i,res,method):
    true=[c for c in "ABCD" if res[c]]
    ans=true[0] if len(true)==1 else ("none" if not true else "multiple")
    out.append({"qid":"math-m1-%02d"%i,"answer":ans,"choice_results":{c:bool(res[c]) for c in "ABCD"},"method":method})
def grid(i,vals,method):
    s=[str(v) for v in vals]
    out.append({"qid":"math-m1-%02d"%i,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),"choice_results":None,"all_answers":s,"method":method})
def eq(u,v): return sp.simplify(u-v)==0

V=sp.pi*3**2*10
mc(1,{c:eq(v*sp.pi,V) for c,v in zip("ABCD",[60,90,180,300])},"V = pi r^2 h")

# 2: each system must reproduce the yearly population of both towns
sysm={"A":(150+8400*t,90+9900*t),"B":(8400-150*t,9900+90*t),"C":(8400+150*t,9900+90*t),"D":(8400+150*t,9900-90*t)}
def sim(start,d,N):
    v=start
    for _ in range(N): v+=d
    return v
mc(2,{c:all(e1.subs(t,N)==sim(8400,150,N) and e2.subs(t,N)==sim(9900,-90,N) for N in range(20)) for c,(e1,e2) in sysm.items()},"each equation checked against year-by-year simulation")

tab=[(F(3,2),18),(F(2),24),(F(5,2),30),(F(4),48)]
fs={"A":lambda r:12*r,"B":lambda r:r/12,"C":lambda r:r+F(33,2),"D":lambda r:15*r-F(9,2)}
mc(3,{c:all(f(u)==v for u,v in tab) for c,f in fs.items()},"test all table rows")

e=(4*x+1)/(x+3)+(2*x+17)/(x+3)
mc(4,{c:eq(e,v) for c,v in zip("ABCD",[(6*x+18)/(2*x+6),6*x+6,sp.Integer(12),sp.Integer(6)])},"symbolic equivalence")

# 5: figure read: Swifts (0,2),(2,8),(6,20); Swallows (0,10),(2,12),(6,16)
sw=sp.interpolate([(0,2),(2,8),(6,20)],x); sl=sp.interpolate([(0,10),(2,12),(6,16)],x)
mc(5,{c:(0<=d<=6 and sw.subs(x,d)==sl.subs(x,d)) for c,d in zip("ABCD",[0,2,4,14])},"lines read from figure; equality within days 0-6")

angF=180-50-60
mc(6,{c:v==angF for c,v in zip("ABCD",[50,60,70,210])},"similar triangles keep angles; F corresponds to C")

def stack(m):
    v=32
    for _ in range(m-1): v+=3
    return v
hs={"A":lambda m:3*m+26,"B":lambda m:3*m+29,"C":lambda m:3*m+32,"D":lambda m:32*m+3}
mc(7,{c:all(f(m)==stack(m) for m in range(1,30)) for c,f in hs.items()},"compare with simulated stack")

mc(8,{c:v==60*(1-F(25,100)) for c,v in zip("ABCD",[45,48,75,85])},"60*0.75")

s=sp.solve(sp.Eq(8-3*x,-1),x); assert len(s)==1
mc(9,{c:v==3*s[0]-8 for c,v in zip("ABCD",[-9,-1,1,3])},"solve for x, evaluate 3x-8")

sols=sp.solve([y-2*x,y-x**2-1],[x,y],dict=True); assert len(sols)==1
mc(10,{c:(q==2*pp and q==pp**2+1) for c,(pp,q) in zip("ABCD",[(0,1),(1,2),(2,1),(2,5)])},"point must lie on both; unique intersection")

grid(11,sp.solve(sp.Eq(sp.sqrt(3*a+4),7),a),"solve sqrt(3a+4)=7")

d=sp.solve(sp.Eq(R(24,10)+R(3,10)*t/2,R(45,10)),t)
grid(12,d,"2.4+0.15t=4.5")

lo,hi=(F(8-2,100)*2500, F(8+2,100)*2500)
mc(13,{c:(u==lo and v==hi) for c,(u,v) in zip("ABCD",[(30,50),(198,202),(150,250),(100,300)])},"(8% +/- 2%) of 2500")

# 14: figure: vertex (3,8), through (0,-1) and (5,4)
A=sp.solve(sp.Eq(a*9+8,-1),a)[0]; f=A*(x-3)**2+8; assert f.subs(x,5)==4
mc(14,{c:v==f.subs(x,6) for c,v in zip("ABCD",[-8,-1,4,16])},"vertex form from figure points")

target=sp.Interval.open(-3,sp.oo)
ineq={"A":5*x>15,"B":-4*x<12,"C":-6*x>18,"D":2*x>=-6}
mc(15,{c:sp.solveset(q,x,sp.S.Reals)==target for c,q in ineq.items()},"solution set equals (-3, oo)")

H,K=sp.symbols('H K',positive=True)
gone=1-(K*(H/2)**3)/(K*H**3)
mc(16,{c:eq(gone,v) for c,v in zip("ABCD",[R(7,8),R(3,4),R(1,2),R(1,8)])},"1-(1/2)^3")

J=sp.Point(0,0); Kp=sp.Point(11,0); L=sp.Point(0,11*sp.tan(sp.pi/4))
KL=Kp.distance(L)
mc(17,{c:eq(KL,v) for c,v in zip("ABCD",[242,22,11*sp.sqrt(3),11*sp.sqrt(2)])},"coordinates of 45-45-90 triangle")

grid(18,[math.floor(F(48*6*60,90*8))],"floor(48*360/(90*8))")

line=lambda X,Y: X/(3*b)+Y/b-1
s=sp.solve([line(2*a,a+1),line(a-3,2*a-2)],[a,b],dict=True)
grid(19,sorted({3*q[b] for q in s if q[b]>0}),"both points satisfy x/(3b)+y/b=1")

rt=sp.solve(sp.Eq(5*x*(x-4),12*x-15),x)
assert len(rt)==2
grid(20,[sp.nsimplify(sp.expand(rt[0]*rt[1]))],"solve quadratic, multiply roots")

# 21: figure: f through (0,8),(1,4), asymptote y=0
fx=8*R(1,2)**x
g={"A":8*R(1,2)**(x-3),"B":11*R(1,2)**x,"C":24*R(1,2)**x,"D":8*R(1,2)**x+3}
mc(21,{c:all(eq(q.subs(x,v),fx.subs(x,v)+3) for v in range(-3,7)) for c,q in g.items()},"compare with f(x)+3 at many x")

m,c0=sp.symbols('m c0')
s=sp.solve([3*m+c0-23,7*m+c0-43],[m,c0])
inc=s[m]*R(1,2)
mc(22,{c:v==inc for c,v in zip("ABCD",[R(5,2),R(383,100),5,8])},"slope per hour times 0.5")
print(json.dumps(out,indent=1))
