"""finalize.py DAY : merge first review + fresh reviews into DAYxx/ and evidence/DAYxx/, then run every offline check."""
import sys,json,csv,shutil,subprocess,re,io,base64;sys.path[:0]=['.','evidence/DAY94-100/tools']
from tools import review as r
from pathlib import Path
from collections import Counter
from PIL import Image
from par94 import MAP
r.ROOT=Path('.').resolve();t=sys.argv[1];w=r.work(t);od=r.out_dir(t);ev=r.ROOT/'evidence'/t;ev.mkdir(parents=True,exist_ok=True)
pages=r.read_json(w/'pages.json');m=r.manifest(t);order=[x['qid'] for x in m['questions']]
first={x['qid']:x for x in map(json.loads,open(w/'first.jsonl'))}
dups=r.read_json(w/'dups.json');miss=r.read_json(w/'missing.json') if (w/'missing.json').exists() else {}
extra=r.read_json(w/'extra.json') if (w/'extra.json').exists() else {};rep={q for q,v in extra.items() if v.startswith('The source text of this item is cut off')}
gaps=r.read_json(w/'gaps.json') if (w/'gaps.json').exists() else []
cat=next(x for x in csv.DictReader(open('catalog.csv')) if x['Source'][:6]==MAP[t]);src=cat['Source'][:6]
n=1
while (w/f'state{n+1}.json').exists(): n+=1
state=r.read_json(w/f'state{n}.json');keyless=not any(str(pages[q].get('answer') or '') for q in order)
rounds={}
for i in range(1,n+1):
  rt=f'{t}r{i}';got=r.require(rt,'transcribe','solve_a','solve_b','explain','adjudicate')
  for q in got['transcribe']: rounds[q]=(rt,got)
def sev(i,p):return dict(i,severity='cosmetic' if i['severity']=='cosmetic' else 'content',detail=(p+i['detail']))
recs=[];audit=[]
for q in order:
  a=first[q];st=state.get(q);pk=str(pages[q].get('answer') or '')
  if q in rounds:
    rt,g=rounds[q];x=r.build_record(rt,q,*(g[s][q] for s in('transcribe','solve_a','solve_b','explain')),g['adjudicate'].get(q))
    c=[]
    for i in a['issues']:
      if i['kind']=='missing_key': continue
      c.append(sev(i,'Resolved (was blocking): ' if i['severity']=='blocking' else 'Resolved: '))
    if q in dups: c=[r.issue('other','content','question',f"Resolved: the source item repeated {dups[q]['prior']} and was replaced with a new question.")]
    if q in miss: c=[r.issue('missing_info','content','question','Resolved: the partner PDF does not contain this question; the slot holds a new AI-written question.')]
    if a['verdict']=='key_wrong' and q not in dups: c.append(r.issue('wrong_key','content','question',f"Resolved: the printed partner key was {pk}; the verified answer is {x['key']}." if pk else f"Resolved: no partner key is printed and the first review needed an adjudicator; the verified answer is {x['key']}."))
    if a['risk']!='green' and not any(i['severity']=='content' for i in c): c.append(r.issue('other','content','question','Resolved: the first review flagged '+'; '.join(a['risk_reasons'])+'.'))
    x['issues']=x['issues']+c;x['transcription'].update(notes='Corrected text; see fix.note. Original transcription in original.jsonl.')
  else: x=json.loads(json.dumps(a));x['issues']=[i for i in x['issues'] if i['kind']!='missing_key']
  if not pk and q not in miss: x['issues'].append(r.issue('missing_key','cosmetic','question','The partner PDF gives no key for this item: the answer is AI-derived, never partner-verified.'))
  x['source']['images']={}
  if st: f=st['fix'];x['fix']=dict(kinds=f['kinds'],changes={},figures=x['figures'],needs_person=None,note=f['note'],check=f['check'],confidence=f['confidence'],by='opus')
  x['risk'],x['risk_reasons']=r.risk_of(x);recs.append(x)
  s=lambda y,k:f"{y['blind_solves'][k]['answer']} ({y['blind_solves'][k]['confidence']})"
  audit.append(dict(qid=q,source_pdf=src+'.pdf',source_pages=' '.join(map(str,pages[q]['pages'])),partner_answer=pk or ('none printed' if q not in miss else 'item missing from PDF'),final_answer=x['key'],accepted=' | '.join(x['accepted'] or []),
   answer_basis='AI-written replacement' if q in dups or q in miss or q in rep else ('AI-derived, never partner-verified' if not pk else ('partner key confirmed' if a['verdict']=='key_correct' else 'partner key rejected, AI-derived')),
   first_solve_opus=s(a,0),first_solve_sonnet=s(a,1),final_solve_opus=s(x,0),final_solve_sonnet=s(x,1),first_risk=a['risk'],first_verdict=a['verdict'],final_risk=x['risk'],final_verdict=x['verdict'],
   duplicate_of=dups.get(q,{}).get('prior',''),duplicate_reason=dups.get(q,{}).get('reason',''),edit_kinds=' '.join(x.get('fix',{}).get('kinds',[])),edit_note=x.get('fix',{}).get('note',''),final_figures=' '.join(g['key'] for g in x['figures']),
   fresh_review='yes' if q in rounds else 'not needed (text unchanged)',bulk_eligible='yes' if x['risk'] in('green','yellow') and x['verdict']=='key_correct' and (x['risk']=='green' or x.get('fix')) else 'NO'))
