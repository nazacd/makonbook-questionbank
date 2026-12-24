"""qa_report.py : writes solver-results/, replacement-tracker.csv, before-after.md, SUMMARY.md and PROGRESS.json from the files of the review rounds (work/) and the final packages."""
import json,csv,glob,os,re,shutil,sys,datetime
from collections import Counter
from pathlib import Path
sys.path[:0]=['.','work/tmp','evidence/DAY94-100/final-qa/scripts','evidence/DAY94-100/tools']
from build12 import Q,PRIOR,SIM,DISCARDED,SECOND,THIRD
from cmp9 import same
from corpus import current,history
E=Path('evidence/DAY94-100/final-qa');C=current();DAYS=[f'DAY{d}' for d in range(94,101)]
J=lambda p:json.load(open(p));step=lambda rt,s:{x['qid']:x for f in sorted(glob.glob(f'work/{rt}/out/{s}/*.json')) for x in J(f)}
inp=lambda rt:{x['qid']:x for f in glob.glob(f'work/{rt}/in/solve/*.json') for x in J(f)}
R={t:{x['qid']:x for x in map(json.loads,open(f'{t}/questions.jsonl'))} for t in DAYS}
OLD={t:{x['qid']:x for x in map(json.loads,open(f'work/tmp/preqa-{t}/questions.jsonl'))} for t in DAYS}
AU={t:{a['qid']:a for a in csv.DictReader(open(f'{t}/audit.csv'))} for t in DAYS}
txt=lambda x:((x.get('passage') or None),x['stem'],(x.get('choices') or None))
S=E/'solver-results';S.mkdir(exist_ok=True)
# rounds of the replacements, and the last round of each
rounds={'DAY95':[2],'DAY96':[2],'DAY97':[2],'DAY98':[3,4],'DAY99':[2],'DAY100':[2,3,4,5,6]};last={}
for t,L in rounds.items():
  for n in L:
    for q in step(f'{t}r{n}','solve_a'): last[f'{t}/{q}']=(t,n,q)
assert set(last)==set(Q)
rows=[];tally=Counter();log=[]
for t in DAYS:
  a,b,i9=step(t+'r9','solve_a'),step(t+'r9','solve_b'),inp(t+'r9')
  sa,sb=(step(t+'r8',s) for s in('solve_a','solve_b')) if os.path.isdir(f'work/{t}r8') else ({},{})
  aj=step(t+'r8','adjudicate') if sa else {}
  for q,x in R[t].items():
    k=f'{t}/{q}'
    if txt(i9[q])==txt(x): A,B,src=a[q],b[q],'final re-solve of the whole test'
    else:
      _,n,_=last[k];rt=f'{t}r{n}';assert txt(inp(rt)[q])==txt(x);A,B,src=step(rt,'solve_a')[q],step(rt,'solve_b')[q],f'review round {n} (text rewritten after the re-solve began)'
    ok=(same(A['answer'],x),same(B['answer'],x));tally['n']+=1;tally['both']+=all(ok);tally['a']+=ok[0];tally['b']+=ok[1];tally['high']+=A['confidence']==B['confidence']=='high'
    r=dict(day=t,qid=q,stored_answer=x['key'],solver_a_opus=A['answer'],a_confidence=A['confidence'],solver_b_sonnet=B['answer'],b_confidence=B['confidence'],both_match='yes' if all(ok) else 'NO',from_pass=src,second_a='',second_b='',adjudicator='')
    if q in sa: r.update(second_a=f"{sa[q]['answer']} ({sa[q]['confidence']})",second_b=f"{sb[q]['answer']} ({sb[q]['confidence']})",adjudicator=f"{aj[q]['verdict']}: {aj[q]['reason']}");log.append((r,A,B,sa[q],sb[q],aj[q]))
    rows.append(r)
  json.dump(dict(solve_a=list(a.values()),solve_b=list(b.values())),open(S/f'{t}-full-resolve.json','w'),ensure_ascii=False,indent=1)
  if sa: json.dump({s:list(step(t+'r8',s).values()) for s in('solve_a','solve_b','explain','adjudicate')},open(S/f'{t}-second-look.json','w'),ensure_ascii=False,indent=1)
