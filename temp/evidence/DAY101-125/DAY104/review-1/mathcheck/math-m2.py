import json
from fractions import Fraction as F
import sympy as sp
x,y,m,t,w,r,n,a,c,k,b=sp.symbols('x y m t w r n a c k b')
R=sp.Rational
out=[]
def mcq(i,res,method):
    good=[l for l,v in res.items() if v]
    ans=good[0] if len(good)==1 else ('none' if not good else 'multiple')
    out.append({"qid":f"math-m2-{i:02d}","answer":ans,"choice_results":{l:bool(v) for l,v in res.items()},"method":method})
def grid(i,vals,method):
    vals=sorted(set(vals))
    s=[str(v) for v in vals]
    out.append({"qid":f"math-m2-{i:02d}","answer":s[0] if len(s)==1 else ('none' if not s else 'multiple'),"choice_results":None,"all_answers":s,"method":method})
def eq(p,q): return sp.simplify(p-q)==0

h=lambda T:R(14,10)*T+6
mcq(1,{"A":h(0)==R(14,10),"B":all(h(T+1)-h(T)==R(14,10) for T in range(20)),"C":False,
 "D":(h(R(14,10))-h(0))==1},"reasoned: slope of h is the rise per second; h(0)=6; no total rise given; 1.4 s per metre fails")
true_d=R(84,60)*m
mcq(2,{"A":eq(84*m,true_d),"B":eq(5040*m,true_d),"C":eq(m/R(14,10),true_d),"D":eq(R(14,10)*m,true_d)},"84 km/h = 84/60 km per minute")
s=sp.solve([sp.Eq(sp.Abs(4*sp.Symbol('x',real=True)-6)+3,29)][0],sp.Symbol('x',real=True))
assert len(s)==2
mcq(3,{l:sp.prod(s)==v for l,v in zip("ABCD",[40,3,-40,-64])},"solve the absolute value equation, multiply roots")
mcq(4,{l:F(4,10)*v+F(17,10)==F(53,10) for l,v in zip("ABCD",[F(144,100),F(9),F(35,2),F(90)])},"substitute into 0.4n+1.7=5.3")
cold=r-R(17,100)*r
mcq(5,{l:eq(e,cold) for l,e in zip("ABCD",[R(83,100)*r,R(17,100)*r,R(117,100)*r,r-17])},"r reduced by 17 percent")
mcq(6,{l:(f.subs(x,0)==-11 and sp.diff(f,x)==6) for l,f in zip("ABCD",[-11*x+6,11*x-6,6*x+11,6*x-11])},"check slope and y-intercept")
W=sp.solve(19-R(8,10)*w-R(62,10),w)[0]
used=R(8,10)*W; left=19-used
mcq(7,{"A":used==R(62,10),"B":W==R(62,10),"C":left==R(62,10),"D":R(8,10)==R(62,10)},f"reasoned: w={W}, used={used}, left={left}")
P=lambda T:12600*R(93,100)**T
pct=[(P(T+1)-P(T))/P(T) for T in range(10)]
mcq(8,{"A":all(p==-R(7,100) for p in pct),"B":all(p==R(7,100) for p in pct),"C":all(p==-R(93,100) for p in pct),"D":all(P(T+1)-P(T)==-R(93,100) for T in range(10))},"year-over-year ratio of P")
rad=sp.solve(2*sp.pi*r-9*sp.pi,r)[0]; V=R(4,3)*sp.pi*rad**3
mcq(9,{l:eq(v*sp.pi,V) for l,v in zip("ABCD",[R(1215,10),R(18225,100),R(3645,10),972])},"radius from circumference, sphere volume")
ok=lambda v: v>0 and F(35,100)/v<=F(1,14)
grid_pts=[F(i,100) for i in range(1,100001)]
conds={"A":lambda v:0<v<=F(49,10),"B":lambda v:v>=F(5,2),"C":lambda v:v>=F(49,10),"D":lambda v:v>=490}
mcq(10,{l:all(f(v)==ok(v) for v in grid_pts) for l,f in conds.items()},"compare each inequality set with 0.35/r<=1/14 on a fine grid")
ratio=sp.real_root(R(81,192),3); fk1=192/ratio
mcq(11,{l:eq(fk1,v) for l,v in zip("ABCD",[144,229,240,256])},"base^3=81/192, f(k-1)=192/base")
sols=sp.solve([y-(x**2-6*x+2),2*x+y-7],[x,y],dict=True); ys=[s_[y] for s_ in sols]
mcq(12,{l:any(eq(v,q) for q in ys) for l,v in zip("ABCD",[-5,-3,-1,5])},f"solve system; y values {ys}")
W_=sp.symbols('W',positive=True); area=W_*(132-3*W_)
crit=sp.solve(sp.diff(area,W_),W_)[0]; assert sp.diff(area,W_,2)<0 and 0<crit<44
grid(13,[area.subs(W_,crit)],"L+3w=132, maximize wL")
expr=sp.Poly(sp.expand((a*x-7)*(3*x+c)),x)
ss=sp.solve([expr.coeff_monomial(x**2)-18,expr.coeff_monomial(1)+63],[a,c],dict=True)
grid(14,[expr.coeff_monomial(x).subs(s_) for s_ in ss],"solve a,c from coefficients")
grid(15,sp.solve((9+11+17+20+b)/R(5)-13,b),"mean equation")
grid(16,sp.solve(16*b-304,b),"area = width * length")
u=sp.symbols('u'); U=sp.solve(18*u-180,u)[0]; P_,Q_,R_=3*U,4*U,11*U
ext=180-R_
mcq(17,{l:ext==v for l,v in zip("ABCD",[30,40,70,110])},"angles from ratio; exterior angle at R")
B=lambda T:640*R(105,100)**T
d=B(6)-B(5); assert abs(d-41)<R(1,2)
near=lambda v:abs(v-41)<R(1,2)
mcq(18,{"A":near(B(6)-B(0)),"B":near(B(6)-B(5)),"C":all(near(B(i)-B(i-1)) for i in range(1,7)),"D":near(100*(B(6)-B(5))/B(5))},"reasoned: B(6)-B(5) is growth in year 6; each alternative quantity tested")
quad=sp.expand(x**2+7*x+10+k*(x+1)); ks=sp.solve(sp.discriminant(quad,x),k)
assert all(len(set(sp.solve(quad.subs(k,v),x)))==1 for v in ks)
mcq(19,{l:sum(ks)==v for l,v in zip("ABCD",[-10,-9,-1,10])},f"discriminant zero; k in {ks}")
# Figure: right angle at C, CD perpendicular to AB, AC=12, DB=10
ad=sp.symbols('ad',positive=True)
AD=sp.solve(12**2-ad*(ad+10),ad)
grid(20,[v+10 for v in AD],"AC^2=AD*AB with AB=AD+10")
tt,hh=sp.symbols('tt hh')
s_=sp.solve([hh*0+tt-(8+R(11,2)*hh),tt-(17+R(13,4)*hh)],[tt,hh],dict=True)[0]
mcq(21,{l:s_[tt]==v for l,v in zip("ABCD",[4,22,25,30])},f"equate costs; hours {s_[hh]}")
# Figure: line through (0,4) and (2,1)
slope=R(1-4,2-0); K=slope*4+4
mcq(22,{l:K==v for l,v in zip("ABCD",[-2,0,2,4])},"line through (0,4),(2,1) read from figure, evaluate at x=4")
print(json.dumps(out,indent=1))
