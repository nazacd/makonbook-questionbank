"""tracker.py : source-tracker.csv and PROGRESS.json from the files on disk (nothing typed by hand except the source decisions)."""
import csv,json,hashlib,os,re,glob,datetime
D='evidence/DAY94-100';S=json.load(open(f'{D}/tools/sources.json'));inv={v:k for k,v in S.items()}
cat={x['Source'][:6]:x for x in csv.DictReader(open('catalog.csv'))}
scr=open(f'{D}/early-screen.txt').read()
PRIM=dict(DAY94='621502',DAY95='621564',DAY96='621546',DAY97='621551',DAY98='621528',DAY99='621563',DAY100='621562')
WHY={'621502':'Primary of DAY94, first set aside there because 52 of 97 screens strongly match existing questions (26 of them DAY92, 10 DAY93); reserve 621555 took DAY94. Later used for DAY98, because 621528 turned out to repeat DAY37 almost completely and 621502 was the PDF with the most new questions left.',
'621528':'Rejected as primary of DAY98 after full transcription and solving: all 97 questions it contains (one slot is missing) repeat an existing question (92 matched automatically, 5 on reading), most of them the same slot of DAY37. The early OCR screen missed this (poor OCR). See rejected-621528/. Replaced by 621502.',
'621562':'Rejected as primary of DAY100: 91 of 97 screens strongly match existing questions, 83 of them DAY25. Replaced by reserve 621540.',
'621555':'First reserve in the given order, used for DAY94 because 621502 is largely a repeat.',
'621540':'Second reserve in the given order, used for DAY100 because 621562 is largely a repeat. It overlaps DAY51/DAY52 too, but many matches are the same problem type with other numbers; every slot was checked and confirmed duplicates were replaced.',
'621535':'Reserve not used. 78 of 99 screens match existing questions, mostly the same slots of DAY49/DAY48 word for word. When DAY98 needed another source, 621502 had more new questions.'}
rows=[];prog={}
for s in ['621502','621564','621546','621551','621528','621563','621562','621555','621540','621535']:
  c=cat[s];t=inv.get(s,'');prim=next((k for k,v in PRIM.items() if v==s),'')
  p='pdfs/'+s+'.pdf';sha=hashlib.sha256(open(p,'rb').read()).hexdigest();assert sha==c['SHA256'],s
  m=re.search(rf'^{s} (\{{.*\}})$',scr,re.M);e=eval(m[1]) if m else {}
  top=re.search(rf'^{s} .*\n.*\n\s+days (.*)$',scr,re.M);top=top[1] if top else ''
  w=f'work/{t}';J=lambda f:json.load(open(f)) if os.path.exists(f) else None
  miss=J(f'{w}/missing.json') if t else None;dup=J(f'{w}/dups.json') if t else None
  fin=f'{t}/questions.jsonl' if t else '';R=[json.loads(l) for l in open(fin)] if t and os.path.exists(f'{t}/audit.csv') else None
  A=list(csv.DictReader(open(f'{t}/audit.csv'))) if R else []
  st=lambda k,n: sum(1 for f in glob.glob(f'work/{t}{k}/out/{n}/*.json'))
  stage='not started'
  if t:
    for lab,ok in(('transcribed',st('','transcribe')>=10),('blind solves done',st('','solve_a')>=10 and st('','solve_b')>=10),('first review finished',os.path.exists(f'{w}/first.jsonl')),('duplicates decided',dup is not None),('fixes applied',os.path.exists(f'{w}/state1.json')),('verified and packaged',bool(R) and 'exit 1' not in open(f'evidence/{t}/checks.log').read())):
      if ok: stage=lab
    prog[t]=dict(source=s,stage=stage,questions=len(R) if R else 0)
  from collections import Counter
  risk=Counter(x['risk'] for x in R) if R else {}
  rows.append({'PDF ID':s,'Exam name':c['Source'][7:],'Path':'temp/'+p,'SHA256':sha,'Pages':c['Pages'],'Planned role':f'primary {prim}' if prim else 'reserve','Assigned DAY':t or 'none',
  'Prior processing evidence':(f"early OCR screen against DAY1-93 and replaced originals: {e.get('strong',0)} strong, {e.get('some',0)} partial matches of {sum(e.values())} pages; {top}" if e else ''),
  'Extraction status':'extracted, 98 slots' if t and st('','transcribe')>=10 else 'inventoried and screened only' if not t else 'in progress',
  'Missing':len(miss) if miss is not None else 'n/a','Duplicates':len(dup) if dup is not None else 'n/a','AI replacements':sum(a['answer_basis']=='AI-written replacement' for a in A) if A else 'n/a',
  'Corrected keys':sum(a['answer_basis'].startswith('partner key rejected') for a in A) if A else 'n/a','Figures':sum(len(x['figures']) for x in R) if R else 'n/a',
  'Verification status':f"passed: {risk['green']} green, {risk['yellow']} yellow, {risk['red']} red" if R else ('not needed' if not t else stage),
  'Reserve use':'n/a' if prim else ('used' if t else 'unused'),'Reason':WHY.get(s,'Primary source used as planned.')})
with open(f'{D}/source-tracker.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0].keys());w.writeheader();w.writerows(rows)
json.dump(dict(updated=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),days=dict(sorted(prog.items(),key=lambda x:int(x[0][3:]))),rejected=['621528','621562'],unused_reserves=['621535']),open(f'{D}/PROGRESS.json','w'),indent=1)
for t,v in prog.items(): print(t,v)
