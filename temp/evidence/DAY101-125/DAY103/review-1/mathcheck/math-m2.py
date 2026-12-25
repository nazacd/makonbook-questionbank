import json
from fractions import Fraction as F
import sympy as sp

x,y,t,k,s,v,d,p = sp.symbols('x y t k s v d p', real=True)
out=[]
def mc(q, res, method):
    true=[c for c,r in res.items() if r]
    ans=true[0] if len(true)==1 else ('none' if not true else 'multiple')
    out.append({"qid":f"math-m2-{q:02d}","answer":ans,"choice_results":{c:bool(r) for c,r in res.items()},"method":method})
def gi(q, vals, method):
    vals=[str(a) for a in vals]
    ans=vals[0] if len(vals)==1 else ('none' if not vals else 'multiple')
    out.append({"qid":f"math-m2-{q:02d}","answer":ans,"choice_results":None,"all_answers":vals,"method":method})

# 1: model each statement as (time, distance) / rate claims, test against d(t)=300000t
dist=lambda t_: 300000*F(t_)
mc(1,{"A": dist(1)==36000,
      "B": dist(36000)==F('0.12'),
      "C": dist(F('0.12'))==36000,
      "D": False},  # claims a distance increment per kilometer; t is time, not distance
   "reasoned: input 0.12 is seconds, output 36000 is km; each claim tested against d(t)")
# 2
mc(2,{c:80*F(val)/100==28 for c,val in dict(A='65',B='52',C='35',D='22.4').items()},"80p/100=28 tested per choice")
# 3: x is Brazilian mass ($9 coefficient)
sol=sp.solve([x+y-60,9*x+14*y-640],[x,y])
q={"brazil_mass":sol[x],"ethiopia_mass":sol[y],"ethiopia_cost":14*sol[y],"brazil_cost":9*sol[x]}
mc(3,{"A":q["ethiopia_mass"]==40,"B":q["brazil_mass"]==40,"C":q["ethiopia_cost"]==40,"D":q["brazil_cost"]==40},"solve system; compare each described quantity with 40")
# 4
ch={"A":7*x+6,"B":7*x-6,"C":7*x-18,"D":49*x-6}
mc(4,{c:sp.expand((7*x+6)*e-(49*x**2-36))==0 for c,e in ch.items()},"expand product and compare")
# 5: values read from figure: marked points
pts={3:4,4:2,6:1}
mc(5,{c:pts[4]==val for c,val in dict(A=6,B=4,C=3,D=2).items()},"figure: marked point (4,2)")
# 6: figure line through (0,4),(2,0)
ch={"A":-2*x+4,"B":-x/2+4,"C":-2*x+2,"D":2*x+4}
mc(6,{c:e.subs(x,0)==4 and e.subs(x,2)==0 for c,e in ch.items()},"figure points (0,4),(2,0) substituted")
# 7
r=[a for a in sp.solve(sp.Eq(180/s-180/(s+15),1),s) if a>0]
gi(7,r,"180/s - 180/(s+15) = 1, positive root")
# 8
mc(8,{c:12*n+2*(2*12)==156 for c,n in dict(A=17,B=13,C=11,D=9).items()},"12n + two borders of 24 = 156")
# 9
ch={"A":2*x+5*y+7,"B":5*x+2*y-14,"C":5*x-2*y-26,"D":5*x-2*y-14}
def par(e):
    a,b=e.coeff(x),e.coeff(y); return a*(-2)-b*5==0
mc(9,{c:par(e) and e.subs({x:4,y:-3})==0 for c,e in ch.items()},"parallel to 5x-2y=9 and through (4,-3)")
# 10: LP in (tamp t, replace r): t,r>=0, t+r>=40, 3t+11r<=176; maximize 11r (check vertices)
rr=sp.symbols('rr')
cons=[(1,0,0),(0,1,0),(1,1,40),(3,11,176)]
verts=[]
for i in range(4):
    for j in range(i+1,4):
        a1,b1,c1=cons[i];a2,b2,c2=cons[j]
        det=a1*b2-a2*b1
        if det==0: continue
        T=F(c1*b2-c2*b1,det);R=F(a1*c2-a2*c1,det)
        if T>=0 and R>=0 and T+R>=40 and 3*T+11*R<=176: verts.append((T,R))