od.mkdir(exist_ok=True);r.write_records(t,recs)
tr=r.require(t,'transcribe')['transcribe']
r.write_original(od,[dict(qid=q,passage=tr[q].get('passage'),question=tr[q]['stem'],choices=tr[q].get('choices'),answer=str(pages[q].get('answer') or ''),answer_printed=bool(pages[q].get('answer')),source_pdf=src+'.pdf',source_pages=pages[q]['pages'],scan=f'evidence/{t}/scans/{q}.jpg',missing_from_source=q in miss) for q in order])
with open(od/'audit.csv','w',newline='',encoding='utf-8') as f:
  c=csv.DictWriter(f,audit[0].keys());c.writeheader();c.writerows(audit)
# evidence
(ev/'scans').mkdir(exist_ok=True)
for q in order:
  i=Image.open(w/'images'/(q+'.png')).convert('L')
  if i.width>1100: i=i.resize((1100,round(i.height*1100/i.width)),Image.LANCZOS)
  i.save(ev/'scans'/(q+'.jpg'),quality=68,optimize=True)
fr=ev/'first-review';fr.mkdir(exist_ok=True);shutil.copy(w/'first.jsonl',fr/'questions.jsonl')
for s in('transcribe','solve_a','solve_b','explain','adjudicate','fix'):
  L=[x for b in r.step_batches(t,s) for x in r.read_json(r.batch_paths(t,s,b)[1])]
  if L: r.write_json(fr/f'{s}.json',L)
for i in range(1,n+1):
  rt=f'{t}r{i}';d=ev/f'fresh-review-{i}';d.mkdir(exist_ok=True)
  for s in('transcribe','solve_a','solve_b','explain','adjudicate'): r.write_json(d/f'{s}.json',[x for b in r.step_batches(rt,s) for x in r.read_json(r.batch_paths(rt,s,b)[1])])
  if i>1: shutil.copy(w/f'fix{i}.json',d/'fix-applied.json')
