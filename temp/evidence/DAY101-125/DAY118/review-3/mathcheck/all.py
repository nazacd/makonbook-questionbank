import json
from sympy import *
def mcq(q,res,m):
    t=[k for k,v in res.items() if v]
    return {"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":m}
out=[]
# figure: order P,Q,R,S; ticks give PQ=QR; RS=17; PR=46
p,q,r,s=symbols('p q r s')
sol=solve([p,(q-p)-(r-q),r-p-46,s-r-17],[p,q,r,s],dict=True)
vals=[str(x[s]-x[q]) for x in sol]
out.append({"qid":"math-m1-12","answer":vals[0] if len(vals)==1 else "multiple","choice_results":None,"all_answers":vals,"method":"coordinates on a line with PQ=QR, PR=46, RS=17"})
n=symbols('n')
e=2*n+3*(60-n)
ch=dict(A=180+5*n,B=60-n,C=180+n,D=180-n)
out.append(mcq("math-m1-16",{k:expand(e-v)==0 for k,v in ch.items()},"expand difference"))
P,V,k=symbols('P V k',positive=True)
ch=dict(A=P/(k*V)-1,B=(P-V)/(k*P),C=(V-P)/(k*V),D=(P-V)/(k*V))
out.append(mcq("math-m1-22",{c:simplify(P/(1+k*v)-V)==0 for c,v in ch.items()},"substitute each t into V=P/(1+kt)"))
res={}
for c,v in dict(A=240,B=254,C=268,D=280).items():
    res[c]=any(40*m+14==v for m in range(1,1000))
out.append(mcq("math-m2-01",res,"search positive integers n with 40n+14=value"))
# angles read from figure
ang=dict(P=64,Q=47,R=69)
assert sum(ang.values())==180
L={"QR":sin(ang["P"]*pi/180),"PR":sin(ang["Q"]*pi/180),"PQ":sin(ang["R"]*pi/180)}
ch=dict(A="PQ QR PR",B="QR PR PQ",C="QR PQ PR",D="PR QR PQ")
res={}
for c,v in ch.items():
    x,y,z=[N(L[t],30) for t in v.split()]
    res[c]=bool(x<y<z)
out.append(mcq("math-m2-18",res,"law of sines with angles from figure"))
print(json.dumps(out))
