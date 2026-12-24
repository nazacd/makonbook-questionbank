"""candidates.py : remaining-candidates.csv, every DAY94-100 question outside the 12 whose closest live match still shares a problem template.
Classes only describe the pair; nothing is changed. Numbers are compared as multisets, answers as normalised text."""
import csv,json,re,sys
sys.path[:0]=['.','evidence/DAY94-100/tools','evidence/DAY94-100/final-qa/scripts'];from corpus import current
from build12 import Q
from collections import Counter
C=current();E='evidence/DAY94-100/final-qa/'
num=lambda v:sorted(re.findall(r'\d+(?:\.\d+)?',re.sub(r'(?<=\d)[,{}]+(?=\d{3})','',re.sub(r'\]\([^)]*\)',']',(v.get('passage') or '')+' '+v['stem']))))
one=lambda s:re.sub(r'\s+',' ',s or '').strip()
out=[]
for r in csv.DictReader(open(E+'duplicate-screen-after.csv')):
  if r['corpus']!='live' or not r['flag'] or r['target'] in Q: continue
  a,b=C[r['target']],C[r['closest']];sn=num(a)==num(b);sc=a.get('choices') and r['choices'] and float(r['choices'])>=99.9;sa=r['same_answer']=='yes'
  k='1 same numbers in the question' if sn and num(a) else '2 same answer, other numbers' if sa else '3 other numbers and other answer'
  out.append(dict(target=r['target'],closest_live=r['closest'],audit_style='numeric variant, same kind as the 12' if float(r['fuzzy'])>=93 or float(r['template'])>=97 else 'same problem type',pair_class=k,fuzzy=r['fuzzy'],template=r['template'],text=r['text'],choices=r['choices'],same_answer=r['same_answer'],same_choices='yes' if sc else 'no',both_in_DAY94_100='yes' if int(r['closest'].split('/')[0][3:])>=94 else 'no',target_answer=(a.get('choices') or {}).get(a['key'],a['key']),closest_answer=(b.get('choices') or {}).get(b.get('key'),b.get('key')) if isinstance(b.get('choices'),dict) else b.get('key'),target_text=one(a['stem']),closest_text=one(b['stem']),action='documented only, not changed'))
out.sort(key=lambda r:(-max(float(r['fuzzy']),float(r['template'])-3)))
with open(E+'remaining-candidates.csv','w',newline='') as f: w=csv.DictWriter(f,out[0].keys());w.writeheader();w.writerows(out)
print(len(out),Counter(r['pair_class'] for r in out),Counter(r['audit_style'] for r in out))
if __name__=='__main__' and '-v' in sys.argv:
  for r in out[:26]+[x for x in out if x['pair_class'][0]=='1']: print(r['target'],r['closest_live'],r['fuzzy'],r['template'],r['pair_class'][:14],'|',r['target_text'][:150],'||',r['closest_text'][:150],'|',r['target_answer'],r['closest_answer'])
