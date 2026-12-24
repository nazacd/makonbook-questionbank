"""missfill.py DAY : after transcription, give every slot listed in work/DAY/missing.json the standard placeholder text (as in DAY77)."""
import sys,json,glob
t=sys.argv[1];M=json.load(open(f'work/{t}/missing.json'));P=json.load(open(f'work/{t}/pages.json'))
for f in glob.glob(f'work/{t}/out/transcribe/*.json'):
  D=json.load(open(f));c=0
  for x in D:
    if x['qid'] in M:
      a=str(P[x['qid']].get('answer') or '');mc=a in 'ABCD' and a or P[x['qid']].get('type')=='mcq' and not a
      x.update(passage=None,stem='[missing from the partner PDF]',choices={k:f'[missing {k}]' for k in 'ABCD'} if mc else None,figures=[],confidence='low',issues=[dict(kind='missing_info',severity='blocking',source='question',detail='The partner PDF does not contain this question.')]);c=1
  if c: json.dump(D,open(f,'w'),ensure_ascii=False,indent=1);print('filled',f)
if len(sys.argv)>2 and sys.argv[2]=='explain':
  # a slot that is not in the PDF has nothing to explain: the format needs a stated answer, so a placeholder is written and named as one
  for f in glob.glob(f'work/{t}/out/explain/*.json'):
    D=json.load(open(f));n=0
    for x in D:
      if x['qid'] in M and isinstance(M[x['qid']],dict):   # the planned skill of the slot, not a reading of the missing question
        x.update(domain=M[x['qid']]['domain'],skill=M[x['qid']]['skill'],difficulty=M[x['qid']]['target_difficulty']);n+=1
      if x['qid'] in M and not x.get('answer_stated'):
        x['answer_stated']='A';x['explanation']='Placeholder: this question is missing from the source PDF. The stated answer is not a solution.\n\n**Answer:** A';n+=1
      if x['qid'] not in M and not x.get('answer_stated') and any(i.get('severity')=='blocking' for i in x['issues']):   # the source item is too damaged to answer
        x['answer_stated']='A' if len(sys.argv)<4 else sys.argv[3];x['explanation']='Placeholder: the source item is too damaged to answer. The stated answer is not a solution. '+(x.get('explanation') or '').split('**Answer')[0]+'\n\n**Answer:** '+x['answer_stated'];n+=1;print('damaged',x['qid'])
    if n: json.dump(D,open(f,'w'),ensure_ascii=False,indent=1);print('placeholder',f)
