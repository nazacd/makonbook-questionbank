import json, itertools, random
from fractions import Fraction as F
from sympy import symbols, sqrt, Rational as R, solve, limit, oo, simplify, Eq, expand
out=[]
def mcq(q, res, method):
    t=[k for k,v in res.items() if v]
    a=t[0] if len(t)==1 else ("none" if not t else "multiple")
    out.append({"qid":"math-m1-%02d"%q,"answer":a,"choice_results":{k:bool(v) for k,v in res.items()},"method":method})
def grid(q, sols, method):
    s=[str(v) for v in sols]
    a=s[0] if len(s)==1 else ("none" if not s else "multiple")
    out.append({"qid":"math-m1-%02d"%q,"answer":a,"choice_results":None,"all_answers":s,"method":method})
x,y,p,q,w,k,d,L,v,n,m,t,r=symbols('x y p q w k d L v n m t r')

# 1
f=R(7,1)/(x+9)-4
def vasym(var,val):
    if var!='x': return False
    return limit(f,x,val,'+') in (oo,-oo)
mcq(1,{"A":vasym('y',-9),"B":vasym('x',-9),"C":vasym('y',-4),"D":vasym('x',9)},"x-line is vertical asymptote iff one-sided limit is infinite")
# 2 midsegment with coordinates, several triangles with BC=37
vals=set()
for ax,ay in [(0,5),(11,7),(-4,30)]:
    A,B,C=(F(ax),F(ay)),(F(0),F(0)),(F(37),F(0))
    D=tuple((a+b)/2 for a,b in zip(A,B)); E=tuple((a+c)/2 for a,c in zip(A,C))
    d2=sum((a-b)**2 for a,b in zip(D,E)); vals.add(d2)
mcq(2,{k_:vals=={F(c)**2} for k_,c in zip("ABCD",["18.5","37","55.5","74"])},"coordinate midpoints, DE^2")
# 3
grid(3,[s-28 for s in solve(Eq(p*4,11*28),p)],"p/28=11/4")
# 4
e=8*(p-2*q)-3*(2*q-p)
mcq(4,{c:expand(e-val*(p-2*q))==0 for c,val in zip("ABCD",[-24,5,11,24])},"identity test")
# 5 line read from figure: (0,26),(13,0)
line=lambda X: 26+F(0-26,13)*X
mcq(5,{c:line(val)==10 for c,val in zip("ABCD",[5,6,7,8])},"best-fit line through (0,26),(13,0) read from figure")
# 6
grid(6,solve(Eq(9*w-w+4*w,30),w),"linear solve")
# 7
rate=F(45,1000)
ks={rate*60*mm/mm for mm in range(1,20)}
grid(7,sorted(ks),"liters per minute = 0.045*60 (exact fraction; 27/10 = 2.7)")
# 8
eqs=[x**2+3*x+28,x**2+3*x-28,x**2-3*x-28,x**2-11*x+28]
mcq(8,{c:eq.subs(x,-4)==0 for c,eq in zip("ABCD",eqs)},"substitute x=-4")
# 9
new=(F('24.5')*8-F('29.7')+F('23.3'))/8
mcq(9,{c:new==F(val) for c,val in zip("ABCD",["18.1","23.7","23.9","25.3"])},"corrected sum / 8")
# 10
best=max(c for c in range(0,1000) if 132+84*c<=2100)
mcq(10,{c:val==best for c,val in zip("ABCD",[9,22,23,24])},"exhaustive max car count")
# 11
true=solve([x+y-260, R(15,1000)*x+R(8,100)*y-R(4,100)*260],[x,y],dict=True)[0]
systems={"A":[x+y-260,R(15,1000)*x+R(8,100)*y-R(104,10)],"B":[x+y-260,R(15,1000)*x+R(8,100)*y-R(4,100)],
"C":[x+y-260,R(8,100)*x+R(15,1000)*y-R(104,10)],"D":[x+y-260,R(15,10)*x+8*y-R(104,10)]}
mcq(11,{c:solve(s,[x,y],dict=True)==[true] for c,s in systems.items()},"compare solution sets to salt-balance model")
# 12
grid(12,solve(Eq(137+98+x,360),x),"angles around a point sum to 360 (labels from figure)")
# 13
rt=solve(Eq(135+r*3,249),r)[0]
grid(13,solve(Eq(135+rt*(t-2),325),t),"rate from 5 h bill, then solve 325")
# 14
I=lambda s: 100/s**2
ratio=simplify(I(2*d)/I(d))
mcq(14,{c:ratio==val for c,val in zip("ABCD",[R(1,4),R(1,2),2,4])},"I(2d)/I(d)")
# 15
grid(15,solve(Eq(97-R(11,2)*t,64-R(5,2)*t),t),"equate linear depths")
# 16
fr=v/(2*(L/3))
mcq(16,{c:simplify(fr-val)==0 for c,val in zip("ABCD",[v/(6*L),2*v/(3*L),9*v/(2*L),3*v/(2*L)])},"substitute L/3")
# 17
ps=[s for s in solve(Eq((1+p/100)*(1-p/100),R(91,100)),p) if s>0]
assert len(ps)==1
g=((1+ps[0]/100)**2-1)*100
mcq(17,{c:g==val for c,val in zip("ABCD",[69,60,30,18])},"solve p>0 then compound twice")
# 18
pts=[(9,0),(0,40),(-9,0),(0,-40)]
per=sum(sqrt((pts[i][0]-pts[(i+1)%4][0])**2+(pts[i][1]-pts[(i+1)%4][1])**2) for i in range(4))
mcq(18,{c:per==val for c,val in zip("ABCD",[720,328,196,164])},"rhombus with perpendicular bisecting diagonals")
# 19
# s maps area (sq in) to side length (in); each statement: (input quantity, input, output quantity, output)
st={"A":("side",576,"area",24),"B":("area",576,"side",24),"C":("area",576,"perimeter",24),"D":("perimeter",576,"side",24)}
assert sqrt(576)==24
mcq(19,{c:s==("area",576,"side",24) for c,s in st.items()},"reasoned: input of s is area, output is side length")
# 20
tab={"A":[2,6,18,54],"B":[1,4,9,16],"C":[4,11,18,25],"D":[5,6,8,11]}
mcq(20,{c:len({b-a for a,b in zip(u,u[1:])})==1 for c,u in tab.items()},"constant first differences")
# 21 vertex position and base position arbitrary
areas=set()
for bx,ax in itertools.product([0,1,3,6],[0,4,11,15]):
    P=[(bx,0),(bx+9,0),(ax,12)]
    tri=F(abs(sum(P[i][0]*P[(i+1)%3][1]-P[(i+1)%3][0]*P[i][1] for i in range(3))),2)
    areas.add(15*12-tri)
mcq(21,{c:areas=={val} for c,val in zip("ABCD",[153,126,90,72])},"rectangle minus triangle by shoelace, any positions")
# 22
mcq(22,{c:25000*(1+F(val)/100)**2==33640 for c,val in zip("ABCD",["116","34.56","17.28","16"])},"test compound growth for each percentage")
print(json.dumps(out,indent=1))
