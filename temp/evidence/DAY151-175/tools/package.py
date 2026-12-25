"""package.py : fingerprint index, batch report, checksums and the downloadable ZIP (this batch and its evidence only)."""
import hashlib,zipfile,subprocess,datetime,csv
from collections import Counter
from common import *;import authored as A,screen,review as rv
OUT=ROOT/'work'/'package';OUT.mkdir(parents=True,exist_ok=True)
L=A.latest();sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
stat={d:rj(EV/d/'status.json') if (EV/d/'status.json').exists() else dict(import_ready=False,pending=['not finalized'],risk={}) for d in DAYS}
ready=[d for d in DAYS if stat[d]['import_ready']];rest=[d for d in DAYS if d not in ready]
rec={d:rows(ROOT/d/'questions.jsonl') for d in DAYS if (ROOT/d/'questions.jsonl').exists()}
with open(EV/'fingerprints.jsonl','w',encoding='utf-8') as f:
    for d,R in rec.items():
        for r in R:
            v=dict(passage=r['passage'],stem=r['stem'],choices=r['choices']);b=screen.body(v)
            f.write(json.dumps(dict(id=f"{d}/{r['qid']}",csv_id=r['source']['csv_id'],skill=r['tags']['skill'],type=r['type'],question=full(v,alt=True).strip(),choices=r['choices'],key=r['key'],accepted=r['accepted'],sha256_text=sha(norm(full(v))),sha256_choices=sha('|'.join(choices(v))),number_masked=mask(b),equations=screen.eqs(v) if r['source']['subject']=='math' else [],figures=[x['key'] for x in r['figures']],status='import-ready' if d in ready else 'unresolved'),ensure_ascii=False)+'\n')
log=rj(EV/'revisions.json');dec=list(rj(WK/'pairs/decided.json').values());wj(EV/'similarity-decisions.json',dec)
allr=[r for R in rec.values() for r in R];risk=Counter(r['risk'] for r in allr);cov=rj(EV/'corpus-coverage.json')
changed={(x['day'],x['qid']) for x in log if x['action']!='keep'};rew={(x['day'],x['qid']) for x in log if x['action']=='rewrite'}
kinds=Counter(p['kind'] for x in log for p in x['problems'])
rounds=[T for d in DAYS if (WK/d/'manifest.json').exists() for T in A.rounds(d)];S=Counter();Q=0
for T in rounds:
    a,b=(rv.load_step(T,s)[0] for s in('solve_a','solve_b'))
    for q in a:
        s=rv.source(T,q);k,acc,t=s['bank_key'],s['bank_accepted'],s['type'];Q+=1
        S['opus differs from key']+=not rv.matches(a[q]['answer'],k,acc,t);S['sonnet differs from key']+=not rv.matches(b[q]['answer'],k,acc,t);S['a solver below high confidence']+=a[q]['confidence']!='high' or b[q]['confidence']!='high'
    S['computation differs from key']+=sum(bool(A.math_problem(T,x['qid'])) for x in rv.manifest(T)['questions'] if x['subject']=='math')
    S['adjudicated']+=len(rv.load_step(T,'adjudicate')[0])
head=subprocess.run(['git','rev-parse','HEAD'],cwd=ROOT,capture_output=True,text=True).stdout.strip();br=subprocess.run(['git','branch','--show-current'],cwd=ROOT,capture_output=True,text=True).stdout.strip()
cl=Counter();CD=[]
for d in rec:
    for z in csv.DictReader(open(ROOT/d/'audit.csv',encoding='utf-8')): CD.append((z['planned_difficulty'],z['classifier_difficulty']))