best=max(11*R for T,R in verts)
mc(10,{c:val==best for c,val in dict(A=77,B=56,C=33,D=7).items()},f"LP vertex maximum of replacement cost = {best}")
# 11
mc(11,{c:38+val==90 for c,val in dict(A=52,B=45,C=38,D=7).items()},"38 + tilt = 90")
# 12
mc(12,{c:F(val)==18*60 for c,val in dict(A='0.3',B='432',C='1080',D='1800').items()},"18*60")
# 13
b=sp.simplify(3*2**(3*(k+1)+2)/(3*2**(3*k+2)))
a=3*2**2
assert all(3*2**(3*n+2)==a*b**n for n in range(20))
gi(13,[a+b],"a = value at k=0, b = ratio of successive terms")
# 14
den=2*x**2-7*x-15
und=set(sp.solve(den,x))
ch={"A":{-5,sp.Rational(3,2)},"B":{sp.Rational(-3,2),5},"C":{sp.Rational(-3,2),4,5},"D":{4}}
mc(14,{c:und==set(map(sp.sympify,S)) for c,S in ch.items()},"zeros of denominator")
# 15
k1=sp.solve(sp.Rational(11,4)*p+k/2-sp.Rational(297,2),k)[0]
gi(15,[sp.simplify(k1-k1.subs(p,p+6))],"solve for k; difference when p increases by 6")
# 16
mc(16,{c:38-4<=val<=38+4 for c,val in dict(A=32,B=35,C=43,D=46).items()},"value within 38 +/- 4")
# 17
roots=[r_ for r_ in sp.solve(6*x+31-(x-4)**2,x) if r_-4>=0 and sp.sqrt(6*r_+31)==r_-4]
gi(17,[r_+(r_-4) for r_ in roots],"solve radical equation, reject extraneous root")
# 18
import math
sols=[]
# acute angles: 9/4 < x < 99/4; search on a fine rational grid
for i in range(1,100*30):
    X=F(i,100); A1=4*X-9; A2=3*X+8
    if 0<A1<90 and 0<A2<90 and abs(math.sin(math.radians(float(A1)))-math.cos(math.radians(float(A2))))<1e-12:
        sols.append(3*X+8)
mc(18,{c:sols==[val] for c,val in dict(A=13,B=17,C=43,D=47).items()},f"numeric search over acute range: {[str(a_) for a_ in sols]}")
# 19
vol=sp.pi*6**2*sp.Rational(3,5)*35
mc(19,{c:sp.simplify(vol-val*sp.pi)==0 for c,val in dict(A=756,B=1260,C=3024,D=5040).items()},"pi*6^2*(3/5*35)")
# 20
disc=sp.discriminant(x*(x+14)+(-6)*(-16)-d,x)
vals=[dv for dv in sp.solve(disc,d) if dv+74>0]
gi(20,vals,"substitute y=-6, zero discriminant, check positive radius^2")
# 21
data=[(0,1250),(1,1100),(2,968)]
mc(21,{"A":all(1250-150*n==V for n,V in data),
       "B":all(1250-141*n==V for n,V in data),
       "C":all(1250*F(12,100)**n==V for n,V in data),
       "D":all(1250*F(88,100)**n==V for n,V in data)},"each described model evaluated at all three rows")
# 22
so=sp.solve([d-(v+sp.Rational(5,2))*sp.Rational(4,3), d-(v-sp.Rational(5,2))*sp.Rational(7,4)],[d,v],dict=True)
gi(22,[S[d] for S in so if S[v]>sp.Rational(5,2)],"d=(v+2.5)(4/3)=(v-2.5)(7/4)")
print(json.dumps(out,indent=1))
