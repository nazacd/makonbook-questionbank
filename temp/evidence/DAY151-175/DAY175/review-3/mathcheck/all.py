import json
from fractions import Fraction as F
sols=[n for n in range(-10000,10001) if n!=3 and F(72,n-3)==9]
from sympy import symbols, solve, Rational
n=symbols('n'); assert solve(Rational(72)/(n-3)-9,n)==sols
assert len(sols)==1 and sols[0]>3
print(json.dumps([{"qid":"math-m2-09","answer":str(sols[0]),"choice_results":None,"all_answers":[str(x) for x in sols],"method":"solve 72/(n-3)=9"}]))
