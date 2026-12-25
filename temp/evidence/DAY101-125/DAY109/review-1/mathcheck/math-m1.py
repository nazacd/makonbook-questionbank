import json, re
from fractions import Fraction as F
from sympy import *
import re
x,y,n,p,q,t,k,w,a=symbols('x y n p q t k w a')
kp=symbols('kp',positive=True)
Q=json.load(open('/home/user/makonbook-questionbank/work/DAY109/in/mathcheck/math-m1.json'))
C={d['qid']:d['choices'] for d in Q}
out=[]
def mc(i,test,method):
    qid='math-m1-%02d'%i
    r={L:bool(test(L,v)) for L,v in C[qid].items()}
    t_=[L for L in r if r[L]]
    out.append(dict(qid=qid,answer=t_[0] if len(t_)==1 else ('none' if not t_ else 'multiple'),choice_results=r,method=method))
def grid(i,vals,method):
    s=sorted(set(vals))
    out.append(dict(qid='math-m1-%02d'%i,answer=str(s[0]) if len(s)==1 else ('none' if not s else 'multiple'),choice_results=None,all_answers=[str(v) for v in s],method=method))
num=lambda v:F(v.replace(',','').replace('{','').replace('}',''))

def t1(L,v):
    nv=int(v)
    ps=[pp for pp in range(41) if nv+pp+6+11==40]
    return bool(ps) and F(nv+6,40)==F(3,8)
mc(1,t1,'total 40 with p>=0 and P(beeswax)=(n+6)/40=3/8')
mc(2,lambda L,v: (84-int(v))==3*int(v),'made = 84 - missed = 3*missed')
mc(3,lambda L,v: num(v)==F(6,10)*(2025-2010)+14,'D(15)')
# graph: halving every 4 min through plotted points (read from figure)
dye=lambda m:80*Rational(1,2)**Rational(m,4)
assert [dye(m) for m in (0,4,8,12,16)]==[80,40,20,10,5]
mc(4,lambda L,v: dye(int(v))==10,'graph read: decreasing curve, value 10 at x')
def expr(s):
    m=re.fullmatch(r'\\\((\d+)k\^\{(\d+)\}\\\)',s); return int(m[1])*kp**int(m[2])
mc(5,lambda L,v: all(expr(v).subs(kp,z)==sqrt(144*Rational(z)**14) for z in (Rational(1,2),2,3,7)),'evaluate sqrt(144k^14) at several k>0')
def t6(L,v):
    s=int(v)
    # same line: coefficient triples proportional
    sols=solve([(p+2)*(-6)-(-9)*8, (-9)*(p+q-4)-(-6)*(2*q), p+q-s],[p,q],dict=True)
    return bool(sols)
mc(6,t6,'proportional coefficients, require p+q=choice')
m_,b_=symbols('m b')
s7=solve([m_+b_-620,4*m_+b_-1490],[m_,b_]); grid(7,[s7[m_]],'linear slope from two points')
mc(8,lambda L,v: 45*Integer(2)**int(v)==360,'E(n)=360')
mc(9,lambda L,v: Integer(11)**(Rational(v)+4)==Integer(11)**18,'substitute x')
# q10: points read from graph
pts=[(0,100),(2,144),(4,207),(6,299),(8,430),(10,619),(12,892)]
d=[pts[i+1][1]-pts[i][1] for i in range(6)]; rat=[pts[i+1][1]/pts[i][1] for i in range(6)]
inc=all(z>0 for z in d); lin=max(d)-min(d)<10; ex=max(rat)-min(rat)<0.05
mc(10,lambda L,v:{'Decreasing linear':not inc and lin,'Decreasing exponential':not inc and ex,'Increasing linear':inc and lin,'Increasing exponential':inc and ex}[v],'reasoned: graph points increase with near-constant ratio, not constant difference')
mc(11,lambda L,v: num(v)==(70-2*5)*(50-2*5)*(40-2*5),'figure 70x50x40, subtract 5 on each face')
mc(12,lambda L,v: 20+40*num(v)==160,'20+40c=160')
mc(13,lambda L,v: (F(65)-int(v),F(65)+int(v))==(61,69),'interval mean +/- margin equals (61,69)')
def rhs(s): 
    s=s[2:-2].replace('y =','').strip()
    return sympify(re.sub(r'(\d)x',r'\1*x',s))
mc(14,lambda L,v: all(rhs(v).subs(x,X)==Y for X,Y in [(1,23),(2,16),(3,9),(4,2)]),'all four pairs satisfy')
def t15(L,v):
    s=v[2:-2].replace('\\le','<=').replace('\\ge','>=').replace('1.5t','R(3,2)*t').replace('23t','23*t').replace('1.5 +','R(3,2) +')
    f=lambdify(t,sympify(s,locals={'R':Rational,'t':t}))
    return all(bool(f(Rational(j,3)))==(23+Rational(3,2)*Rational(j,3)>=85) for j in range(0,601))
mc(15,t15,'compare solution sets on a grid of t>=0 incl. boundary 124/3')
mc(16,lambda L,v: int(v)>0 and F(96,int(v)+5)==6,'f(a)=6')
grid(17,[75*sqrt(1-Rational(3,5)**2)],'75*cos(theta), theta acute since panel leans')
def t18(L,v):
    e={'A':7*x/w-4,'B':4-7*x/w,'C':4*w-7*x,'D':4-w/(7*x)}[L]
    exp_={'A':r'\(y = \frac{7x}{w} - 4\)','B':r'\(y = 4 - \frac{7x}{w}\)','C':r'\(y = 4w - 7x\)','D':r'\(y = 4 - \frac{w}{7x}\)'}
    assert v==exp_[L]
    return simplify(7*x/(4-e)-w)==0
mc(18,t18,'substitute y back into w=7x/(4-y)')
short=90-78; assert 78>45
grid(19,[Rational(short,90)*360],'minor arc 12 of 90 feet')
slope=Rational(-10,4); g=lambda z:slope*z
grid(20,[g(2)-g(14)],'slope -10/4, g(2)-g(14)')
A_,B_,Cc=146,182,216
assert A_+B_>Cc
P0=Point(0,0);P1=Point(Cc,0);X=Rational(B_**2-A_**2+Cc**2,2*Cc);P2=Point(X,sqrt(B_**2-X**2))
M=[P0.midpoint(P1),P1.midpoint(P2),P2.midpoint(P0)]
grid(21+1,[nsimplify(simplify(sum(M[i].distance(M[(i+1)%3]) for i in range(3))))],'coordinates of triangle, perimeter of midpoint triangle')
def t21(L,v):
    s=v[2:-2].replace('{,}','')
    s2=re.sub(r'\)\s*\(',')*(',re.sub(r'(\d)(x|\()',r'\1*\2',s)).replace('^','**')
    e=sympify(s2,rational=True)
    R=-6*x**2+150*x+900
    zeros=[z for z in solve(R,x) if z>0]
    consts={abs(Rational(c)) for c in re.findall(r'\d+(?:\.\d+)?',s.replace('^2',''))}
    return expand(e-R)==0 and any(z in consts for z in zeros)
mc(21,t21,'equivalent to R and displays the positive zero (30) as a constant')
out.sort(key=lambda d:d['qid'])
print(json.dumps(out,indent=1))
