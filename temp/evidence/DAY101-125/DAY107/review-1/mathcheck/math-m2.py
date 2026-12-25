import json
from fractions import Fraction as F
from sympy import *
x,y,a,t=symbols('x y a t')
out=[]
def mcq(q,res,method):
    t_=[k for k,v in res.items() if v]
    ans=t_[0] if len(t_)==1 else ('none' if not t_ else 'multiple')
    out.append(dict(qid=f"math-m2-{q:02d}",answer=ans,choice_results={k:bool(v) for k,v in res.items()},method=method))
def grid(q,vals,method):
    vals=[str(v) for v in vals]
    out.append(dict(qid=f"math-m2-{q:02d}",answer=vals[0] if len(vals)==1 else ('none' if not vals else 'multiple'),choice_results=None,all_answers=vals,method=method))

# 1: line read from figure (0,64)-(12,16)
grid(1,[s for s in solve(64+Rational(16-64,12)*t-24,t) if 0<=s<=12],"line from figure (0,64),(12,16), solve =24")
# 2
X,Y=symbols('X Y',positive=True)
e=12*X**-4*Y**2
mcq(2,{k:simplify(v-e)==0 and not neg for k,v,neg in [('A',-12*X**4*Y**2,False),('B',Y**2/(12*X**4),False),('C',12/(X**4*Y**2),False),('D',12*Y**2/X**4,False)]},"symbolic equality")
# 3
tri=set()
for p in range(1,31):
  for q in range(1,31):
    r=30-p-q
    if r>0:
      s=sorted((p,q,r))
      if s[0]+s[1]>s[2] and len(set(s))<3: tri.add(tuple(s))
mcq(3,{k:len(tri)==v for k,v in dict(A=6,B=7,C=8,D=14).items()},f"enumeration: {len(tri)} triangles")
# 4
m=symbols('m'); ms=solve(3*m+7-40,m)
grid(4,ms,"solve for slope")
# 5
e=28*x**5*y+42*x**2*y**3
B=14*x**2*y
mcq(5,{k:expand(B*v-e)==0 for k,v in dict(A=2*x**3+3*y**3,B=2*x**3*y+3*y**2,C=2*x**3+3*y**2,D=14*x**3+28*y**2).items()},"expand each")
# 6 points read from figure; line (0,.5)-(6,3.5)
pts=[(.5,1.1),(1,.46),(1.5,1.45),(2,1.5),(2.5,2.1),(3,1.26),(3.5,2.61),(4,2.71),(4.5,2.23),(5,3.33)]
n=sum(F(str(v))>F(1,2)+F(str(u))/2 for u,v in pts)
mcq(6,{k:n==v for k,v in dict(A=1,B=3,C=4,D=6).items()},f"figure points vs line: {n} above, (2,1.5) on line")
# 7
h0,hmax=24,32
mcq(7,{k:hmax-h0==v for k,v in dict(A=8,B=12,C=24,D=32).items()},"figure: peak 32 minus start 24")
# 8
f=interpolate([(1,5),(2,9),(3,13)],x); p=solve(f-2*x-17,x)[0]; q=f.subs(x,p)
mcq(8,{k:q==v for k,v in dict(A=8,B=13,C=23,D=33).items()},f"intersection ({p},{q})")
# 9
pts9=[(-2,0),(0,-24),(6,0)]
mcq(9,{k:all(v.subs(x,u)==w for u,w in pts9) for k,v in dict(A=x**2-4*x-12,B=2*x**2-8*x-24,C=2*x**2+8*x-24,D=x**2-4*x-24).items()},"plug in the three points")
# 10
good=lambda L:abs(L-12)<=F(3,10)
grid10=[F(i,100) for i in range(0,1401)]
def iv(lo,hi): return all((F(lo)<=L<=F(hi))==good(L) for L in grid10)
mcq(10,{'A':iv('11.7','12.3'),'B':iv('12','12.3'),'C':iv('0.3','12'),'D':iv('11.4','12.6')},"grid compare with |L-12|<=0.3")
# 11
mn=F(sum([11,-8,19,0,3]),5)
mcq(11,{k:mn==F(v) for k,v in dict(A='8.2',B='6.25',C='5',D='3').items()},f"mean={mn}")
# 12
nn=symbols('nn')
grid(12,solve((540+Rational('2.2')*nn)/nn-Rational('4.6'),nn),"solve average cost")
# 13
r=symbols('r',real=True)
sol=solve(4*Abs(5*r-7)+9-41,r); assert len(sol)==2
grid(13,[abs(sol[0]-sol[1])],f"roots {sol}")
# 14
eq=x/(x-3)+Rational(4)/(x+2)-15/(x**2-x-6)
num,den=fraction(cancel(together(eq)))
S={s for s in solve(num,x) if s.is_real and (s-3)*(s+2)!=0}
mcq(14,{'A':S=={3},'B':S=={-9},'C':S=={-9,3},'D':S==set()},f"solution set {S}")
# 15
rp=symbols('rp',positive=True)
grid(15,solve(pi*rp**2-289*pi,rp),"positive radius")
# 16
val=solve(9*a-117,a)[0]
mcq(16,{k:val==v for k,v in dict(A=108,B=18,C=13,D=9).items()},"solve 9u=117")
# 17 right triangle: vertical rise h-6 opposite the 8 deg angle; hypotenuse = ramp
th=8*pi/180
def ok(expr_f):
    for h in [7,10,30]:
        L=symbols('L',positive=True)
        true=nsolve(L*sin(th)-(h-6),L,10,prec=30)
        if abs(N(expr_f(h),30)-true)>1e-15: return False
    return True
mcq(17,{'A':ok(lambda h:(h-6)/sin(th)),'B':ok(lambda h:(h-6)/tan(th)),'C':ok(lambda h:h/sin(th)),'D':ok(lambda h:(h-6)/cos(th))},"ramp is hypotenuse, rise h-6 = L sin8")
# 18
R2=23+49+9; d=2*sqrt(R2)
mcq(18,{k:simplify(d-v)==0 for k,v in dict(A=9,B=2*sqrt(23),C=18,D=81).items()},f"complete square r^2={R2}, diameter")
# 19
grid(19,[(5*3)*(4*3)],"scale each side")
# 20
end=solve(21-Rational(6,10)*t,t)[0]
dom=Interval(0,end)
mcq(20,{'A':dom==Interval(0,Rational('12.6')),'B':dom==Interval(0,21),'C':dom==Interval(0,oo),'D':dom==Interval(0,35)},f"D=0 at t={end}")
# 21
mass=F('1.5')*F('1.2')*F('0.8')*250
grid(21,[F(16200)/mass],f"mass per bale {mass}")
# 22
av=solve((x**3+a*x**2-22*x-40).subs(x,5),a)[0]
rs=roots(Poly(x**3+av*x**2-22*x-40,x)); lst=[k for k,m_ in rs.items() for _ in range(m_)]; lst.remove(5); s=sum(lst)
mcq(22,{k:s==v for k,v in dict(A=-8,B=-6,C=-1,D=1).items()},f"a={av}, other roots {lst}")
print(json.dumps(out,indent=1))
