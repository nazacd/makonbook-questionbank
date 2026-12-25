import json
from sympy import symbols, solve, sqrt, Rational as R
out=[]
def mc(q,res,m):
    t=[k for k,v in res.items() if v]
    out.append(dict(qid=q,answer=t[0] if len(t)==1 else ("none" if not t else "multiple"),choice_results=res,method=m))
def gi(q,sols,m):
    out.append(dict(qid=q,answer=str(sols[0]) if len(sols)==1 else ("none" if not sols else "multiple"),choice_results=None,all_answers=[str(s) for s in sols],method=m))
c,t,x=symbols('c t x')
sols=[]
for s in solve([2*t**2-45*t+c, 2*(4*t)**2-45*(4*t)+c],[t,c],dict=True):
    if s[t]>0:
        rts=sorted(solve(2*x**2-45*x+s[c],x))
        if len(rts)==2 and rts[0]>0 and rts[1]==4*rts[0]: sols.append(s[c])
gi("math-m1-20",sols,"roots t and 4t of the quadratic, verified")
a,b,d=symbols('a b d',positive=True)
vols=set()
for s in solve([2*a*b-80,2*b*d-120,2*a*d-192],[a,b,d],dict=True):
    vols.add(s[a]*s[b]*s[d])
mc("math-m2-16",{k:v in vols for k,v in dict(A=392,B=480,C=960,D=230400).items()},"added area = twice face area; solve dimensions")
h,k,r=symbols('h k r',real=True)
res=set()
for s1 in (1,-1):
  for s2 in (1,-1):
    for s3 in (1,-1):
      for s in solve([s1*(h+5)-r,s2*(h-19)-r,s3*(k-4)-r],[h,k,r],dict=True):
          if all(v in s for v in (h,k,r)) and s[r]>0 and s[k]>4: res.add(s[h]+s[k])
gi("math-m2-20",sorted(res),"distance from center to each line equals r>0, k>4")
print(json.dumps(out,indent=1))
