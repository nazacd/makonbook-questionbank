import json, statistics
from fractions import Fraction as F
from sympy import symbols, Rational as R, pi, solve, simplify, sqrt, Eq, Poly
x,v,t,y=symbols('x v t y')
out=[]
def mcq(n,res,method):
    ok=[k for k,b in res.items() if b]
    a=ok[0] if len(ok)==1 else ('none' if not ok else 'multiple')
    out.append({"qid":"math-m1-%02d"%n,"answer":a,"choice_results":{k:bool(b) for k,b in res.items()},"method":method})
def grid(n,sols,method):
    s=[str(q) for q in sols]
    out.append({"qid":"math-m1-%02d"%n,"answer":s[0] if len(s)==1 else ('none' if not s else 'multiple'),"choice_results":None,"all_answers":s,"method":method})
def test(ch,pred): return {k:pred(val) for k,val in ch.items()}
def ch(*a): return dict(zip("ABCD",a))

grid(1,solve(R(18,100)+R(27,100)+R(35,100)+x-1,x),"probabilities sum to 1")
# 2: figure: angle APC=47, DPB=71, straight angle
mcq(2,test(ch(133,109,62,59),lambda c:47+c+71==180),"angles on a straight line (figure labels)")
mcq(3,test(ch(F(2,5),F(3,5),F(2,3),F(3,2)),lambda c:all(F(3*k,2*k+3*k)==c for k in range(1,50))),"child/(adult+child)")
grid(4,solve(120-4*t-52,t),"120-4t=52")
# 5: figure: parabola vertex (4,9), floor crossings
a,h,k=4,4,9
a=solve(x*(1-4)**2+9,x)[0]
roots=sorted(solve(a*(x-4)**2+9,x))
assert roots==[1,7]
mcq(5,test(ch(3,6,7,9),lambda c:c==roots[1]-roots[0]),"graph roots 1 and 7, width = difference")
grid(6,solve(x-x/4-36,x),"x - x/4 = 36")
grid(7,[(8*0-5)+12],"f(0)+12")
d=statistics.median([15,11,2,18,21])-statistics.median([14,3,9,20,6])
mcq(8,test(ch(2,3,6,7),lambda c:c==d),"difference of medians")
Z=set(solve(4*x*(x-6),x))
mcq(9,test(ch({-6,0},{0,6},{4,6},{-6,4}),lambda s:s==Z),"zeros of 4x(x-6)")
rem=7*x+20-4*(x+3)
mcq(10,test(ch(3*x+8,3*x+17,3*x+32,6*x+17),lambda e:simplify(e-rem)==0),"7x+20-4(x+3)")
grid(11,[4**2-3*4+11],"shifted function at x=4")
mcq(12,test(ch(5,8,15,43),lambda c:F(c+14,3)==19),"substitute")
hs=lambda s:2+6*s-5*s*s
down=[r for r in solve(2+6*t-5*t**2-3,t) if (6-10*t).subs(t,r)<0]
assert len(down)==1
mcq(13,test(ch(R(1,5),R(3,5),R(1),R(6,5)),lambda c:c==down[0]),"h(t)=3 with h'(t)<0")
# 14: figure intercepts
def line_from(p,q):
    A=q[1]-p[1];B=p[0]-q[0];return (A,B,A*p[0]+B*p[1])
def same(e,l):
    return e[0]*l[1]==e[1]*l[0] and e[0]*l[2]==e[2]*l[0] and e[1]*l[2]==e[2]*l[1]
lk=line_from((-2,0),(0,3)); ln=line_from((4,0),(0,-6))
pairs=ch([(3,-2,-6),(6,-4,24)],[(3,-2,-6),(6,-4,-12)],[(3,2,6),(6,4,-24)],[(3,-2,-6),(6,-4,12)])
mcq(14,test(pairs,lambda p:(same(p[0],lk) and same(p[1],ln)) or (same(p[0],ln) and same(p[1],lk))),"line equations from figure intercepts")
m=next(n for n in range(0,1000) if 42+8*n>=150)
mcq(15,test(ch(14,13,6,5),lambda c:c==m),"smallest n with 42+8n>=150")
area=(1/R(125,100))*R(95,100)
grid(16,[(1-area)*100],"length factor 1/1.25, width 0.95")
# 17: right trapezoid coordinates
P,Q,S,Rr=(0,21),(31,21),(0,0),(11,0)
dist=lambda a,b:sqrt((a[0]-b[0])**2+(a[1]-b[1])**2)
per=dist(P,Q)+dist(Q,Rr)+dist(Rr,S)+dist(S,P)
mcq(17,test(ch(63,83,84,92),lambda c:simplify(per-c)==0),"right trapezoid perimeter")
grid(18,solve(12*x+17-71,x),"12x+17=71")
S19=set(solve(3*x**2-21*x,x))
mcq(19,test(ch({7},{147},{-7,7},{0,7}),lambda s:s==S19),"solve 3x^2=21x")
r=R(20)/R(16,10); A=R(1,2)*r**2*R(16,10)
mcq(20,test(ch(32,125,250,R(15625,100)*pi),lambda c:simplify(A-c)==0),"r=s/theta, area=r^2 theta/2")
V=(10*4+pi*5**2/2)*120
mcq(21,test(ch(1500*pi,4800+600*pi,4800+1500*pi,4800+3000*pi),lambda c:simplify(V-c)==0),"(rectangle+semicircle)*length")
# 22: compare each equation with total time 36/v+36/(v-6)=5 over its admissible solutions
true=set(s for s in solve(36/v+36/(v-6)-5,v) if s>6)
eqs=ch(36/v+36/(v-6)-5,36/v+36/(v+6)-5,72/(v+(v-6))-5,36*(v+(v-6))-5)
mcq(22,test(eqs,lambda e:set(s for s in solve(e,v) if s>6)==true),"time = distance/speed for each leg")
print(json.dumps(out,indent=1))