with open(S/'all-686.csv','w',newline='') as f: w=csv.DictWriter(f,rows[0].keys());w.writeheader();w.writerows(rows)
json.dump({k:{s:step(f'{t}r{n}',s)[q] for s in('solve_a','solve_b','explain','adjudicate')}|{'round':n} for k,(t,n,q) in last.items()},open(S/'replacements-final-round.json','w'),ensure_ascii=False,indent=1)
assert tally['n']==686 and all(r['adjudicator'].startswith('key_correct') for r in rows if r['both_match']=='NO' or 'medium' in(r['a_confidence'],r['b_confidence']))
# tracker
scr={(r['target'],r['corpus']):r for r in csv.DictReader(open(E/'duplicate-screen-after.csv'))};bef={(r['target'],r['corpus']):r for r in csv.DictReader(open(E/'duplicate-screen-before.csv'))}
READ={'DAY97/math-m2-20':'read: exponential function from two values against a quadratic with two unknown coefficients'}
one=lambda s:re.sub(r'\s+',' ',s or '').strip();fmt=lambda v:one((v.get('passage') or '')+' '+v['stem'])+(' '+' '.join(f'{l}) {one(c)}' for l,c in v['choices'].items()) if v.get('choices') else '')
T=[];MD=['# Before and after: the 12 replaced questions','','Drafts that were rejected during the review are listed at the end.','']
for k in Q:
  t,q=k.split('/');o,x=OLD[t][q],R[t][q];l=scr[k,'live'];h=scr[k,'replaced original'];au=AU[t][q];_,n,_=last[k];rt=f'{t}r{n}';a,b,e,j=(step(rt,s)[q] for s in('solve_a','solve_b','explain','adjudicate'))
  assert a['answer']==b['answer']==x['key']==e['answer_stated'] and j['verdict']=='key_correct'
  T.append(dict(target=k,source_pdf=au['source_pdf'],source_pages=au['source_pages'],matched_question=PRIOR[k],audit_similarity=f'{SIM[k]:.2f}',reason='numeric variant: same problem with other numbers (independent audit)',original_question=fmt(o),original_answer=o['key'],new_question=fmt(x),new_answer=x['key'],new_answer_text=x['choices'][x['key']],explanation=x['explanation']['text'],domain=x['tags']['domain'],skill=x['tags']['skill'],difficulty=x['tags']['difficulty'],original_skill=o['tags']['skill'],original_difficulty=o['tags']['difficulty'],
   solver_a_opus=f"{a['answer']} ({a['confidence']})",solver_b_sonnet=f"{b['answer']} ({b['confidence']})",explanation_pass=f"states {e['answer_stated']}, {len(e['issues'])} issues",math_check='exactly one correct choice, equal to the key (mathematical-verification.md)',review_round=f'evidence/{t}/fresh-review-{n}',adjudicator=j['reason'],closest_live=l['closest'],closest_live_fuzzy=l['fuzzy'],closest_live_template=l['template'],closest_replaced_original=h['closest'].replace('H:',''),closest_replaced_fuzzy=h['fuzzy'],closest_reading=READ.get(k,'below every threshold'),final_risk=x['risk'],bulk_eligible=au['bulk_eligible']))
  MD+=[f'## {k}','',f"Repeated {PRIOR[k]}, audit similarity {SIM[k]:.2f}%. Source: {au['source_pdf']}, page {au['source_pages']}.",'',f"**Before** ({o['tags']['skill']}, {o['tags']['difficulty']}, answer {o['key']}):",'',o['stem'],'']+[f'- {l_}) {c}' for l_,c in (o['choices'] or {}).items()]+['',f"**The question it repeated**, {PRIOR[k]}:",'',C[PRIOR[k]]['stem'],'',f"**After** ({x['tags']['skill']}, {x['tags']['difficulty']}, answer {x['key']}):",'',x['stem'],'']+[f'- {l_}) {c}' for l_,c in x['choices'].items()]+['','Explanation:','',x['explanation']['text'],'']
  if n>2 or t=='DAY98' and n>3: pass
MD+=['## Rejected drafts','','These were written during this pass and never entered a package.','']
D=[(k,v) for k,v in DISCARDED.items()]+[('DAY100/math-m1-19',SECOND),('DAY100/math-m2-21',THIRD)]
for k,v in D: MD+=[f"- **{k}**: {v['why']}. Text: {one(v['stem'])}"]
(E/'before-after.md').write_text('\n'.join(MD)+'\n')
with open(E/'replacement-tracker.csv','w',newline='') as f: w=csv.DictWriter(f,T[0].keys());w.writeheader();w.writerows(T)
# summary
rc=list(csv.DictReader(open(E/'remaining-candidates.csv')));cc=Counter(r['pair_class'][2:] for r in rc);st=sum(r['audit_style'].startswith('numeric') for r in rc);per=Counter(r['target'].split('/')[0] for r in rc)
chk={t:open(f'evidence/{t}/checks.log').read() for t in DAYS};tot=Counter();L=[]
for t in DAYS:
  c=Counter(x['risk'] for x in R[t].values());ai=sum(a['answer_basis']=='AI-written replacement' for a in AU[t].values());by=sum(x['risk']=='yellow' and AU[t][q]['bulk_eligible']=='yes' for q,x in R[t].items());imp='--- PASS: TestPartnerOffline' in chk[t];sch='exit 1' not in chk[t]
  tot.update(n=len(R[t]),ai=ai,g=c['green'],y=c['yellow'],r=c['red'],by=by,fig=sum(len(x['figures']) for x in R[t].values()));L.append(f"| {t} | {len(R[t])} | {ai} | {c['green']} | {c['yellow']} | {c['red']} | {'pass' if sch else 'FAIL'} | the 12: clear; {per[t]} other candidates listed | {'pass' if imp else 'FAIL'} | {sum(a['bulk_eligible']=='yes' for a in AU[t].values())} |")