o=['easy','medium','hard'].index
fin=rj(EV/'final-screen.json') if (EV/'final-screen.json').exists() else {}
R=['# DAY151-175: original MakonBook practice tests','',datetime.datetime.now(datetime.timezone.utc).strftime('Built %Y-%m-%d %H:%M UTC'),'','## Counts','',f'- Authored: {len(allr)} questions in {len(rec)} tests.',f'- Verified (two blind solves, explanation, adjudication of flags, exact computation for Math, checks and offline importer): {sum(len(rec[d]) for d in ready)} in {len(ready)} import-ready tests.',
 f'- Pending: {sum(len(stat[d]["pending"]) for d in DAYS)}'+(f" ({', '.join(rest)})" if rest else '')+'.',f'- Changed after review: {len(changed)} items, {len(rew)} of them rewritten completely. Reasons: '+', '.join(f'{k} {v}' for k,v in kinds.most_common())+'.',f"- Final risk: green {risk['green']}, yellow {risk['yellow']}, red {risk['red']}.",'',
 '## Review evidence','',f'- {Q} item versions were solved blind by Opus and by Sonnet, in separate runs that saw only the question. '+', '.join(f'{k}: {v}' for k,v in S.items())+'.',f"- A separate adversarial editor pass (Opus, with keys) read all 2,450 items. It flagged {kinds['editor']} (two of them by the coordinator's look at the figures) that both blind solvers had passed: factual slips, a second defensible answer, unclear wording, figure flaws; they were fixed, re-solved and read again.",'- The transcripts of all blind solver and computation runs were audited: none opened a file that could hold a key (`evidence/blind-audit.log`).','- The solvers are language models of one family, so agreement between them is weaker evidence than agreement with an outside expert. A teacher\'s look is still advisable.',
 f'- Difficulty tags are estimates, not a psychometric calibration. A classifier that did not see the plan agreed with it on {sum(a==b for a,b in CD)} of {len(CD)} items, rated {sum(o(b)<o(a) for a,b in CD)} easier and {sum(o(b)>o(a) for a,b in CD)} harder.','- "bank_key" in the records is the author\'s intended key. There is no partner key, PDF page or scan.','',
 '## Originality','',f"- Compared with {cov['distinct_slots']} live items: {cov['slots_day1_100']} of DAY1-100 (DAY61 and DAY62 from temp/baseline.jsonl) and 2,450 of DAY101-125, {cov['peer_slots']} items of {cov['peer_days'][0]}-{cov['peer_days'][-1]} from an unfinished checkpoint of a parallel session ({cov['peer_source']}), {cov['original_or_replaced_items']} original or replaced wordings, and all items of this batch: exact and fuzzy text, sorted choices, number-masked templates, equivalent equations, diagram structure, topic wording.",f'- {len(dec)} candidate pairs were read by an inspector; {sum(x["repeat"] for x in dec)} were judged repeats (many of them of one subject inside this batch) and the later item was rewritten.']
if fin: R.append(f"- Final sweep: {fin['note']}")
R+=['- `evidence/cross-session-DAY126-131-vs-DAY101-125.csv` lists 43 pairs that an inspector judged repeats between that checkpoint and the first batch (DAY101-125), which was already delivered. They need a decision in the combined deduplication.','- Not compared: '+'; '.join(cov['not_accessible'])+'. Global uniqueness is therefore **not** certified; `fingerprints.jsonl` is meant for the combined check.','',
 '## Source','',f"- Base: main at {cov['base_commit']}. Local branch {br} at {head}. Nothing was pushed, merged, uploaded or imported.",'','## Tests','','| DAY | state | green | yellow | red | changed |','|---|---|---:|---:|---:|---:|']
for d in DAYS: k=stat[d]['risk'];R.append(f"| {d} | {'import ready' if d in ready else 'UNRESOLVED: '+str(stat[d]['pending'])} | {k.get('green',0)} | {k.get('yellow',0)} | {k.get('red',0)} | {stat[d].get('revised','')} |")
R+=['','## Contents','','- `import-ready/DAYxxx/`: questions.jsonl, original.jsonl (first authored wording), audit.csv, overlap.csv, report.md, preview.html','- `import-ready/figures/`: the PNG files the records reference as `mb/<name>`; copy beside the DAY folders at the repository root','- `unresolved/`: tests with open checks, if any','- `evidence/`: per-test solver, explanation, adjudication and computation outputs of every round, SVG and data specs, check logs, tools and prompts, seeds, manifest, revisions, similarity decisions','- `fingerprints.jsonl`, `progress.md`, `SHA256SUMS`']
(EV/'REPORT.md').write_text('\n'.join(R)+'\n',encoding='utf-8')
subprocess.run([sys.executable,str(Path(__file__).with_name('progress.py'))],capture_output=True)
F={}
figs={d:{Path(x['key']).name for r in rec[d] for x in r['figures']} for d in rec}
for d in rec:
    top='import-ready' if d in ready else 'unresolved'
    for p in sorted((ROOT/d).iterdir()): F[f'{top}/{d}/{p.name}']=p
    for n in figs[d]: F[f'{top}/figures/{n}']=ROOT/'figures'/n
for p in sorted(EV.rglob('*')):
    if p.is_file() and '__pycache__' not in p.parts: F['evidence/'+str(p.relative_to(EV))]=p
for n in('REPORT.md','fingerprints.jsonl','progress.md'): F[n]=EV/n;F.pop('evidence/'+n,None)
z=OUT/'DAY151-175.zip';sums=[]
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as Z:
    for n,p in sorted(F.items()): b=p.read_bytes();sums.append(f'{hashlib.sha256(b).hexdigest()}  {n}');Z.writestr('DAY151-175/'+n,b)
    Z.writestr('DAY151-175/SHA256SUMS','\n'.join(sums)+'\n')
print('\n'.join(R[:24]));print(z,round(z.stat().st_size/1e6,1),'MB',len(F),'files',hashlib.sha256(z.read_bytes()).hexdigest())
