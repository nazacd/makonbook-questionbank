import json
from fractions import Fraction as F
from itertools import combinations
import sympy as sp

x,t,n,s,p,q,r=sp.symbols('x t n s p q r')
out=[]
def mcq(i,res,method):
    res={k:bool(v) for k,v in res.items()}
    ok=[k for k,v in res.items() if v]
    ans=ok[0] if len(ok)==1 else ('none' if not ok else 'multiple')
    out.append({"qid":"math-m1-%02d"%i,"answer":ans,"choice_results":res,"method":method})
def grid(i,vals,method):
    v=[str(a) for a in vals]
    out.append({"qid":"math-m1-%02d"%i,"answer":v[0] if len(v)==1 else ('none' if not v else 'multiple'),"choice_results":None,"all_answers":v,"method":method})

# 1: 15 is d(0), the depth at the moment of leaving the chamber
d=lambda t:4*t+15
mcq(1,{"A":d(1)-d(0)==15,
       "B":False,  # no bottom of shaft is given in the model
       "C":d(0)==15,
       "D":False},  # total climbed is d(t)-d(0)=4t, varies with t
    "reasoned: 15=d(0), depth of the chamber; slope 4 rules out A, no end time or total distance is given (B, D)")

# 2: figure: A at top, A..H clockwise at 45 degree steps
ang={L:i*F(360,8) for i,L in enumerate("ABCDEFGH")}
diff=abs(ang['D']-ang['A']); small=min(diff,360-diff)
mcq(2,{k:v==small for k,v in dict(A=45,B=135,C=180,D=225).items()},"figure: eight 45-degree sectors, A to D is three")

grid(3,sp.solve(sp.Eq(x/4-2,5),x),"solve x/4-2=5")

tab={-1:5,0:2,1:1,2:2}
fs=dict(A=x**2+2,B=x**2+2*x+2,C=x**2-x+2,D=x**2-2*x+2)
mcq(4,{k:all(e.subs(x,a)==b for a,b in tab.items()) for k,e in fs.items()},"evaluate each choice at all four table points")

mcq(5,{k:6*v==4*v+7 for k,v in dict(A=F(7,10),B=F(7,2),C=F(7),D=F(14)).items()},"test 6p=4p+7")

# 6: lines read from figure: P (0,200)-(20,0), Q (0,160)-(32,0)
P=lambda t:200-F(200,20)*t
Q=lambda t:160-F(160,32)*t
tx=sp.solve(sp.Eq(200-10*x,160-5*x),x)[0]; hy=200-10*tx
mcq(6,{"A":P(8)==0 and Q(8)==0,
       "B":F(200,20)==F(160,32)==F(120,8),
       "C":P(8)==120 and Q(8)==120 and (tx,hy)==(8,120),
       "D":P(120)==8 and Q(120)==8},"figure: intersection of the two lines, each claim evaluated")

# 7: f(u)=a*u+b
a,b=sp.symbols('a b')
poly=sp.Poly(a*(2*x+1)+b-(6*x-5),x)
sol=sp.solve(poly.coeffs() if False else [poly.coeff_monomial(x),poly.coeff_monomial(1)],[a,b])
val=sp.expand(sol[a]*(4*x-3)+sol[b])
mcq(7,{k:sp.expand(e-val)==0 for k,e in dict(A=12*x-10,B=24*x-23,C=12*x-14,D=12*x-17).items()},"solve linear f, substitute 4x-3")

exprs=dict(A=4*n*s+8,B=4*n*s+2,C=4*n+4*s+8,D=16*n*s+8)
mcq(8,{k:all(e.subs({n:i,s:j})==sum(4 for _ in range(i*j+2)) for i in range(1,8) for j in range(1,8)) for k,e in exprs.items()},"count 4 pages per sheet over n*s+2 sheets")

V=sp.pi*r**2*(2*r)
mcq(9,{k:sp.simplify(e-V)==0 for k,e in dict(A=2*sp.pi*r**2,B=sp.pi*r**3,C=4*sp.pi*r**3,D=2*sp.pi*r**3).items()},"V=pi r^2 h with h=2r")

lo,hi=F('31.4')-F('1.2'),F('31.4')+F('1.2'); claim=F(33)
inside=lo<=claim<=hi
mcq(10,{"A":inside and abs(claim-F('31.4'))<=2,
        "B":(not inside) and claim>hi and hi==F('32.6'),
        "C":False,  # individual widths say nothing about the mean
        "D":False}, # sampling with margin of error permits evaluation
    "reasoned: plausible means are 30.2 to 32.6; 33.0 lies outside")

calls=len(list(combinations(range(8),2)))
mcq(11,{k:v==calls for k,v in dict(A=7,B=14,C=28,D=56).items()},"enumerate pairs of 8 offices")

# 12: line through (0,0) and (10,20)
m=F(20,10)
grid(12,[m*20-m*5],"figure: slope 2 through origin and (10,20); y(20)-y(5)")

mcq(13,{k:12*v==96 for k,v in dict(A=84,B=16,C=8,D=4).items()},"area = base*height")

lines=dict(A=-3*x+5,B=-3*x+1,C=-3*x-1,D=-3*x-7)
mcq(14,{k:e.subs(x,2)==-1 and sp.expand(e.subs(x,x+1)-e)==-3 for k,e in lines.items()},"check point and unit change")

# 15: choose positive q,r, set p=3*sqrt(q+r), test each formula
ch=dict(A=p**2/3-q,B=p**2/9-q,C=(p**2-q)/9,D=(p/3-q)**2)
pts=[(i,j) for i in (1,2,5,7) for j in (1,3,4,11)]
mcq(15,{k:all(sp.simplify(e.subs({p:3*sp.sqrt(i+j),q:i})-j)==0 for i,j in pts) for k,e in ch.items()},"substitute p=3sqrt(q+r) for many positive q,r")

z=F(1); y=F(160,100)*z; xv=F(35,100)*y
grid(16,[xv/z*100],"x=0.35*1.6z")

# 17: right triangle, angle 52 with shore, opposite side 400
th=sp.pi*52/180
dist=sp.N(sp.sqrt(400**2+(400/sp.tan(th))**2),50)
vals=dict(A=400/sp.sin(th),B=400/sp.cos(th),C=400*sp.sin(th),D=400*sp.tan(th))
mcq(17,{k:abs(sp.N(e,50)-dist)<sp.Float('1e-30') for k,e in vals.items()},"hypotenuse from legs 400 and 400/tan52")

circ=[(-3+9*sp.cos(2*sp.pi*k/12),8+9*sp.sin(2*sp.pi*k/12)) for k in range(12)]
pt=dict(A=(-3,8),B=(-3,-8),C=(3,-8),D=(8,-3))
mcq(18,{k:len({round(float((u-c[0])**2+(v-c[1])**2),8) for u,v in circ})==1 for k,c in pt.items()},"distance to sampled circle points is constant only at center")

fac=F(9**3,6**3)
mcq(19,{k:v==fac for k,v in dict(A=F(27),B=F(27,8),C=F(9,4),D=F(3,2)).items()},"(9/6)^3")

grid(20,[F(3600,24)*8],"cabins per hour times 8")
grid(21,sp.solve(sp.Eq(14+3*x-5,30),x),"solve (14+3x)-5=30")

def ok22(L):
    w=F(20-L,2)
    return w>0 and L*w==48 and L>10
mcq(22,{k:ok22(v) for k,v in dict(A=4,B=6,C=8,D=12).items()},"L+2w=20, L*w=48, L>10")
print(json.dumps(out,indent=1))