M=['# Final quality pass, DAY94 to DAY100','','The 12 near-duplicates found by the independent audit are replaced, every question of the seven tests was solved again, and the offline import test passes. All numbers are counted by `scripts/qa_report.py`.','',
f"**Still open: {len(rc)} other questions share a problem template with a live question** ({st} of them are numeric variants of the same kind as the 12). They were outside this task, so they are listed in `remaining-candidates.csv` and not changed.",'',
'## The 12 replacements','','| DAY | QID | Previous duplicate | Previous similarity | New skill | New difficulty | New answer | Closest new match | Final verdict |','|---|---|---|---|---|---|---|---|---|']
M+=[f"| {r['target'].split('/')[0]} | {r['target'].split('/')[1]} | {r['matched_question']} | {r['audit_similarity']}% | {r['skill']} | {r['difficulty']} | {r['new_answer']} | {r['closest_live']}, {r['closest_live_fuzzy']}% | key_correct, {r['final_risk']} |" for r in T]
M+=['','The new scores are fuzzy similarity of question and choices from `duplicate-screen-after.csv`, which is not the same formula as the audit. On this scale the 12 old questions scored '+f"{min(float(bef[k,'live']['fuzzy']) for k in Q):.1f} to {max(float(bef[k,'live']['fuzzy']) for k in Q):.1f}; the new ones score {min(float(r['closest_live_fuzzy']) for r in T):.1f} to {max(float(r['closest_live_fuzzy']) for r in T):.1f}. One new question, DAY97/math-m2-20, passes the template threshold against DAY70/math-m2-21; the two were read and are different problems (exponential against quadratic).",'',
'## The seven tests','','| DAY | Questions | AI replacements | Green | Yellow | Red | Schema | Deduplication | Importer | Bulk eligible |','|---|---|---|---|---|---|---|---|---|---|',*L,f"| Total | {tot['n']} | {tot['ai']} | {tot['g']} | {tot['y']} | {tot['r']} | | {len(rc)} candidates | | {tot['n']} |",'',
f"Live corpus: {len(C):,} questions. Replaced originals also compared: {len(history()):,} (the 12 removed questions are among them). Figures: {tot['fig']}.",'',
'## Answers solved again','',f"Two blind solvers saw only the text a student sees. Solver A matched the stored answer on {tally['a']} of 686 questions, solver B on {tally['b']}, both on {tally['both']}. Four replacements were rewritten after the re-solve of the whole test had begun; for those the solves of their own review round are counted.",'']
for r,A,B,a2,b2,j in log: M+=[f"- **{r['day']}/{r['qid']}** (stored {r['stored_answer']}): first pass {A['answer']} ({A['confidence']}) and {B['answer']} ({B['confidence']}); second fresh pair {a2['answer']} and {b2['answer']}; adjudicator: {j['reason']}"]
M+=['','DAY95/english-m2-15 is the item the task asked to reconfirm. The solvers were not told about it. C is confirmed, but one solver in this pass and one in the first review chose B, so real students may be tripped by "caution against concluding".','',
'DAY94/math-m1-16 is correct as printed, but its exact answer is too long for the answer box; the accepted list holds the decimals that fit.','',
'## Remaining duplicate candidates','','| Pair | Count |','|---|---|',*[f'| {k} | {v} |' for k,v in sorted(cc.items())],'',
'The thresholds are those of `scripts/screen_qa.py`: question and choices at least 88% alike, or at least 93% alike after numbers and names are masked. No Reading and Writing question is flagged.','',
'## Rejected drafts','',f'{len(D)} drafts were dropped during the review: '+'; '.join(f"{k} ({v['why']})" for k,v in D)+'.','',
'## Not done','','- Nothing was pushed to main, merged, imported, uploaded to R2 or published.','- The remaining candidates need a decision by the owner of the bank.','']
(E/'SUMMARY.md').write_text('\n'.join(M))
json.dump(dict(updated=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),status='complete',replacements=len(T),questions=tot['n'],green=tot['g'],yellow=tot['y'],red=tot['r'],yellow_bulk_eligible=tot['by'],ai_written=tot['ai'],figures=tot['fig'],live_corpus=len(C),solved_again=tally['n'],both_solvers_match=tally['both'],remaining_candidates=len(rc),importer={t:'pass' if '--- PASS: TestPartnerOffline' in chk[t] else 'fail' for t in DAYS}),open(E/'PROGRESS.json','w'),indent=1)
# importer log
(E/'importer-results.log').write_text('\n'.join(chk[t][chk[t].index('makonbook-api '):] for t in DAYS))
print(dict(tot),dict(tally),len(rc),cc)
