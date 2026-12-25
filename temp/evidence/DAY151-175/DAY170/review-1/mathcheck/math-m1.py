import json, math
from fractions import Fraction as F
import sympy as sp
x,y,q,a,b,r,R,T,n,d,c,h,V,f=sp.symbols('x y q a b r R T n d c h V f')
out=[]
def mcq(i,res,method):
    t=[k for k,v in res.items() if v]
    ans=t[0] if len(t)==1 else ("none" if not t else "multiple")
    out.append({"qid":"math-m1-%02d"%i,"answer":ans,"choice_results":res,"method":method})
def grid(i,vals,method):
    vals=[str(v) for v in vals]
    ans=vals[0] if len(vals)==1 else ("none" if not vals else "multiple")
    out.append({"qid":"math-m1-%02d"%i,"answer":ans,"choice_results":None,"all_answers":vals,"method":method})
def line(p,s):
    m=F(s[1]-p[1],s[0]-p[0]); return lambda X: p[1]+m*(X-p[0])

# 1: figure read: (0,4),(100,14)
grid(1,[line((0,4),(100,14))(60)],"line through figure points (0,4),(100,14) evaluated at 60")
# 2
K=line((2,9),(4,15)); N=line((-1,15),(2,9))
assert K(7)==24 and N(6)==1
mcq(2,{k:K(p[0])==p[1] and N(p[0])==p[1] for k,p in zip("ABCD",[(2,9),(4,15),(6,1),(9,2)])},"point lies on both lines")
# 3
diff=(7*x+5)-(7*x-8)
mcq(3,{k:sp.simplify(diff-v)==0 for k,v in zip("ABCD",[sp.Integer(3),sp.Integer(13),13*x,14*x-3])},"f-g identically equals choice")
# 4
s=sp.solve([sp.Eq(c,3*4-5),sp.Eq(d,3*c**2-5)],[c,d],dict=True)
grid(4,sorted({v[d] for v in s}),"solve both point conditions")
# 5
grid(5,[m for m in range(1,1000) if m*24==6*60],"search turns with 24m=360")
# 6
grid(6,sp.real_roots(5*n**3-7-313),"real roots of 5n^3-7=313")
# 7: coordinates: AB horizontal, CD vertical, E origin; A left, C up
def ang(u,v): return math.degrees(math.acos((u[0]*v[0]+u[1]*v[1])/math.hypot(*u)/math.hypot(*v)))
res={k:False for k in "ABCD"}
vals=[]
for A,C in [((-1,0),(0,1)),((1,0),(0,1)),((-1,0),(0,-1)),((1,0),(0,-1))]:
    D=(-C[0],-C[1])
    t=math.radians(34)
    Fp=(math.cos(t)*A[0]+math.sin(t)*C[0], math.cos(t)*A[1]+math.sin(t)*C[1])
    assert abs(ang(A,Fp)-34)<1e-9 and abs(ang(Fp,C)-56)<1e-9
    vals.append(ang(Fp,D))
mcq(7,{k:all(abs(v-w)<1e-9 for v in vals) for k,w in zip("ABCD",[34,56,124,146])},"coordinate model, all orientations")
# 8
pts=[(2,3),(4,9),(6,11),(8,9),(10,3)]
A,B,C_=sp.symbols('A B C')
s=sp.solve([A*p*p+B*p+C_-v for p,v in pts],[A,B,C_],dict=True)[0]
vx=-s[B]/(2*s[A]); vy=(s[A]*x**2+s[B]*x+s[C_]).subs(x,vx)
mcq(8,{k:p==(vx,vy) for k,p in zip("ABCD",[(11,6),(10,3),(8,9),(6,11)])},"fit quadratic to all five points, vertex")
# 9
mcq(9,{k:F(sum(s_),3)==sorted(s_)[1] for k,s_ in zip("ABCD",[(4,9,17),(6,14,22),(7,16,22),(8,10,18)])},"mean equals median")
# 10
v=sp.Integer(36)**0+sp.Integer(36)**sp.Rational(1,2)
mcq(10,{k:v==w for k,w in zip("ABCD",[6,7,19,37])},"exact evaluation")
# 11
p1=1/(1+q); e=(1-p1)-p1
mcq(11,{k:sp.simplify(e-w)==0 for k,w in zip("ABCD",[q/(q+1),(1-q)/(q+1),(q-1)/(q+1),(q-2)/(q+1)])},"symbolic identity")
# 12
mins=[F(k*40+2*k*52,60) for k in range(1,2000) if k*40+2*k*52-3*k*40==120]
assert len(mins)==1
mcq(12,{k:mins[0]==w for k,w in zip("ABCD",[12,13,14,22])},"search number of lengths with 120 s excess")
# 13
vol=F(1,2)*4*3*10
mcq(13,{k:vol==w for k,w in zip("ABCD",[17,20,40,60])},"prism volume from figure labels")
# 14
cost=lambda H:15+9*(H-1)
mcq(14,{k:all(g(H)==cost(H) for H in range(1,100)) for k,g in zip("ABCD",[lambda H:6*H+9,lambda H:9*H+15,lambda H:15*H-6,lambda H:9*H+6])},"test formulas for h=1..99")
# 15
cond=lambda V_,f_:f_==0 or F(V_,f_)>=40
mcq(15,{k:all(g(V_,f_)==cond(V_,f_) for V_ in range(0,2001,5) for f_ in range(1,51)) for k,g in zip("ABCD",[lambda V,f:V>=40*f,lambda V,f:V<=40*f,lambda V,f:f>=40*V,lambda V,f:V>=f+40])},"compare truth tables over grid")
# 16
L=line((2,26),(6,50)); assert L(0)==14 and L(7)==56
grid(16,sp.solve(sp.Rational(26)+6*(x-2)-80,x),"line from figure points, volume = 80")
# 17: tangent to x-axis at (-4,0), center on y=6
res={}
for k,(cx,cy,r2) in zip("ABCD",[(-4,6,6),(-4,6,16),(-4,6,36),(4,-6,36)]):
    eq=(x-cx)**2+(y-cy)**2-r2
    roots=sp.roots(sp.Poly(eq.subs(y,0),x))
    res[k]= cy==6 and roots=={-4:2}
mcq(17,res,"double root at x=-4 on y=0 and center on y=6")
# 18
mcq(18,{k:4**2*9==w**2*4 for k,w in zip("ABCD",[3,6,9,12])},"equal cylinder volumes")
# 19
res={}
for k,s_ in zip("ABCD",[(2,3,4),(sp.sqrt(8),3,5),(2,sp.sqrt(5),3),(sp.sqrt(3),4,5)]):
    l=sorted(s_,key=float)
    res[k]=bool(float(l[0]+l[1])>float(l[2])) and sp.simplify(l[0]**2+l[1]**2-l[2]**2)==0
mcq(19,res,"triangle inequality and Pythagorean converse")
# 20
mcq(20,{k:(w+10)**2-w**2==8*w**2 for k,w in zip("ABCD",[30,15,10,5])},"ring area equals 8 times bullseye area")
# 21
s=sp.solve([2*a+b-14,8*a+b+4],[a,b],dict=True)[0]
assert s[a]<0
mcq(21,{k:s[b]==w for k,w in zip("ABCD",[20,14,-3,-10])},"decreasing: f(2)=14, f(8)=-4")
# 22
grid(22,sp.solve((x+6)/2-(x-9)/3-10,x),"solve linear equation")
print(json.dumps(out,indent=1))
