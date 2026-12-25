import json, itertools
from fractions import Fraction as F
from sympy import symbols, Rational as R, sqrt, pi, solve, simplify, expand, cos, sin, rad, Eq
out=[]
def mc(n,res,method):
    t=[k for k,v in res.items() if v]
    out.append(dict(qid=f"math-m2-{n:02d}",answer=t[0] if len(t)==1 else ("none" if not t else "multiple"),choice_results={k:bool(v) for k,v in res.items()},method=method))
def gi(n,vals,method):
    vals=[str(v) for v in vals]
    out.append(dict(qid=f"math-m2-{n:02d}",answer=vals[0] if len(vals)==1 else ("none" if not vals else "multiple"),choice_results=None,all_answers=vals,method=method))
x,y,z,n,w,c,t,u,v,d,k,a,h=symbols('x y z n w c t u v d k a h')
pos=symbols('u v w',positive=True); U,V,W=pos
# 1: time = w / (u/v)
ch={'A':V*W/U,'B':U*W/V,'C':W/(U*V),'D':U*V*W}
mc(1,{key:simplify(e-W/(U/V))==0 for key,e in ch.items()},"time = w divided by rate u/v")
# 2: line read from figure: intercept (0,1), grid point (2,4)
m=F(4-1,2-0); on=lambda p:p[1]==m*p[0]+1
assert all(on(p) for p in [(-2,-2),(4,7),(6,10)])
ch={'A':[(1,0),(4,2),(7,4)],'B':[(0,1),(2,4),(4,7)],'C':[(0,1),(2,3),(4,5)],'D':[(0,1),(3,3),(6,5)]}
mc(2,{key:all(map(on,p)) for key,p in ch.items()},"line y=3x/2+1 from figure; all three points tested")
# 3
sols=[i for i in range(-1000,1000) if sum(range(i,i+4))==74]
ch={'A':lambda i:4*i+4==74,'B':lambda i:4*i+6==74,'C':lambda i:4*i+10==74,'D':lambda i:i+6==74}
mc(3,{key:[i for i in range(-1000,1000) if f(i)]==sols for key,f in ch.items()},f"equation solution set must equal least integers {sols}")
# 4
p=expand((x+8)**2-x**2-16*x-k); gi(4,solve(p,k),"expand identity")
# 5
ch={'A':2*x-6,'B':6-2*x,'C':2*x-12,'D':2*x+6}
mc(5,{key:expand(e-(2*x-6))==0 for key,e in ch.items()},"6 less than twice x")
# 6
ch={'A':R(-15,2),'B':-3,'C':-2,'D':3}
mc(6,{key:(val+2)!=0 and R(5*val-15)/(val+2)==0 for key,val in ch.items()},"substitute each input")
# 7
xs=[i for i in range(-100,101) if i*i==36 and i<0]
mc(7,{key:[i+10 for i in xs]==[val] for key,val in dict(A=46,B=16,C=4,D=-26).items()},"x=-6")
# 8
used=2*w/10+c/10-14
ch={'A':R(1,10)*w+R(1,10)*c-14,'B':R(1,10)*w+R(1,5)*c-14,'C':R(1,5)*w+R(1,10)*c-14,'D':20*w+10*c-14}
mc(8,{key:simplify(e-used)==0 for key,e in ch.items()},"liters = area*coats/10")
# 9
rad_=R(75-3)/(2*pi)
ch={'A':72/pi,'B':39/pi,'C':75/(2*pi),'D':36/pi}
mc(9,{key:simplify(2*pi*e-72)==0 for key,e in ch.items()},"circumference = 75-3")
# 10
gi(10,[max(i for i in range(100) if 64*i<=500)],"largest i with 64i<=500")
# 11
s=[(a_,b) for a_ in range(30) for b in range(30) if 4*a_+10*b==82 and 4*b+10*a_==100]
mc(11,{key:[a_+b for a_,b in s]==[val] for key,val in dict(A=13,B=8,C=5,D=3).items()},f"pack solutions (small,large)={s}")
# 12
zs=solve((2*26+z)/3-19,z)
mc(12,{key:zs==[val] for key,val in dict(A=-7,B=5,C=12,D=R(45,2)).items()},"z = 3*19 - 2*26")
# 13
P=10*sqrt(16)-16; M=10*sqrt(81)-81
mc(13,{'A':P==M,'B':M-P==50,'C':P-M==15,'D':P-M==24},f"points added Priya {P}, Marcus {M}")
# 14: balance B0 - k*p
B,pm=symbols('B pm')
sol=solve(B-8*pm-R(3,4)*(B-4*pm),B)[0]
rem=simplify((sol-8*pm)/pm)
mc(14,{key:rem==val for key,val in dict(A=12,B=16,C=20,D=24).items()},f"B={sol}; remaining payments {rem}")
# 15
gi(15,[F(10*10)*F(3,2)/5],"displaced volume / 5")
# 16
p_=[2,4,7,11]; df=[p_[i+1]-p_[i] for i in range(3)]; assert df==[2,3,4]
p5=p_[-1]+df[-1]+1
mc(16,{key:p5==val for key,val in dict(A=12,B=14,C=15,D=16).items()},"differences increase by 1")
# 17: A(0,36) B(L,36) C(L,0) E(L/2,0), symbolic L
L=symbols('L',positive=True); s_,r_=symbols('s r')
sol=solve([s_*L-(L-r_*L/2), 36-36*s_-(36-36*r_)],[s_,r_],dict=True)[0]
Fy=36-36*sol[s_]
gi(17,[36-Fy],"intersect AC and BE with symbolic width; distance to AB")
# 18
avg=2*d/(d/U+d/V)
ch={'A':(U+V)/2,'B':U*V/(U+V),'C':(U+V)/(2*U*V),'D':2*U*V/(U+V)}
mc(18,{key:simplify(e-avg)==0 for key,e in ch.items()},"simplify")
# 19
mc(19,{key:val**3+216==0 for key,val in dict(A=-72,B=-6,C=6,D=72).items()},"substitute")
# 20: a|4-h|=15 and a|10-h|=15
H=symbols('H',real=True)
vals=set()
for s1,s2 in itertools.product([1,-1],repeat=2):
    for so in solve([a*s1*(4-H)-15,a*s2*(10-H)-15],[a,H],dict=True):
        if so[H].is_real and s1*(4-so[H])>=0 and s2*(10-so[H])>=0:
            vals.add(so[a]*abs(-2-so[H])-4)
gi(20,sorted(vals),"solve a|4-h|=15=a|10-h|, evaluate g(-2)")
# 21
r=[s for s in solve(R(5,100)*t**2+R(15,100)*t+20-R(265,10),t) if 0<=s<=15]
gi(21,r,"P=26.5 (thousands), root in [0,15]")
# 22: bearings N30E then S60E
ax,ay=500*sin(rad(30)),500*cos(rad(30))
bx,by=ax+1200*sin(rad(60)),ay-1200*cos(rad(60))
dist=sqrt(expand(bx**2+by**2))
ch={'A':700,'B':100*sqrt(109),'C':1300,'D':1700}
mc(22,{key:simplify(dist**2-val**2)==0 for key,val in ch.items()},f"coordinates; SB={simplify(dist)}")
print(json.dumps(out,indent=1,default=str))