r.write_json(ev/'pages.json',pages);r.write_json(ev/'duplicates.json',dups);td=ev/'tools';td.mkdir(exist_ok=True)
for f in('crop94.py','par94.py','sources.json','blind94.py','finalize94.py'): shutil.copy(Path('evidence/DAY94-100/tools')/f,td/f)
if (w/'blind.json').exists(): shutil.copy(w/'blind.json',ev/'blind-crops.json')
if (w/'alternatives.json').exists():
  alt=r.read_json(w/'alternatives.json');ad=ev/'unused-alternatives';ad.mkdir(exist_ok=True)
  for q,v in alt.items():
    i=Image.open(w/'alternatives'/(q+'.png')).convert('L');i=i.resize((1000,round(i.height*1000/i.width)),Image.LANCZOS) if i.width>1000 else i
    i.save(ad/(q+'.jpg'),quality=68,optimize=True);v['scan']=f'evidence/{t}/unused-alternatives/{q}.jpg'
  r.write_json(ad/'inventory.json',dict(source=src+'.pdf',note='Easy second-module alternatives printed in the partner PDF. Not part of the 98 slots, not reviewed, not used.',questions=alt))
used={Path(g['key']).name for x in recs for g in x['figures']}
# checks
days=[f'DAY{d}' for d in range(63,int(t[3:])+1) if (r.ROOT/f'DAY{d}'/'questions.jsonl').exists()]
log='';ok=True;PP='evidence/DAY94-100/tools/par94.py'
for c in(['parallel.py','inventory'],[PP,'screen',*days],['tools/review.py','check',t],[PP,'verify',t]):
  p=subprocess.run([sys.executable,*c],capture_output=True,text=True);log+='$ python3 '+' '.join(c)+'\n'+p.stdout+p.stderr+f'exit {p.returncode}\n\n';ok&=p.returncode==0
# offline importer check in a disposable makonbook-api checkout (MAKON_API); it needs no database or credentials
import os;api=Path(os.environ.get('MAKON_API','/home/user/nazacd/makonbook-api'))
if (api/'internal/practice/partner_offline_test.go').exists():
  p=subprocess.run(['go','test','-count=1','./internal/practice','-run','^TestPartnerOffline$','-v'],cwd=api,env=dict(os.environ,REVIEW_JSONL=str(od/'questions.jsonl')),capture_output=True,text=True)
  o='\n'.join(l for l in (p.stdout+p.stderr).splitlines() if not l.startswith('go: downloading'));head=subprocess.run(['git','rev-parse','HEAD'],cwd=api,capture_output=True,text=True).stdout.strip()
  log+=f"makonbook-api {head}, bulk_test.go.txt as internal/practice/partner_offline_test.go\n$ REVIEW_JSONL={t}/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v\n{o}\nexit {p.returncode}\n";ok&=p.returncode==0 and '--- PASS: TestPartnerOffline' in o
else: log+='makonbook-api bulk dry run (bulk_test.go.txt): PENDING FOR INTEGRATION, no makonbook-api checkout.\n'
(ev/'checks.log').write_text(log);shutil.copy(od/'overlap.csv',ev/'overlap-final.csv')
# preview
img={}
def uri(p,mt):return f'data:image/{mt};base64,'+base64.b64encode(p.read_bytes()).decode()
for q in order: img['scan/'+q]=r.thumb(str(ev/'scans'/(q+'.jpg')))
for x in recs:
  for g in x['figures']: img[g['key']]=uri(r.ROOT/'figures'/Path(g['key']).name,'png')
data=[{**{k:x[k] for k in('qid','type','passage','stem','choices','bank_key','key','verdict','proposed_key','issues','risk','risk_reasons','blind_solves','explanation','tags','adjudication','proposed_fix')},'label':r.label(x),'subject':x['source']['subject'],'originals':{'original scan':'scan/'+x['qid']},
 'csv':dict(passage=tr[x['qid']].get('passage'),question=tr[x['qid']]['stem'],choices=tr[x['qid']].get('choices'))} for x in recs]
