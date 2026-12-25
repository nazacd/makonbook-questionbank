import json
from fractions import Fraction as F
from sympy import symbols, Rational as R, sqrt, cbrt, expand, solve, tan, pi, simplify, Eq, discriminant, Integer, nsimplify
x,g,d,n,b=symbols('x g d n b',real=True)
out=[]
def mcq(i,res,method):
    t=[k for k,v in res.items() if v]
    out.append(dict(qid=f"math-m1-{i:02d}",answer=t[0] if len(t)==1 else ("none" if not t else "multiple"),choice_results={k:bool(v) for k,v in res.items()},method=method))
def grid(i,vals,method):
    s=[str(v) for v in vals]
    out.append(dict(qid=f"math-m1-{i:02d}",answer=s[0] if len(s)==1 else ("none" if not s else "multiple"),choice_results=None,all_answers=s,method=method))
def ch(*v): return dict(zip("ABCD",v))

mcq(1,{k:v+52==180 for k,v in ch(128,76,52,38).items()},"angles on a straight line sum to 180")
mcq(2,{k:expand(v-(11*x+3)*(11*x-3))==0 for k,v in ch(11*x**2-9,121*x**2+9,121*x**2-66*x-9,121*x**2-9).items()},"symbolic product length*width")
grid(3,solve(Eq(R(1,2)*14*b,84),b),"solve (1/2)*14*h=84")
f=lambda t:9-2*t
mcq(4,{k:all(f(t+4)-f(t)==v for t in range(-20,21)) for k,v in ch(-2,-8,1,8).items()},"f(x+4)-f(x) over many x")
mcq(5,{k:F(v,220)==F(3,2) for k,v in ch(330,440,550,660).items()},"ratio higher/lower = 3/2")
grid(6,[cbrt(Integer(64))+5],"real cube root of 64 plus 5")
# bill 46 = 18 + 4g
true_g=solve(Eq(18+4*g,46),g)
def same(lhs): 
    # equation must be equivalent to the bill model for every bill structure
    return expand(lhs-46-(18+4*g-46))==0
mcq(7,ch(*[same(e) for e in (18*g+4,22*g,4*g-18,4*g+18)]),"equation equivalent to fee 18 + 4g = 46")
mcq(8,ch(False,True,False,False),"reasoned: 1.2 is initial depth, 0.4 is coefficient of h (rate per hour), 3.6 is depth at h, 0.4h is total increase")
ages=[7,3,12,9,5,15,8]
mcq(9,{k:v==max(ages)-min(ages) for k,v in ch(12,9,8,1).items()},"max minus min")
tab=[(2,4),(4,16),(6,36)]
slopes={F(tab[i+1][1]-tab[i][1],tab[i+1][0]-tab[i][0]) for i in range(2)}
is_lin=len(slopes)==1
second=(36-16)-(16-4)
ratios={F(16,4),F(36,16)}
kind={"Linear":is_lin,"Quadratic":second!=0 and not is_lin,"Exponential":len(ratios)==1}
fits=lambda fn:all(fn(s)==a for s,a in tab)
mcq(10,ch(kind["Linear"] and fits(lambda s:2*s),kind["Linear"] and fits(lambda s:6*s-8),kind["Quadratic"] and fits(lambda s:s*s),kind["Exponential"] and fits(lambda s:2**s)),"test type and each equation on all table rows")
grid(11,[v for v in solve(Eq(14+2*d,35-R(3,2)*d),d) if 0<=v<=7],"equate levels, 0<=d<=7")
def nointer(k): return discriminant(k*x**2-12*x+k+5,x)<0
least=next(k for k in range(1,1000) if nointer(k))
mcq(12,{k:v==least for k,v in ch(4,5,7,8).items()},"least positive integer k with negative discriminant")
sl=F(5-(-1),4-(-4))
mcq(13,{k:v==sl for k,v in ch(F(-3,4),F(3,4),F(4,3),F(2)).items()},"slope through (-4,-1),(4,5) read from figure")
# vertex form maximum
crit=solve((47-3*(x-8)**2).diff(x),x)
grid(14,[(47-3*(x-8)**2).subs(x,c) for c in crit],"value at vertex of downward parabola")
y=symbols('y',real=True)
r2=(3+4)**2+(7-3)**2
circ=(x+4)**2+(y-3)**2-r2
mcq(15,{k:expand(l-r-circ)==0 for k,(l,r) in ch(((x-4)**2+(y+3)**2,65),((x-3)**2+(y-7)**2,65),((x+4)**2+(y-3)**2,121),((x+4)**2+(y-3)**2,65)).items()},"circle centered (-4,3) through (3,7)")
grid(16,[m for m in range(1,46) if m*(36-F(2,5)*m)==720],"exhaustive search n in 1..45")
dist=simplify(18/tan(pi/6)-18/tan(pi/4))
mcq(17,{k:simplify(v-dist)==0 for k,v in ch(18-6*sqrt(3),6*sqrt(3),18*sqrt(3)-18,18*sqrt(3)).items()},"difference of horizontal distances 18/tan30-18/tan45")
grid(18,[8+(-3)],"intercepts (8,0),(0,-3) read from figure")
# f = A*B^x + C from figure
C=2; A=5-C; B=F(11-C,A); assert A/B+C==3
asym=C-6; yi=A+C-6
mcq(19,{k:(a==asym and c==yi) for k,(a,c) in ch((-4,5),(2,-1),(-4,-1),(8,11)).items()},"f=3*3^x+2 from figure, shifted down 6")
orig=F(78)/(1-F(35,100))
mcq(20,{k:F(v)==orig*F(135,100) for k,v in ch("105.3","113","120","162").items()},"original=78/0.65, times 1.35")
sols=[(t,34-t) for t in range(35) if 2*t+3*(34-t)==81]
diff=[2*a-3*c for a,c in sols]; assert len(diff)==1
mcq(21,{k:v==diff[0] for k,v in ch(3,8,39,42).items()},"exhaustive search over number of 2-point shots")
mcq(22,{k:2*((11+2*w)+(14+2*w))==74 for k,w in ch(F("12.25"),F(6),F(3),F("1.5")).items()},"perimeter of outer rectangle = 74")
print(json.dumps(out,indent=1))
