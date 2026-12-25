"""recompute.py : runs the inherited exact-computation code again (4 processes) and compares it with the key"""
from common import *;import subprocess,review as rv
from concurrent.futures import ThreadPoolExecutor
PRE='import math\nfrom sympy import *\nfrom math import *\nfrom fractions import Fraction\nimport sympy as sp\nfrom sympy import symbols,solve,Eq,simplify,sqrt,Rational,log,exp,sin,cos,tan,pi,Poly,N,expand_log,expand,factor\ncorrect=None;value=None\n'
J=[]
ONLY=set(sys.argv[1:])
for d in DAYS:
    k={r['qid']:r for r in rj(WK/d/'takeover-items.json')}
    for q,x in rj(WK/d/'takeover-evidence.json')['mathcheck'].items(): (not ONLY or f"{d}/{q}" in ONLY) and J.append((d,q,x.get('code') or '',k[q]))
def run(j):
    d,q,c,r=j
    try: p=subprocess.run([sys.executable,'-c',PRE+c+'\nimport json as _j\nprint("\\n@@"+_j.dumps([correct,None if value is None else str(value)]))'],capture_output=True,text=True,timeout=40)
    except subprocess.TimeoutExpired: return d,q,'timeout'
    if '@@' not in p.stdout: return d,q,'error '+p.stderr[-120:]
    a,v=json.loads(p.stdout.split('@@')[-1])
    if a is None and v is None: return d,q,'reasoned, no computation'
    ok=(a==[r['key']] or a==r['key']) if r['choices'] else any(rv.same_number(v,z) for z in r['accepted'])
    return d,q,'agrees with the key' if ok else f'DIFFERS {a} {v} key {r["key"]}'
from collections import Counter
with ThreadPoolExecutor(4) as X: R=list(X.map(run,J))
print(Counter(x[2].split()[0] for x in R));[print(x) for x in R if x[2].split()[0] in('DIFFERS','error','timeout')];wj(EV/'recomputed.json',R)
