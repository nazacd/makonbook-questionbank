import json
from fractions import Fraction as F
from sympy import symbols, sqrt, solve, Rational as R, pi, tan, simplify, Eq, S, solveset, expand
x,y,t,c,k,a,w,n=symbols('x y t c k a w n',real=True)
out=[]
def mcq(i,res,method):
    tr=[l for l,v in res.items() if v]
    out.append(dict(qid="math-m2-%02d"%i,answer=tr[0] if len(tr)==1 else ("multiple" if tr else "none"),choice_results=res,method=method))
def grid(i,vals,method):
    vals=[str(v) for v in vals]
    out.append(dict(qid="math-m2-%02d"%i,answer=vals[0] if len(vals)==1 else ("multiple" if vals else "none"),choice_results=None,all_answers=vals,method=method))

ch={'A':R(2,3),'B':R(3,2),'C':3,'D':6}
mcq(1,{l:all((m*(v+2)+12)-(m*v+12)==3 for v in range(-10,11)) and m*0+12==12 for l,m in ch.items()},"test y-intercept and increase per 2 units")
ch={'A':(5,11),'B':(7,8),'C':(4,13),'D':(9,6)}
mcq(2,{l:24*s+15*r>=300 for l,(s,r) in ch.items()},"24s+15r>=300")
ch={'A':F(82),'B':F(125,2),'C':F(51),'D':F(456,10)}
mcq(3,{l:v*(1-F(70,100))==30*(1-F(18,100)) for l,v in ch.items()},"conserve non-water mass")
ks=solve(Eq(k-3*2,(2-6)**2),k); assert len(ks)==1
K=ks[0]
# all real solutions of the unsquared equation, filtered from the squared one
real=sorted(r for r in solve(K-3*x-(x-6)**2,x) if K-3*r>=0 and sqrt(K-3*r)==r-6)
mcq(4,{l:real==s for l,s in {'A':[2],'B':[7],'C':[2,7],'D':[]}.items()},"k=%s, check extraneous roots; real solutions %s"%(K,real))
ch={'A':(3,-8,16),'B':(-6,2,36),'C':(-5,4,20),'D':(7,-1,50)}
mcq(5,{l:len([r for r in solve((0-h)**2+(y-q)**2-r2,y) if r.is_real])==0 for l,(h,q,r2) in ch.items()},"no real y at x=0")
f=lambda v:R(18*v-42,6)
mcq(6,{l:all(f(v+1)-f(v)==d for v in range(-10,11)) for l,d in {'A':18,'B':7,'C':3,'D':R(1,3)}.items()},"difference f(x+1)-f(x)")
grid(7,[F(36)*F(2*60+15,60)],"36 per hour times 135/60")
mcq(8,{l:abs(v-9)==14 for l,v in {'A':-5,'B':-9,'C':-14,'D':-23}.items()},"|x-9|=14")
area=sum(10*10 for face in range(6))
mcq(9,{l:v==area for l,v in {'A':1000,'B':600,'C':400,'D':100}.items()},"six faces of area 100")
lo,hi=56-5,56+5
mcq(10,{'A':lo>50 and hi==61,'B':False,'C':False,'D':False},"reasoned: interval 51-61 lies above 50; a sample does not give an exact value (B), MOE size vs 50 is irrelevant (C), estimates with MOE can support claims (D)")
mcq(11,{l:R(p,2)+R(q,3)==5 and R(p,4)-R(q,3)==1 for l,(p,q) in {'A':(3,8),'B':(4,0),'C':(6,6),'D':(8,3)}.items()},"substitute pairs")
A,B,C=symbols('A B C')
data=[(10,30),(26,46),(42,46),(58,30)]
s=solve([A*u*u+B*u+C-v for u,v in data[:3]],[A,B,C]); assert s[A]<0 and all(s[A]*u*u+s[B]*u+s[C]==v for u,v in data)
vt=-s[B]/(2*s[A])
mcq(12,{l:v==vt for l,v in {'A':34,'B':42,'C':58,'D':68}.items()},"fit quadratic, vertex t=%s"%vt)
mcq(13,{l:30-2*v>0 and 22-2*v>0 and (30-2*v)*(22-2*v)==384 for l,v in {'A':23,'B':16,'C':6,'D':3}.items()},"(30-2w)(22-2w)=384 with positive sides")
water=F(81); hits=[]
for wk in range(1,200):
    water-=water/3
    if 81-water==65: hits.append(wk)
grid(14,hits,"simulate weekly loss of one-third")
s=solve([7*(-2)-2*c-k,7*4-2*4*c-k],[c,k],dict=True)
grid(15,[d[c] for d in s],"substitute both points")
s=solve([4*x*x-9*y*y-91,2*x+3*y-13],[x,y],dict=True)
grid(16,sorted(set(10*d[x]-15*d[y] for d in s)),"solve system")
# figure: walls 7, width 24, base angles 30 (left) and 60 (right)
px=symbols('px')
s=solve([y-px*tan(pi/6),y-(24-px)*tan(pi/3)],[px,y],dict=True)[0]
H=7+s[y]; assert s[px]>12
mcq(17,{l:simplify(v-H)==0 for l,v in {'A':6*sqrt(3),'B':7+4*sqrt(3),'C':7+6*sqrt(3),'D':7+12*sqrt(3)}.items()},"intersect roof lines, add wall height: %s"%simplify(H))
mcq(18,{l:F(20,8)==F(35)/v for l,v in {'A':F(175,2),'B':F(47),'C':F(23),'D':F(14)}.items()},"AB/DE=BC/EF (figure values)")
def same(e):
    a1,b1,c1=4,-6,10; a2,b2,c2=e
    return a1*b2==a2*b1 and a1*c2==a2*c1 and b1*c2==b2*c1
mcq(19,{l:same(e) for l,e in {'A':(8,-12,10),'B':(-6,9,-15),'C':(-6,9,15),'D':(6,9,15)}.items()},"coefficient proportionality")
p=lambda v:v+4; q=lambda v:v*v
grid(20,solve(q(p(a))-p(q(a))-52,a),"solve q(p(a))-p(q(a))=52")
r=solve(18-x*x/32-10,x)
grid(21,[max(r)-min(r)],"distance between roots of height=10")
def area_n(m): return 8*(F(13,10)**m)**2
mcq(22,{l:all(8*F(b)**m==area_n(m) for m in range(0,8)) for l,b in {'A':'1.3','B':'1.6','C':'1.69','D':'2.6'}.items()},"length factor 1.3, area factor squared per copy")
print(json.dumps(out,indent=1))
