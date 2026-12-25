import json, math
from fractions import Fraction as F
import sympy as sp
out=[]
def mcq(n,res,method):
    t=[k for k,v in res.items() if v]
    out.append({"qid":"math-m1-%02d"%n,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),
                "choice_results":res,"method":method})
def grid(n,sols,method):
    s=sorted(set(str(x) for x in sols))
    out.append({"qid":"math-m1-%02d"%n,"answer":s[0] if len(s)==1 else ("none" if not s else "multiple"),
                "choice_results":None,"all_answers":s,"method":method})
x,w,c,P,t,n,m,d,k,a=sp.symbols('x w c P t n m d k a')

# 1: enumerate all sales splits; system's solution set must equal the situation's
real={(i,j) for i in range(54) for j in range(54) if i+j==53 and 11*i+7*j==471}
def sysq(s1,a1,b1,s2):
    sol=sp.solve([w+c-s1,a1*w+b1*c-s2],[w,c],dict=True)
    eqs={(sp.expand(w+c-s1)),(sp.expand(a1*w+b1*c-s2))}
    return eqs=={w+c-53,11*w+7*c-471} and {(int(sol[0][w]),int(sol[0][c]))}==real
mcq(1,{"A":sysq(471,11,7,53),"B":sysq(471,7,11,53),"C":sysq(53,7,11,471),"D":sysq(53,11,7,471)},"enumerate sales splits and compare equations")

# 2
bal=lambda p:p+F(4,100)*p+15
ch={"A":lambda p:F(4,100)*p+15,"B":lambda p:F(104,100)*p+F(6,10),"C":lambda p:F(104,100)*p+15,"D":lambda p:F(14,10)*p+15}
mcq(2,{k_:all(f(p)==bal(p) for p in [0,1,100,2500,F(7,3)]) for k_,f in ch.items()},"P + 4% of P + 15 at sample values")

# 3: points read from figure
ys=[5,7,10,13,19,26,36,51,70]; xs=list(range(9))
def sse(model,yy):
    X=xs; Y=yy; mx=sum(X)/9; my=sum(Y)/9
    b=sum((i-mx)*(j-my) for i,j in zip(X,Y))/sum((i-mx)**2 for i in X); A=my-b*mx
    return b,A
bl,al=sse('lin',ys); sl=sum((y-(al+bl*i))**2 for i,y in zip(xs,ys))
be,ae=sse('exp',[math.log(y) for y in ys]); se=sum((y-math.exp(ae+be*i))**2 for i,y in zip(xs,ys))
inc=all(q>p for p,q in zip(ys,ys[1:]))
mcq(3,{"A":(not inc) and se<sl,"B":(not inc) and sl<=se,"C":inc and be>0 and se<sl,"D":inc and bl>0 and sl<=se},"least-squares linear vs exponential fit of figure points")

# 4
g={"A":6-240*t,"B":240-6*t,"C":240+6*t,"D":240*t-6}
mcq(4,{k_:all(f.subs(t,v)==240-sum([6]*v) for v in range(41)) for k_,f in g.items()},"simulate draining for t=0..40")

# 5
truth=[i for i in range(0,200) if 320+75*i<=1900]
q={"A":lambda i:320+75*i<=1900,"B":lambda i:320+75*i>=1900,"C":lambda i:75+320*i<=1900,"D":lambda i:75+320*i>=1900}
mcq(5,{k_:[i for i in range(200) if f(i)]==truth for k_,f in q.items()},"compare allowed walker counts")

# 6 vertical angles (figure: opposite angles)
grid(6,sp.solve(sp.Eq(3*x+10,70),x),"vertical angles are equal")
# 7
grid(7,[s for s in sp.solve(5*x**2-180,x) if s>0],"positive root of 5x^2=180")
# 8
vol=(3*x)*(2*x)*(x+5)
v={"A":5*x**3+25*x**2,"B":6*x**2+30*x,"C":6*x**3+5,"D":6*x**3+30*x**2}
mcq(8,{k_:sp.expand(f-vol)==0 for k_,f in v.items()},"expand product of dimensions")
# 9
grid(9,[3*sp.sqrt(18+7)],"substitute x=18")
# 10
grid(10,[p for p in range(87) if (86-p)-p==14],"exhaustive search")
# 11
pop=[F(32000)]
for i in range(10): pop.append(pop[-1]*F(103,100))
pf={"A":lambda i:32000*F(97,100)**i,"B":lambda i:32000*F(103,100)**i,"C":lambda i:32000*F(13,10)**i,"D":lambda i:32000+F(103,100)*i}
mcq(11,{k_:all(f(i)==pop[i] for i in range(11)) for k_,f in pf.items()},"iterate 3% growth")
# 12
def never(kv):
    return sp.solveset(sp.Eq(6*(kv*x-3)+5*x,2*(4*x-7)),x,sp.S.Reals)==sp.S.EmptySet
