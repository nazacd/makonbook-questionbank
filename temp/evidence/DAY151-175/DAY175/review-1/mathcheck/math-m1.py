import json
from fractions import Fraction as F
import sympy as sp
import math
x,y,k,b,w,d,n=sp.symbols('x y k b w d n',real=True)
R=[]
def mcq(i,res,method):
    t=[c for c,v in res.items() if v]
    a=t[0] if len(t)==1 else ('none' if not t else 'multiple')
    R.append({"qid":f"math-m1-{i:02d}","answer":a,"choice_results":{c:bool(v) for c,v in res.items()},"method":method})
def grid(i,vals,method):
    s=[str(v) for v in vals]
    R.append({"qid":f"math-m1-{i:02d}","answer":s[0] if len(s)==1 else ('none' if not s else 'multiple'),"choice_results":None,"all_answers":s,"method":method})
def ch(a,b_,c,d_): return dict(A=a,B=b_,C=c,D=d_)
def ev(vals,f): return {c:f(v) for c,v in zip("ABCD",vals)}

mcq(1,ev([80,25,20,6],lambda p:F(p,100)==F(6,6+24)),"blue / total")
L='P'*9+'Q'*4+'R'*12+'S'*15
assert len(L)==40
pr=F(sum(c not in 'QS' for c in L),len(L))
mcq(2,ev([F(9,40),F(19,40),F(1,2),F(21,40)],lambda v:v==pr),"count entries not Q or S")

# Q3: solution set as function of k
g=sp.expand(k*(x-6)-(4*x-24))
def sols(kv): return sp.solveset(g.subs(k,kv),x,sp.S.Reals)
assert sp.factor(g)==(k-4)*(x-6)
samples=[sp.Rational(i,2) for i in range(-40,41)]
S={v:sols(v) for v in samples}
always6=all(S[v].contains(6)==True for v in samples)
others=[v for v in samples if S[v]!=sp.FiniteSet(6)]
empty=[v for v in samples if S[v]==sp.S.EmptySet]
A=always6 and others==[4] and S[4]==sp.S.Reals
B=always6 and not others
C=len(empty)==1 and others==empty
uniq=[v for v in samples if isinstance(S[v],sp.FiniteSet) and len(S[v])==1]
D=len(uniq)==len(samples)-1 and len({S[v] for v in uniq})>1
mcq(3,ch(A,B,C,D),"factor (k-4)(x-6)=0; solve for sampled k including 4")

mcq(4,ev([sp.Integer(2),5*x-3,5-3*x,2*x],lambda P:sp.simplify(5/x-3/x**2-P/x**2)==0),"symbolic identity")
mcq(5,ev([13,7,6,3],lambda v:sp.solveset(x**2+6-v,x,sp.S.Reals)==sp.S.EmptySet),"no real x with f(x)=v")

# Q6: line through (0,8),(4,2) read from figure, shaded on and below
m=F(2-8,4-0); top=m*2+8
grid(6,[top],"figure: y <= -3/2 x + 8, at x=2")
def ahead(t): return 12+4*t
mcq(7,ev([48,18,15,12],lambda t:ahead(t)==60),"12+4d=60")
def yint(e): return sp.solve(e.subs(x,0),y)
mcq(8,ev([5*x+y+9,4*x-y+9,5*x+3*y+9,-9*x+y-4],lambda e:yint(e)==[-9]),"y-intercept equals -9")

e1=sp.Eq(2*w+3*d,sp.Rational(27,2)); e2=sp.Eq(4*w+6*d,27)
sol=sp.solve([e1,e2],[w,d],dict=True)
pairs=[(F(c,100),(F(27,2)-2*F(c,100))/3) for c in range(1,675)]
pairs=[(a,c) for a,c in pairs if c>0 and 4*a+6*c==27]
nw=len({a for a,c in pairs}); nd=len({c for a,c in pairs})
mcq(9,ch(len(pairs)>1,len(pairs)==1,len(pairs)==0,nw==1 and nd>1),"enumerate positive price pairs")

# Q10: 48 wide x 20 tall, rotate 90 deg about bottom edge at origin
def maxh(t): return max(px*math.sin(t)+py*math.cos(t) for px,py in [(0,0),(48,0),(48,20),(0,20)])
N=200000
num=60-max(maxh(math.pi/2*i/N) for i in range(N+1))
exact=60-sp.sqrt(48**2+20**2)
assert abs(num-float(exact))<1e-6
grid(10,[exact],"rotate rectangle; highest point is the diagonal 52")

# Q11: figure readings: (0,24), (3,12)
curve={0:24,3:12}
half=F(curve[0],2)
def val(t): return 24*2**(-t/3)
mcq(11,ev([12,6,4,3],lambda t:abs(val(t)-float(half))<1e-9),"figure: value 24 at 0, 12 at 3 years")
mcq(12,ev([F(13,2),F(4),F(-4),F(-16)],lambda v:10-3*2==v*(-1)),"substitute (2,-1)")
s=F(24,3)
area=sp.sqrt(3)/4*int(s)**2
mcq(13,ev([32*sp.sqrt(3),sp.Integer(32),16*sp.sqrt(3),sp.Integer(16)],lambda v:sp.simplify(v-area)==0),"side 8, sqrt3/4 s^2")
r=sp.solve(x**2-49,x); dist=max(r)-min(r)
mcq(14,ev([7,14,49,98],lambda v:v==dist),"distance between roots")
grid(15,[m_ for m_ in range(1,1000) if m_**2+(m_+1)**2==85],"search positive integers")
sysm=[((x+2*y-12),(4*x-y-3)),((x+2*y-12),(4*x+y-3)),((2*x+y-12),(4*x-y-3)),((2*x+y-12),(-x+4*y-3))]
mcq(16,ev(sysm,lambda s_:sp.solve(list(s_),[x,y],dict=True)==[{x:2,y:5}]),"solve each system")
def length(nv):
    pos=[2+F(3,2)*i for i in range(nv)]
    return pos[-1]+2
mcq(17,ev([lambda t:F(3,2)*t-F(3,2),lambda t:F(3,2)*t+F(1,2),lambda t:F(3,2)*t+F(5,2),lambda t:F(3,2)*t+4],lambda f:all(f(t)==length(t) for t in range(2,50))),"place vines and measure")
grid(18,[180-90-64],"straight angle: spine 64 + right angle + bottom")

# Q19: coordinates
O=sp.Matrix([0,0]); r_,dP=6,12
ax=sp.Rational(r_**2,dP); ay=sp.sqrt(r_**2-ax**2)
kite=2*sp.Rational(1,2)*dP*ay
theta=2*sp.acos(ax/r_)
reg=kite-sp.Rational(1,2)*r_**2*theta
mcq(19,ev([18*sp.sqrt(3)-6*sp.pi,36*sp.sqrt(3)-12*sp.pi,36*sp.sqrt(5)-12*sp.pi,36*sp.sqrt(3)-6*sp.pi],lambda v:abs(sp.N(v-reg,40))<1e-30),"kite OAPB minus sector")
grid(20,[v for v in sp.solve(x**2+11-60,x) if v>0],"positive root")
rad=F(7-1,2)
mcq(21,ev([1,3,4,6],lambda v:v==rad),"figure: max 7, min 1, radius half the difference")
f=lambda t:2*t+5
grid(22,sp.solve(f(3*k)-(f(k)+20),k),"solve g(k)=f(k)+20")
R.sort(key=lambda q:q["qid"])
print(json.dumps(R,indent=1))
