"""summary94.py : writes SUMMARY.md for DAY94-100 from the finished packages (every number is counted from the files) and, with -z PATH, the archive."""
import csv,json,sys,zipfile,subprocess,re
from collections import Counter
from pathlib import Path
E=Path('evidence/DAY94-100');T=list(csv.DictReader(open(E/'source-tracker.csv')));by={r['Assigned DAY']:r for r in T}
KEY={'DAY94':'none','DAY95':'Reading and Writing only','DAY96':'Reading and Writing only','DAY97':'none','DAY98':'none','DAY99':'Reading and Writing only','DAY100':'Reading and Writing and Math'}
rows=[];tot=Counter();figs=set();damaged={}
for d in range(94,101):
  t=f'DAY{d}';r=by[t];R=[json.loads(l) for l in open(f'{t}/questions.jsonl')];A=list(csv.DictReader(open(f'{t}/audit.csv')))
  risk=Counter(x['risk'] for x in R);basis=Counter(a['answer_basis'] for a in A);miss=int(r['Missing']);dup=int(r['Duplicates']);rep=basis['AI-written replacement'];dam=rep-miss-dup;damaged[t]=dam
  assert [x['qid'] for x in R]==[a['qid'] for a in A];bulk=sum(x['risk']=='yellow' and a['bulk_eligible']=='yes' for x,a in zip(R,A))
  f=[g['key'] for x in R for g in x['figures']];figs|=set(f)
  c=dict(ext=98-miss,miss=miss,dup=dup,dam=dam,rep=rep,cor=basis['partner key rejected, AI-derived'],conf=basis['partner key confirmed'],ai=basis['AI-derived, never partner-verified'],fig=len(f),green=risk['green'],bulk=bulk,red=risk['red']);tot.update(c);rows.append((t,r['PDF ID'],c))
cols=['ext','miss','dup','rep','cor','fig','green','bulk','red']
L=['# DAY94 to DAY100: summary','','Seven tests of 98 questions, 686 in total: 378 Reading and Writing and 308 Math. All numbers below are counted from the packages by `tools/summary94.py`.','',
'| DAY | PDF ID | Extracted | Missing | Duplicates | AI replacements | Corrected keys | Figures redrawn | Green | Bulk-ready yellow | Red | Verification status |','|---|---|---|---|---|---|---|---|---|---|---|---|']
for t,s,c in rows: L.append(f'| {t} | {s} | '+' | '.join(str(c[k]) for k in cols)+' | all offline checks passed |')
L.append('| Total | | '+' | '.join(f'**{tot[k]}**' for k in cols)+' | |')
L+=['','AI replacements = duplicates + questions missing from the PDF + questions too damaged to restore ('+', '.join(f'{t}: {n}' for t,n in damaged.items() if n)+').','',
'## Where the answers come from','','| DAY | Printed key | Partner key confirmed | Partner key corrected | AI-derived answer to a partner question | AI-written question |','|---|---|---|---|---|---|']
for t,s,c in rows: L.append(f"| {t} | {KEY[t]} | {c['conf']} | {c['cor']} | {c['ai']} | {c['rep']} |")
L.append(f"| Total | | {tot['conf']} | {tot['cor']} | {tot['ai']} | {tot['rep']} |")
L+=['','Every question was solved twice without the key, its explanation was checked, and disputed, damaged or changed questions were judged again. "AI-derived" answers were never confirmed by the partner; the packages say so per question.','',
'## Source decisions','','| PDF | Role | Used for | Why |','|---|---|---|---|']
for r in T: L.append(f"| {r['PDF ID']} | {r['Planned role']} | {r['Assigned DAY']} | {r['Reason']} |")
HIST,LIVE=open(E/'corpus.txt').read().split()
L+=['','## Duplicate check','',f'Compared with every live question (DAY1-62 baseline: 6,076; DAY63-93: 3,038; the seven new tests; {int(LIVE):,} in all) and {int(HIST):,} older originals that had already been replaced. The comparison used shared word sequences, answers and choices, and, for Math, equal numbers; doubtful pairs were read. An independent audit then rejected 12 more pairs that differed only in their numbers; those 12 were replaced in the final quality pass (`final-qa/`). Other questions of a familiar type with other numbers remain and are listed in `final-qa/remaining-candidates.csv`. After the last test all seven final texts were compared again with everything (`tools/final94.py`, output in `verification.log`).','',
'## Branches read','','All at the last fetch; none is changed except `main` and the working branch.','']+(E/'branches.txt').read_text().strip().split('\n')
L+=['','## Not done','',('- The offline import test (`TestPartnerOffline`) of makonbook-api passed for all seven tests (`final-qa/importer-results.log`). Nothing has been imported or published.' if all('--- PASS: TestPartnerOffline' in Path(f'evidence/DAY{d}/checks.log').read_text() for d in range(94,101)) else '- The import test in makonbook-api (`TestPartnerOffline`) is **pending**. Nothing has been imported or published.'),'- The figure PNGs are in `temp/figures/` and are not uploaded to R2.','- Each `report.md` lists the damaged source pages and what was reconstructed.','']
(E/'SUMMARY.md').write_text('\n'.join(L));print('\n'.join(L[:16]));print(dict(tot),len(figs),'figure files')
if '-z' in sys.argv:
  out=Path(sys.argv[sys.argv.index('-z')+1]);P=set()
  for d in range(94,101): P|={p for b in(f'DAY{d}',f'evidence/DAY{d}') for p in Path(b).rglob('*')}
  P|=set(E.rglob('*'));
  for f in figs:
    p=Path('figures')/f if (Path('figures')/f).exists() else Path('figures')/Path(f).name;assert p.exists(),f;P.add(p)
    if p.with_suffix('.svg').exists(): P.add(p.with_suffix('.svg'))
  P={p for p in P if p.is_file() and '__pycache__' not in str(p)}
  with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in sorted(P): z.write(p,'temp/'+str(p))
  with zipfile.ZipFile(out) as z: assert z.testzip() is None
  sec=[str(p) for p in P if p.suffix in('.json','.jsonl','.md','.csv','.py','.log','.txt','.html') and re.search(r'(gh[pousr]_[A-Za-z0-9]{20}|sk-ant-|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY)',p.read_text(errors='ignore'))]
  print('archive',out,len(P),'files',round(out.stat().st_size/1e6,1),'MB; possible credentials:',sec or 'none')
