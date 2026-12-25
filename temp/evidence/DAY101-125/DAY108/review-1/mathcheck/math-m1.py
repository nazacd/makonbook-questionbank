import json, statistics
from fractions import Fraction as F
from sympy import *
x,y,h,t,s=symbols('x y h t s')
out=[]
def mc(q,res,method):
    tr=[k for k,v in res.items() if v]
    a=tr[0] if len(tr)==1 else ('none' if not tr else 'multiple')
    out.append(dict(qid=f'math-m1-{q:02d}',answer=a,choice_results={k:bool(v) for k,v in res.items()},method=method))
def gr(q,sols,method):
    sols=[str(v) for v in sols]
    out.append(dict(qid=f'math-m1-{q:02d}',answer=sols[0] if len(sols)==1 else ('none' if not sols else 'multiple'),choice_results=None,all_answers=sols,method=method))
same=lambda a,b: expand(a-b)==0

gr(1,[F(140,100)*45],'140% of 45')
tot=(45*h+30)+(45*(h+2)+20)
mc(2,{k:same(v,tot) for k,v in dict(A=90*h+50,B=90*h+52,C=90*h+140,D=180*h+50).items()},'symbolic sum of both payments')
mc(3,{k:same(v,7*x-4+9) for k,v in dict(A=16*x-4,B=7*x+9,C=7*x+5,D=7*x+59).items()},'g = f + 9')
data=[100+i*i for i in range(20)]
new=[d+3 for d in data]
dm=F(sum(new),20)-F(sum(data),20)
var=lambda d: sum((F(v)-F(sum(d),len(d)))**2 for v in d)/len(d)
sd=sqrt(Rational(var(new).numerator,var(new).denominator))-sqrt(Rational(var(data).numerator,var(data).denominator))
mc(4,dict(A=dm==3 and sd==3,B=dm==3 and sd==0,C=dm==0 and sd==3,D=dm==0 and sd==0),'exact mean/variance of non-constant sample shifted by 3')
grid=[(a,b) for a in range(0,30) for b in range(0,30)]
ch={'A':lambda a,b:7*a+4*b<=62,'B':lambda a,b:11*(a+b)<=62,'C':lambda a,b:4*a+7*b>=62,'D':lambda a,b:4*a+7*b<=62}
mc(5,{k:all(f(a,b)==(4*a+7*b<=62) for a,b in grid) for k,f in ch.items()},'exhaustive over nonnegative integer counts')
k=symbols('k')
gr(6,solve(Eq(k-4,6*7),k),'slope from (0,4) to (7,k)')
H=42-Rational(5,2)*t
def mot(start,delta): return H.subs(t,0)==start and all(H.subs(t,i+1)-H.subs(t,i)==delta for i in range(16))
mc(7,dict(A=mot(42,-Rational(5,2)),B=mot(42,Rational(5,2)),C=mot(Rational(5,2),-42),D=mot(Rational(79,2),-Rational(5,2))),'H(0) and per-second change')
pts={0:40,1:80,2:160,3:320}  # read from figure
mc(8,{k:pts[0]==v for k,v in dict(A=320,B=160,C=80,D=40).items()},'figure value at day 0')
S=(4*x**3-7*x+2)+(x**3+5*x**2-3)
mc(9,{k:same(v,S) for k,v in dict(A=5*x**3+5*x**2-7*x-1,B=5*x**3-2*x**2-1,C=5*x**3+5*x**2-7*x+5,D=5*x**6+5*x**2-7*x-1).items()},'symbolic sum')
sol=solve(Eq(4*x+10,(2*x+7)+(3*x-19)),x)
ang=[4*v+10 for v in sol if 2*v+7>0 and 3*v-19>0 and 0<4*v+10<180]
mc(10,{k:ang==[v] for k,v in dict(A=129,B=98,C=82,D=22).items()},'exterior angle theorem with angle validity')
# figure: vertices read from graph
f=lambda v: 2*abs(v+3)-4
assert [f(v) for v in (-10,-5,-3,-1,0,4)]==[10,0,-4,0,2,10]
xs=[F(i,4) for i in range(-40,17)]
m=min(f(v) for v in xs)
gr(11,[v for v in xs if f(v)==m],'argmin of V read from figure')
slope=F(18-8,1-(-3))
gr(12,[8+slope*(9+3)],'linear extrapolation')
ts=[v for v in solve(Eq(18*t,Rational(2,5)*t**2),t) if 0<v<=60]
assert len(ts)==1
mc(13,{k:18*ts[0]==v and Rational(2,5)*ts[0]**2==v for k,v in dict(A=45,B=324,C=405,D=810).items()},'meeting time in (0,60]')
hf=-Rational(8,100)*x**2+Rational(136,100)*x+Rational(13,2)
peak=hf.subs(x,solve(diff(hf,x),x)[0])
mc(14,dict(A=hf.subs(x,0)==Rational(13,2),B=False,C=peak==Rational(13,2),D=False),'reasoned: 6.5 is h(0), release height; peak differs; basket position not given by constant')
roots=set(solve(x**2-19*x+84,x))
mc(15,{k:set(v)==roots for k,v in dict(A=(7,12),B=(6,14),C=(4,21),D=(-7,-12)).items()},'solve quadratic')
# figure: intercepts (-5,0),(0,8)
gr(16,[F(1,2)*5*8],'right triangle from figure intercepts')
R=180-(pi/12+5*pi/18)*180/pi
mc(17,{k:simplify(R-v)==0 for k,v in dict(A=50,B=65,C=115,D=295).items()},'angle sum, radians to degrees')
sols=[(m_,86-m_) for m_ in range(87) if 4*m_+9*(86-m_)==524]
assert len(sols)==1
mc(18,{k:9*sols[0][1]==v for k,v in dict(A=200,B=324,C=344,D=450).items()},'exhaustive member/visitor split')
a,b=symbols('a b')
so=solve([a+b-45,Rational(8,100)*a+Rational(20,100)*b-Rational(12,100)*45],[a,b])
gr(19,[so[b]],'mixture system')
T=(x-2+7)**2+(y+9-3)**2-23
ch=dict(A=(x-5)**2+(y-6)**2,B=(x-9)**2+(y+6)**2,C=(x+5)**2+(y+12)**2,D=(x+5)**2+(y+6)**2)
mc(20,{k:same(v-23,T) for k,v in ch.items()},'translate circle equation')
ss=[v for v in solve(Eq(6*64-2*s**2+4*s*8,440),s) if 0<v<8]
assert len(ss)==1
V=512-8*ss[0]**2
mc(21,{k:V==v for k,v in dict(A=456,B=480,C=Rational(975,2),D=508).items()},f'surface area gives tunnel side {ss[0]}')
L=4*(3*x-5)-2*(x-7); Rr=Rational(2,3)*(15*x-9)
S_=solveset(Eq(L,Rr),x,Reals)
mc(22,dict(A=S_==FiniteSet(0),B=S_==FiniteSet(7),C=S_==Reals,D=S_==EmptySet),'solveset over reals')
print(json.dumps(out,indent=1))
