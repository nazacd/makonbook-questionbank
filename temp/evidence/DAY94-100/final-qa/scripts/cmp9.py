import json,glob
from tools import review as r
from fractions import Fraction
def same(a,x):
  if x['type']=='mcq': return a==x['key']
  try: v=Fraction(str(a).replace(',','').replace('$','').strip())
  except Exception: v=None
  for k in x['accepted']:
    if str(a).strip()==k: return True
    try:
      if v is not None and Fraction(k.replace(',',''))==v: return True
    except Exception: pass
  return False
