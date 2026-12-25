import json, itertools
from fractions import Fraction as F
import sympy as sp
x,y,p,h,n,t,c,k=sp.symbols('x y p h n t c k')
out=[]
def mcq(i,res,method):
    true=[a for a,v in res.items() if v]
    ans=true[0] if len(true)==1 else ('none' if not true else 'multiple')
    out.append(dict(qid="math-m2-%02d"%i,answer=ans,choice_results={a:bool(v) for a,v in res.items()},method=method))
def grid(i,sols,method):
    s=[str(v) for v in sols]
    out.append(dict(qid="math-m2-%02d"%i,answer=s[0] if len(s)==1 else ('none' if not s else 'multiple'),choice_results=None,all_answers=s,method=method))
def eq(a,b): return sp.simplify(a-b)==0
L=lambda d,f:{a:f(v) for a,v in d.items()}
ch=lambda s:dict(zip("ABCD",s))

# 1
m,b=sp.symbols('m b'); data=[(4,80),(6,110),(8,140)]
s=sp.solve([m*a+b-v for a,v in data],[m,b],dict=True)[0]
mcq(1,L(ch([15,20,50,80]),lambda v:v==s[b]),"fit line to all three rows, evaluate at 0")
# 2
mcq(2,L(ch([(x+6)*(y-6),(x*y-6)**2,(x*y+18)*(x*y-18),(x*y+6)*(x*y-6)]),lambda e:sp.expand(e-(x**2*y**2-36))==0),"expand each and compare")
# 3
grid(3,[r for r in range(1,1000) if r*(r+5)==84],"search positive integer rows")
# 4
grid(4,[r for r in sp.solve(5*t*(8-t),t) if r>0],"positive root of h(t)=0 (t=0 is launch)")
# 5
X=sp.Symbol('X',real=True)
mcq(5,L(ch([2**X+1,X**2-1,X**3,sp.Abs(X)-2]),lambda f:sp.solveset(f,X,sp.S.Reals)==sp.S.EmptySet),"real zero set of each function")
# 6
mcq(6,L(ch([25,45,85,360]),lambda v:F(2,10)*(v-10)==7),"substitute each choice")
# 7
a,bb,cc=sp.symbols('a bb cc',positive=True)
sols=sp.solve([a*bb-40,a*cc-55,bb*cc-88],[a,bb,cc],dict=True)
grid(7,sorted({d[a]*d[bb]*d[cc] for d in sols}),"solve three face areas for edges, multiply")
# 8
B=lambda q:F(1000,q+1)
mcq(8,L(ch([800,750,500,300]),lambda v:v==B(1)-B(4)),"B(1)-B(4)")
# 9
r,th=sp.symbols('r th',positive=True)
s=sp.solve([th*r**2/2-24*sp.pi,r*th-4*sp.pi],[r,th],dict=True)
mcq(9,L(ch([12,6,2*sp.sqrt(6),2]),lambda v:any(eq(d[r],v) and d[th]<=2*sp.pi for d in s)),"sector area and arc length system")
# 10
ineqs=ch([lambda c,k:2*c+3*k>=26,lambda c,k:3*c+2*k<=26,lambda c,k:3*c+2*k>=26,lambda c,k:c+k>=26])
mcq(10,L(ineqs,lambda f:all(f(i,j)==(3*i+2*j>=26) for i in range(40) for j in range(40))),"truth table vs seat condition on grid")
# 11
def feas(M):
    # sorted a<=b<=9<=d<=M, sum 70
    return any(a_+b_+9+d+M==70 for a_ in range(1,10) for b_ in range(a_,10) for d in range(9,M+1))
best=max(M for M in range(9,71) if feas(M))
mcq(11,L(ch([48,50,52,58]),lambda v:v==best),"exhaustive search over sorted lists")
# 12
o=F(1); s_=o*(1-F(20,100))
grid(12,[(o-s_)/s_*100],"percent increase from 0.8L to L")
# 13
eqs=ch([(5,7,3),(7,5,3),(7,5,180),(5,7,180)])
def ok13(e):
    A,Bb,C=e
    return all((A*i+Bb*j==C)==(5*i+7*j==3*60) for i in range(0,200) for j in range(0,200))
mcq(13,L(eqs,ok13),"solution set equals that of 5x+7y=180 minutes")
# 14
sol=set(sp.solve((x-3)*(x+8)-2*(x-3),x))
mcq(14,L(ch([{-6},{3},{-6,3},{-8,3}]),lambda v:v==sol),"solve PQ=2P")
# 15
dC=F(27)/F(18,10)
mcq(15,L(ch([F(28,10),F(9),F(15),F(486,10)]),lambda v:v==F(round(dC*10),10)),"difference 27/1.8")
# 16 (figure: lines x+y=12 and 5x+2y=36, point (6,3))
px,py=6,3; has12=px+py==12; w36=5*px+2*py==36
mcq(16,{"A":w36 and not has12,"B":has12 and not w36,"C":has12 and w36,"D":False},"test (6,3) in both conditions; D misreads coordinates as point values")
# 17
H=sp.Symbol('H',positive=True)
hs=sp.solve(sp.Eq(F(16,10)/2,H/7),H)[0]
mcq(17,L(ch([F(875,100),F(72,10),F(66,10),F(56,10)]),lambda v:eq(sp.Rational(v.numerator,v.denominator),hs)),"equal angles: similar right triangles")
# 18
d=(p+n)/(h+1)-p/h
mcq(18,L(ch([n/(h+1),(p-h*n)/(h*(h+1)),(h*n-p)/(h*(h+1)),(h*n+p)/(h*(h+1))]),lambda e:sp.simplify(e-d)==0),"symbolic difference")
# 19
grid(19,[F(640-464,640)],"concrete count over total")
# 20
mass=F(8,10)**2*F(1,2)*2400
mcq(20,L(ch([7500,1536,960,768]),lambda v:v==mass),"volume times density")
# 21 (figure points)
pts=[(-4,-1),(0,1),(5,2)]
def ok21(f):
    return sp.calculus.util.continuous_domain(f,X,sp.S.Reals)==sp.Interval(-4,sp.oo) and all(eq(f.subs(X,a),v) for a,v in pts)
mcq(21,L(ch([sp.sqrt(X+4)-1,sp.sqrt(X+4)+1,sp.sqrt(X-4)-1,sp.sqrt(X)+1]),ok21),"domain and marked points read from figure")
# 22
s=sp.solve([x**2+y**2-100,y-(x+10)/sp.Integer(2)],[x,y],dict=True)
hit=[d[y] for d in s if d[y]>0]
mcq(22,L(ch([6,8,10,16]),lambda v:hit==[v]),"line-semicircle intersection other than the projector")
print(json.dumps(out,indent=1))