kk={"A":sp.Rational(-1,6),"B":sp.Rational(1,2),"C":sp.Rational(4,3),"D":sp.Integer(3)}
mcq(12,{k_:never(v_) for k_,v_ in kk.items()},"equation has no real solution")
# 13
mcq(13,{"A":False,"B":False,"C":True,"D":False},"reasoned: random sample drawn only from the sign-in list, so generalize to those who signed in")
# 14
h=lambda s:-F(5,100)*(s-40)**2+95
grid_t=[F(i,10) for i in range(801)]
peak=max(grid_t,key=h)
ret=[s for s in grid_t if s>0 and h(s)==h(0)]
mcq(14,{"A":h(0)==40,"B":peak==40,"C":max(map(h,grid_t))-h(0)==40,"D":40 in ret},"evaluate h on [0,80] and test each statement")
# 15
e={"A":m+2,"B":sp.Rational(2,3)*m,"C":6*m,"D":sp.Rational(3,2)*m}
mcq(15,{k_:all(f.subs(m,v_)==sp.Rational(6,4)*v_ for v_ in [0,4,8,10]) for k_,f in e.items()},"proportion 6 km per 4 cm")
# 16
grid(16,[17*s for s in sp.solve(17+x+17-43,x) if s>0],"path PQ+QR+RS=43, area PQ*QR")
# 17
J,K,L=sp.Matrix([0,20]),sp.Matrix([0,0]),sp.Matrix([21,0])
assert (J-L).norm()==29
cosL=(J-L).dot(K-L)/((J-L).norm()*(K-L).norm())
cc={"A":sp.Rational(29,21),"B":sp.Rational(20,21),"C":sp.Rational(21,29),"D":sp.Rational(20,29)}
mcq(17,{k_:v_==cosL for k_,v_ in cc.items()},"coordinates and dot product")
# 18
y=sp.symbols('y')
eq={"A":((x-9)**2+(y+4)**2,7),"B":((x-9)**2+(y+4)**2,49),"C":((x+9)**2+(y-4)**2,7),"D":((x+9)**2+(y-4)**2,49)}
pts=[(-9+7,4),(-9-7,4),(-9,11),(-9,-3),(-9+sp.Rational(21,5),4+sp.Rational(28,5))]
mcq(18,{k_:all(l.subs({x:p,y:q_})==r for p,q_ in pts) for k_,(l,r) in eq.items()},"points at distance 7 from (-9,4) satisfy equation")
# 19
M,B=sp.symbols('M B')
s=sp.solve([3*M+B-22,6*M+B-37,9*M+B-52],[M,B],dict=True)
grid(19,[s_[B] for s_ in s],"fit line to all three table points")
# 20
r=sp.Poly(2*x*(x-3)-(x-7),x).real_roots()
mcq(20,{"A":len(r)==0,"B":len(set(r))==1 and r[0]>0,"C":len(set(r))==2 and all(i>0 for i in r),"D":len(set(r))==2 and min(r)<0<max(r)},"real roots of 2x^2-7x+7=0")
# 21 rim points (+-5,2) from figure
sa=sp.solve([a*25-2,a*(-5)**2-2],a,dict=True)
grid(21,[s_[a] for s_ in sa],"rim points (-5,2),(5,2) on y=ax^2")
# 22
A_,B_,C_=sp.symbols('A B C',positive=True)
sol=sp.solve([A_/B_-sp.Rational(5,6),(B_-C_)/C_-sp.Rational(5,4)],[A_,B_],dict=True)
val=sp.simplify(((A_+B_)/(B_+C_)).subs(sol[0]))
rr={"A":sp.Rational(33,26),"B":sp.Rational(55,54),"C":sp.Rational(11,13),"D":sp.Rational(22,39)}
mcq(22,{k_:v_==val for k_,v_ in rr.items()},"solve for a,b in terms of c")
for o in out:
    if o["choice_results"]: o["choice_results"]={k_:bool(v_) for k_,v_ in o["choice_results"].items()}
print(json.dumps(out,indent=1))