(od/'preview.html').write_text(r.PREVIEW.replace('__TITLE__',f'{t} final review').replace('__DATA__',json.dumps(dict(q=data,img=img),ensure_ascii=False).replace('</','<\\/')),encoding='utf-8')
# report
R=Counter(x['risk'] for x in recs);F=Counter(first[q]['risk'] for q in order);kw=[q for q in order if first[q]["verdict"]=="key_wrong" and q not in dups and pages[q].get("answer")]
nofig=[x['qid'] for x in recs if x['figures']]
L=[f'# {t} report','',f"Source: `{src}.pdf`, {cat['Source'][7:]} ({cat.get('Pages','')} pages). 98 of 98 slots filled (27 + 27 Reading and Writing, 22 + 22 Math).",'',
 f"The source of this DAY is set in `evidence/DAY94-100/tools/sources.json`. `parallel.py` was run through `evidence/DAY94-100/tools/par94.py`, which only adds that lookup and extends the DAY range in memory; the shared script is unchanged.",'',
 '| | green | yellow | red |','|---|---:|---:|---:|',f"| First review | {F['green']} | {F['yellow']} | {F['red']} |",f"| Final | {R['green']} | {R['yellow']} | {R['red']} |",'',
 'Every yellow item carries a complete `fix` with no pending change, so it can be approved in bulk. Nothing here has been imported or approved.','',
 '## Answers','']
if keyless: L.append('The PDF has no answer key. All 98 answers are **AI-derived, never partner-verified**: two blind solves and a separate explanation pass, with an adjudicator on every disagreement or flag.')
else:
  cf=sum(1 for z in audit if z['answer_basis']=='partner key confirmed');L.append(f'Partner key confirmed on {cf} items.')
  nk=[z['qid'] for z in audit if z['answer_basis'].startswith('AI-derived')]
  if nk: L.append(f"No usable printed key, answer AI-derived and never partner-verified: {', '.join(nk)}.")
if rep: L+=['',f'## Damaged items replaced ({len(rep)})','','Their text cannot be restored from the source, so the slots hold new AI-written questions: '+', '.join(sorted(rep))+'.']
if kw: L+=['','Partner key rejected (printed → final):','']+[f"- {q}: {pages[q].get('answer')} → {first[q]['key']}. {first[q]['adjudication']['reason']}" for q in kw]
L+=['','## Source gaps','']+([f'- {g}' for g in gaps] or ['None: all 98 questions are present and legible.'])
if (w/'alternatives.json').exists():
  A=r.read_json(w/'alternatives.json');L+=['','## Unused alternatives','',f"{'The PDF has both versions of Reading and Writing module 2. Unused easy version' if t=='DAY93' else 'The PDF also prints an easy second module'}: {sum(q[0]=='e' for q in A)} Reading and Writing and {sum(q[0]=='m' for q in A)} Math questions. The test uses the full hard route; the easy questions are listed with their pages and scans in `evidence/{t}/unused-alternatives/` and were not reviewed."]
L+=['',f'## Duplicates replaced ({len(dups)})','']+([f"- {q} repeated {v['prior']}: {v['reason'].rstrip('.')}." for q,v in dups.items()] or ['None.'])+['','The replacements are original AI-written questions. Items that share only a passage or a problem type with an older test, with other numbers or another task, were kept, except for the pairs the independent audit rejected; `overlap.csv` lists the closest matches of every slot, and `evidence/DAY94-100/final-qa/remaining-candidates.csv` the pairs that still share a problem template.']
L+=['',f'## Figures redrawn ({sum(len(x["figures"]) for x in recs)} on {len(nofig)} questions)','',', '.join(nofig) or 'None.',f'\nEditable SVGs: `evidence/{t}/svg/`.']
L+=['','## Checks','','```',log.strip(),'```','',r.fix_report(recs)]
(od/'report.md').write_text('\n'.join(L),encoding='utf-8')
print(log);print('final',dict(R),'bulk',Counter(z['bulk_eligible'] for z in audit),'ALL OK' if ok else 'FAILED')
