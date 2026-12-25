import json
from fractions import Fraction as F
from sympy import symbols, sqrt, Rational as R, solve, simplify, expand, real_roots, prod, atan, S
x,r,t,k=symbols('x r t k')
out=[]
def mc(q,res,method):
    tr=[c for c,v in res.items() if v]
    ans=tr[0] if len(tr)==1 else ('none' if not tr else 'multiple')
    out.append({"qid":"math-m2-%02d"%q,"answer":ans,"choice_results":{c:bool(v) for c,v in res.items()},"method":method})
def gi(q,vals,method):
    vals=[str(v) for v in vals]
    out.append({"qid":"math-m2-%02d"%q,"answer":vals[0] if len(vals)==1 else ('none' if not vals else 'multiple'),"choice_results":None,"all_answers":vals,"method":method})

# 1: graph read: segment (0,90)-(15,0), thousands of dollars
money=lambda w: F(90)+F(0-90,15)*w
y0=money(0)*1000; rate=(money(0)-money(1))*1000; zero=15
mc(1,{"A":rate==90000,"B":y0==90000,"C":zero==90,"D":money(zero)*1000==90000},"reasoned: y-intercept is value at week 0, read from graph")
# 2
area=(x+7)**2-(x-7)**2
mc(2,{c:expand(area-v)==0 for c,v in {"A":S(0),"B":S(98),"C":14*x,"D":28*x}.items()},"difference of squares, symbolic identity")
# 3: rectangle 11x8 minus 5x3 corner, counted on unit cells
cells=sum(1 for i in range(11) for j in range(8) if not (i>=11-5 and j>=8-3))
mc(3,{c:cells==v for c,v in {"A":15,"B":48,"C":73,"D":88}.items()},"count unit cells of 11x8 minus 5x3 notch")
# 4
mc(4,{c:F(4,5)*v==60 for c,v in {"A":48,"B":75,"C":240,"D":300}.items()},"substitute into (4/5)n=60")
# 5
mc(5,{c:expand(r*v-(r**2+12*r))==0 for c,v in {"A":12*r,"B":r**2+12,"C":r+12,"D":r+12*r}.items()},"rows times seats per row equals total identically")
# 6: line through (0,1),(2,3)
m=F(3-1,2-0); f=lambda v:m*v+1
gi(6,[F(v,4) for v in range(-400,401) if f(F(v,4))==5],"line from graph, search f(x)=5")
# 7
diff=lambda v:5*F(4)**(v+2)-5*F(4)**v
mc(7,{c:all(diff(v)==a*F(4)**v for v in range(-5,6)) for c,a in {"A":75,"B":80,"C":85,"D":395}.items()},"test identity at many x")
# 8
mc(8,{c:any(True for d in [F(4320,240)-w] if d+w==F(4320,240) and d-w==F(2880,240)) for c,w in {"A":3,"B":6,"C":12,"D":15}.items()},"d+w=18 and d-w=12")
# 9
ok=lambda v:(F(5,100)*24+F(30,100)*v)/(24+v)>=F(15,100)
cands=[F(i,100) for i in range(0,10001)]
gi(9,[min(v for v in cands if ok(v))],"least x on 0.01 grid meeting the inequality (monotone)")
# 10
res={"A":False,"B":False,"C":True,"D":False}
mc(10,res,"reasoned: 0.7 kg per pillar candle times p candles is total pillar wax; 0.7 alone is per candle, p is count, 42 is both types")
# 11
mc(11,{c:(lambda T: (21-T)*6==T)(F(v)) for c,v in {"A":"3","B":"3.5","C":"17.5","D":"18"}.items()},"tail=6*body, body+tail=21")
# 12
mc(12,{c:F(v)*1000==F("0.35")/100*1000 for c,v in {"A":"0.000035","B":"0.00035","C":"0.0035","D":"0.35"}.items()},"k=0.35/100")
# 13
mc(13,{c:(3*v+2)/1==F(31,5) for c,v in {"A":F(5,7),"B":F(7,5),"C":F(31,15),"D":F(21,5)}.items()},"set y=1, x=v")
# 14
ratio=simplify(sqrt(R(81,2))/sqrt(R(9,2)))
mc(14,{c:ratio==v for c,v in {"A":S(3),"B":R(9,2),"C":S(9),"D":S(36)}.items()},"sqrt(40.5/4.5)")
# 15
w=symbols('w')
sols=[100-2*v for v in solve(w*(100-2*w)-1200,w) if v>0 and 100-2*v>=2*v]
gi(15,sols,"w(100-2w)=1200 with canal side >= 2w")
# 16
gi(16,[F(26)+F(3,2)],"reasoned: estimate plus margin of error")
# 17
s=symbols('s',positive=True)
vals=[]
for sv in solve((20*s)**2+(21*s)**2-87**2,s): vals.append(41*sv+87 + 0)
gi(17,vals,"legs 20s (opp J), 21s, hypotenuse 87")
# 18
fv={-2:4,0:-1,3:-6,5:2}; gv={-2:-3,0:7,3:0,5:8}
h=fv[-2]*gv[-2]+fv[3]*gv[3]
mc(18,{c:h==v for c,v in {"A":-18,"B":-12,"C":-5,"D":6}.items()},"table values")
# 19
mc(19,{c:(v-15>=0 and sqrt(v-15)==5) for c,v in {"A":10,"B":20,"C":25,"D":40}.items()},"substitute")
# 20
a,b=symbols('a b',positive=True)
s0=solve([a+b-360,b/a-R(120,24)],[a,b],dict=True)[0]
nb=s0[a]*R(168,24)
mc(20,{c:nb==v for c,v in {"A":504,"B":480,"C":432,"D":420}.items()},"similar triangles; P-to-negative %s fixed; new P-to-paper"%s0[a])
# 21
pts=[(1,-2),(9,4),(-11,14)]
ch={"A":(-1,9,125),"B":(1,-9,125),"C":(-5,6,100),"D":(-1,9,500)}
mc(21,{c:all((px-h_)**2+(py-k_)**2==rr for px,py in pts) for c,(h_,k_,rr) in ch.items()},"substitute all three points")
# 22
roots=list(set(real_roots((x**2-7)**2+(x**2-7)-90)))
gi(22,[simplify(prod(roots))],"product of distinct real roots %s"%roots)
print(json.dumps(out,indent=1))
