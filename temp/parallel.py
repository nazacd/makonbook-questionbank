"""Offline helper for source staging, overlap screening and the bulk preflight."""
from pathlib import Path
import sys,csv,json,hashlib,re,argparse
from collections import Counter
from tools import review as r
base=Path(__file__).resolve().parent
r.ROOT=base
def check(ok,msg):
 if not ok:raise SystemExit(msg)
def lines(f):
 return [json.loads(s) for s in f.read_text(encoding='utf-8').splitlines() if s]
def prep(test):
 w=r.work(test);meta=r.read_json(w/'pages.json');qs=[];batches={}
 src=next(x for x in csv.DictReader((base/'catalog.csv').open()) if x['Proposed DAY']==test)['Source'][:6]
 pdf=base/'pdfs'/(src+'.pdf');check(pdf.is_file(),'Source not in assigned kit')
 for sub in ['english','math']:
  for m in [1,2]:
   for n in range(1,28 if sub=='english' else 23):
    q=f'{sub}-m{m}-{n:02}';item=meta[q];key=str(item.get('answer') or '').strip();mc=(key in list('ABCD') if key else item.get('type')=='mcq')
    check((key and (mc or (sub=='math' and r.parse_num(key)!=None))) or (not key and item.get('type') in ['mcq','grid_in']),q+' invalid answer or unknown response type')
    f=w/'images'/(q+'.png');check(f.is_file() and item['pages'],q+' missing crop/page')
    v=dict(qid=q,subject=sub,module=f'module_{m}',number=n,csv_id=int(src)*1000+len(qs)+1,type='mcq' if mc else 'grid_in')
    qs.append(v);batches.setdefault(q[:-2]+chr(97+(n-1)//(9 if sub=='english' else 11)),[]).append(q)
    r.write_json(w/'src'/(q+'.json'),dict(**v,test_id=test,passage=None,question='',choices=None,images={'question':dict(key='partner/'+src+'/'+f.name,path=str(f),orig=str(f),upscaled=False)},explanation_images={},bank_key=key,bank_accepted=[] if mc else item.get('accepted',[key] if key else []),bank_answer_raw=key,bank_explanation=None,domain_hint=None,skill_hint=None,flags={},source_flags=[] if key else [r.issue('missing_key','blocking','question','Partner key absent')]))
 r.write_json(w/'manifest.json',dict(test=test,test_ids=[test],models=r.MODELS,counts={'math':44,'english':54},questions=qs,batches=batches));r.stage_transcribe(test)
def localfix(test):
 def fetch(client,bucket,key,w):
  f=(base/'figures' if key.startswith('mb/') else w/'images')/Path(key).name
  check(f.exists(),str(f));return {'path':str(f),'orig':str(f)}
 r.r2_client=lambda:(None,None);r.fetch_image=fetch;r.cmd_fix(argparse.Namespace(test=test))
def norm(s):
 return re.sub('[^a-z0-9+%=<>-]','',re.sub(r'!\[[^]]*\]\([^)]*\)|</?u>|frac','',(s or '').lower().replace('−','-')))
def sig(v):
 return norm((v.get('passage') or '')+' '+v['stem']),'|'.join(sorted(norm(x) for x in (v.get('choices') or {}).values()))
def screen(days):
 from rapidfuzz import fuzz
 old={'english':[],'math':[]}
 for row in lines(base/'baseline.jsonl'):
  old[row['qid'].split('-')[0]].append((row['day']+'/'+row['qid'],*sig(row)))
 check(sum(map(len,old.values()))==6076,'Baseline incomplete')
 for t in sorted(set(days),key=lambda t:int(t[3:])):
  check(re.fullmatch('DAY(6[3-9]|7[0-9]|8[0-5])',t),t)
  with (base/t/'overlap.csv').open('w',newline='') as f:
   w=csv.writer(f);w.writerow(['qid','prior','text','choices','combined','rank'])
   for v in lines(base/t/'questions.jsonl'):
    q=v['qid'];a,b=sig(v);pool=old[q.split('-')[0]];scores=[]
    for k,c,d in pool:
     x=fuzz.ratio(a,c);y=fuzz.ratio(b,d) if b else 0
     scores.append((.68*x+.32*y if b else x,k,x,y))
    for rank,(z,k,x,y) in enumerate(sorted(scores,reverse=True)[:10],1):w.writerow([q,k,round(x,2),round(y,2) if b else '',round(z,2),rank])
    pool.append((t+'/'+q,a,b))
  print(t,'overlap.csv ready')
def verify(t):
 vs=lines(base/t/'questions.jsonl');check(len(vs)==98,t+' count')
 check({v['qid'] for v in vs}=={f'{s}-m{m}-{n:02}' for s in ['english','math'] for m in [1,2] for n in range(1,28 if s=='english' else 23)},'slot error')
 for v in vs:
  q=v['qid'];fix=v.get('fix') or {}
  check(v['risk'] in ('yellow','green') and v['verdict']=='key_correct',q+' unresolved')
  check(v['risk']=='green' or (fix.get('check') and fix.get('note')),q+' fix needed')
  check(not fix.get('needs_person') and not fix.get('changes'),q+' pending edit or person')
  check(len(v['blind_solves'])==2,q+' blind solves')
  for g in v['figures']:
   k=g['key'];check(k==r.upload_key((base/'figures'/Path(k).name).read_bytes()) and g in fix['figures'],q+' figure')
 print(t,Counter(v['risk'] for v in vs))
if __name__=='__main__':
 op,*args=sys.argv[1:]
 if op=='screen':screen(args)
 elif op=='verify':
  for t in args:verify(t)
 elif op=='inventory':
  for x in (base/'CHECKSUMS').read_text().splitlines():
   digest,path=x.split('  ',1);check(hashlib.sha256((base/path).read_bytes()).hexdigest()==digest,path)
  print('Kit hashes OK')
 else:{'prep':prep,'fix':localfix}[op](args[0])
