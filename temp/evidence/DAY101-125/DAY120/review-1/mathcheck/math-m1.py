import json
from fractions import Fraction as F
import sympy as sp
x,n,k=sp.symbols('x n k')
out=[]
def mc(i,res,method):
    t=[c for c,v in res.items() if v]
    a=t[0] if len(t)==1 else ('none' if not t else 'multiple')
    out.append({"qid":"math-m1-%02d"%i,"answer":a,"choice_results":res,"method":method})
def gr(i,sols,method):
    sols=[str(s) for s in sols]
    a=sols[0] if len(sols)==1 else ('none' if not sols else 'multiple')
    out.append({"qid":"math-m1-%02d"%i,"answer":a,"choice_results":None,"all_answers":sols,"method":method})
def ch(d,pred): return {c:bool(pred(v)) for c,v in d.items()}

mc(1,ch(dict(A=2,B=5,C=8,D=15),lambda v:F(30,v)+2==4),"substitute into 30/x+2=4")

sol=[s for s in sp.solve(sp.Eq(4*k+9,65),k)]
assert all(sp.simplify((x**4)**sol[0]*x**9-x**65)==0 for _ in [0])
gr(2,sol,"solve 4k+9=65 (exponent identity for x>1)")

gr(3,[F(14*60-180,60)],"R(60)/60")

mc(4,ch(dict(A=13,B=11,C=9,D=7),lambda a:a+(a-2)+(a-4)==27),"sum of three passes = 27")

def t5(h):
    for c in (-1,-7,-100):
        g=sp.expand(3*(2*x-h)**2-18*(2*x-h)+c)
        r=sp.solve(g,x)
        if len(r)!=2 or sp.simplify(sum(r)-20)!=0: return False
    return True
mc(5,ch(dict(A=17,B=14,C=7,D=-17),t5),"solve zeros of f(2x-h) for several c<0, check sum 20")

gr(6,[m for m in range(0,10000) if 5*m+10*m==735],"search 5m+10m=735 cents")

d=[10,4,28,12,6,15,9]; mean=F(sum(d),len(d)); cnt=sum(v>mean for v in d)
mc(7,ch(dict(A=2,B=3,C=4,D=5),lambda v:v==cnt),"mean=%s, count above=%d"%(mean,cnt))

f=lambda t:7*t-19
gr(8,sp.solve(sp.Eq(f(k),f(4)+63),k),"solve f(k)=f(4)+63")

W=[128,160,200,250]; diff=[b-a for a,b in zip(W,W[1:])]; rat=[F(b,a) for a,b in zip(W,W[1:])]
mc(9,{"A":all(v==32 for v in diff),"B":all(v==50 for v in diff),
      "C":all(r-1==F(125,100) for r in rat),"D":all(r-1==F(25,100) for r in rat)},"test differences and ratios of table")

# transversal: at each intersection angles are a,180-a,a,180-a; parallel lines repeat them
ang=[108,72,108,72]*2
mc(10,ch(dict(A=1,B=2,C=4,D=8),lambda v:v==ang.count(108)),"enumerate the 8 angles (transversal of parallels)")

h=F(48*25,100)
mc(11,ch(dict(A=F('0.73'),B=F('1.2'),C=F('1.92'),D=F(12)),lambda v:v==h),"48*25 cm in meters")

# figure: f(x)=a*b^x through (0,16),(2,9), b>0
def t12(p):
    b=1-p/100
    return b>0 and 16*b**0==16 and 16*b**2==9
mc(12,ch(dict(A=F('3.5'),B=F('21.875'),C=F(25),D=F('43.75')),t12),"figure points: 16*(1-p/100)^2=9")

mc(13,ch(dict(A=54,B=63,C=108,D=378),lambda v:v==9*6),"figure: base 9 times perpendicular height 6")

line=lambda t:F('6.5')*t+20
mc(14,ch(dict(A=F('6.5'),B=F('10.5'),C=F(26),D=F(46)),lambda v:all(line(t+4)-line(t)==v for t in range(-5,6))),"y(x+4)-y(x)")

sums={m+m+2 for m in range(2,100000,2) if m*(m+2)==(2*m+2)+142}
mc(15,ch(dict(A=14,B=26,C=28,D=168),lambda v:v in sums),"search consecutive even integers; sums=%s"%sorted(sums))

r=sp.Symbol('r',positive=True)
R=sp.solve(sp.Eq(2*r**2,24**2),r)[0]
area=sp.pi*R**2/4-R**2/2
mc(16,ch({'A':72*sp.pi-144,'B':72*sp.pi-288,'C':36*sp.pi-72,'D':144*sp.pi-288},lambda v:sp.simplify(v-area)==0),"quarter-circle segment with r^2=288")

climb=90*sp.tan(sp.pi/3)-90*sp.tan(sp.pi/6)
mc(17,ch({'A':30*sp.sqrt(3),'B':45*sp.sqrt(3),'C':60*sp.sqrt(3),'D':90*sp.sqrt(3)},lambda v:sp.simplify(v-climb)==0),"90(tan60-tan30)")

m,b=sp.symbols('m b')
s=sp.solve([20*m+b-17,50*m+b-38],[m,b])
gr(18,[s[m]*120+s[b]],"linear fit, evaluate at 120 min")

mins=(17*60+30)-(13*60); assert mins%45==0
gr(19,[6*2**(mins//45)],"6*2^(270/45)")

unsold=(F(40,100)*F(30,100)+F(60,100)*F(10,100))*100
mc(20,ch(dict(A=12,B=18,C=20,D=22),lambda v:v==unsold),"weighted unsold percent")

# true situation: x+y=7, 48x+15y=237
X,Y=sp.symbols('X Y')
true=sp.solve([X+Y-7,48*X+15*Y-237],[X,Y],dict=True)
def t21(eq):
    # equation must express the postcard total (48 per standard hour, 15 per oversized hour = 237)
    lhs,rhs=eq
    return rhs==237 and sp.expand(lhs-(48*X+15*Y))==0 and sp.solve([X+Y-7,lhs-rhs],[X,Y],dict=True)==true
mc(21,ch(dict(A=(X+Y,237),B=(63*(X+Y),237),C=(15*X+48*Y,237),D=(48*X+15*Y,237)),t21),"equation must equal postcard count 48x+15y=237")

# a rows added above and below (each), a columns each side: (n+2a)^2 == (n+6)^2 for all n
a=[v for v in range(0,50) if all((N+2*v)**2==(N+6)**2 for N in range(1,20))]
assert a==[3]
a=a[0]
mc(22,{"A":a==6,"B":2*a==6,"C":all((N+6)**2-N**2==6 for N in range(1,20)),"D":False},
   "reasoned: side n+6 = n+2a so 3 rows each above/below, 6 total; D is n, not 6")
print(json.dumps(out,indent=1))
