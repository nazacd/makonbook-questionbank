import json, math
from fractions import Fraction as F
import sympy as sp

out=[]
def mcq(n, res, method):
    t=[k for k in res if res[k]]
    out.append({"qid":"math-m1-%02d"%n,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),
                "choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def grid(n, sols, method):
    s=sorted(set(sols))
    out.append({"qid":"math-m1-%02d"%n,"answer":str(s[0]) if len(s)==1 else ("none" if not s else "multiple"),
                "choice_results":None,"all_answers":[str(v) for v in s],"method":method})
x,h,a,b,s,n,t=sp.symbols('x h a b s n t')

c={"A":lambda h:3*h+10,"B":lambda h:3*h+4,"C":lambda h:5*h,"D":lambda h:9*h+10}
mcq(1,{k:f(2)==10 and f(5)==19 for k,f in c.items()},"linear through (2,10),(5,19)")

A,B=sp.symbols('A B',positive=True)
V=(2*A**2*B)**3
mcq(2,{k:sp.simplify(v-V)==0 for k,v in {"A":8*A**6*B**3,"B":6*A**6*B**3,"C":8*A**5*B**3,"D":8*A**6*B}.items()},"cube of edge")

loaded=[L for L in range(0,200) if L+18==45]
grid(3,[F(L,45) for L in loaded],"loaded = 45-18 over 45")

# figure: line from (0,24) to (8,0), thousands of dollars
start=F(24-0,0-8)*(0-8)+0
mcq(4,{k:v==start*1000 for k,v in {"A":24000,"B":21000,"C":8000,"D":3000}.items()},"graph value at x=0 (read from figure)")

mcq(5,{k:F(v,77)==F(6,11) for k,v in {"A":7,"B":42,"C":72,"D":462}.items()},"ratio test")

# V = base area * height
height=sp.cancel(x**2*(x+10)/x**2)
vals={"A":x**2,"B":height,"C":4*x,"D":None}
mcq(6,{k:(v is not None and sp.expand(v-(x+10))==0) for k,v in vals.items()},"reasoned: V = base area x^2 times height, so x+10 is the height")

m=F(-11-17,4); grid(7,[17+m*6],"linear function")

# points read from figure
pts=[(1,11.4),(1.5,10.2),(2,10),(3,8.2),(3.5,8.1),(4,7),(5,6.2),(5.5,5),(6,4.8),(7,3.1),(7.5,2.9)]
N=len(pts);mx=sum(p[0] for p in pts)/N;my=sum(p[1] for p in pts)/N
sl=sum((p-mx)*(q-my) for p,q in pts)/sum((p-mx)**2 for p,q in pts);ic=my-sl*mx
mcq(8,{"A":ic<0 and sl<0,"B":ic<0 and sl>0,"C":ic>0 and sl<0,"D":ic>0 and sl>0},"least-squares fit of points read from figure")

T0=21+160*F(9,10)**0
mcq(9,{k:v==T0 for k,v in {"A":21,"B":160,"C":181,"D":202}.items()},"T(0)")

# t rises to upper right; angle from leftward ray of j to upward ray of t = 118
up=180-118  # direction of upward ray of t, degrees
down=up+180
xang=360-down  # from rightward ray (0 deg) clockwise to downward ray of t
mcq(10,{k:v==xang for k,v in {"A":28,"B":59,"C":62,"D":118}.items()},"ray directions; parallel lines (alternate exterior angles)")

e=sp.symbols('e',real=True)
grid(11,sp.solve(e**3-27,e),"cube root")
grid(12,[sol[s] for sol in sp.solve([12*a+8*s-900,s-3*a],[a,s],dict=True)],"linear system")
mcq(13,{k:3*v-7==20 for k,v in {"A":9,"B":13,"C":27,"D":81}.items()},"substitute")
y0=7*4**0-2
mcq(14,{k:p==(0,y0) for k,p in {"A":(0,-2),"B":(0,-1),"C":(0,4),"D":(0,5)}.items()},"evaluate at x=0")
grid(15,[k+4 for k in range(1,241) if F(240,k)-F(240,k+4)==2],"exhaustive search of original group size")
L=sp.Rational(240,360)*2*sp.pi*30
mcq(16,{k:sp.simplify(v-L)==0 for k,v in {"A":600*sp.pi,"B":60*sp.pi,"C":40*sp.pi,"D":20*sp.pi}.items()},"arc length")
p,q=sp.symbols('p q',positive=True)
sols=sp.solve([p**2+q**2-400,(p+q)/20-sp.Rational(13,10)],[p,q],dict=True)
grid(17,[sp.nsimplify(sp.simplify(d[p]*d[q]/2)) for d in sols],"legs p,q with hypotenuse 20 and (p+q)/20=1.3")
ch={"A":(30-2*t,24-t),"B":(30+2*t,24+t),"C":(30-t,24-2*t),"D":(2-30*t,1-24*t)}
def cond(f,h0,r): return f.subs(t,0)==h0 and sp.diff(f,t)==-r
mcq(18,{k:cond(f,30,2) and cond(g,24,1) for k,(f,g) in ch.items()},"initial height and burn rate")
side=sp.sqrt(sp.Rational(196,4))
mcq(19,{k:v==side**3 for k,v in {"A":49,"B":196,"C":294,"D":343}.items()},"edge from face area")
f=lambda v:-42+14*v
mcq(20,{k:(py==0 and f(px)==0) for k,(px,py) in {"A":(-3,0),"B":(3,0),"C":(0,-42),"D":(0,3)}.items()},"x-intercept")
w,hd,o=sp.symbols('w hd o')
grid(21,[d[w] for d in sp.solve([w-12*o,hd-2*o-3,w+hd+o-183],[w,hd,o],dict=True)],"linear system")
k=F(12,6*2**2); need=k*6*5**2
mcq(22,{key:v==need for key,v in {"A":30,"B":60,"C":75,"D":F(375,2)}.items()},"proportional to surface area 6e^2")
print(json.dumps(out,indent=1))
