"""Builds the read-only comparison corpus: work/corpus.jsonl (live items) and work/corpus-original.jsonl
(first or replaced wordings that differ from the live item). Writes corpus-coverage.json."""
import subprocess
from collections import Counter
from common import *
from rapidfuzz import fuzz
live={};src=Counter()
for d in range(1,126):
    p=ROOT/f'DAY{d}/questions.jsonl'
    if p.exists():
        for r in rows(p): live[f'DAY{d}/'+r['qid']]=r;src['root' if d<=100 else 'DAY101-125 (first batch of this session)']+=1
for r in rows(ROOT/'temp/baseline.jsonl'):
    k=r['day']+'/'+r['qid']
    if k not in live and r['day'] in('DAY61','DAY62'): live[k]=r;src['baseline.jsonl '+r['day']]+=1
peer={}                      # unfinished checkpoint of a parallel session, read from its branch (see corpus-coverage.json)
for p in sorted((WK/'peer').glob('DAY*.questions.jsonl')) if (WK/'peer').exists() else []:
    d=p.name.split('.')[0]
    for r in rows(p): peer[f"{d}/{r['qid']}"]=r
main=dict(live);live.update(peer)
per=Counter(k.split('/')[0] for k in live)
hist={}
def add(k,r):
    a=norm(full(r))
    if a and (k not in live or fuzz.ratio(a,norm(full(live[k])))<80): hist[k+'#'+str(sum(1 for h in hist if h.startswith(k+'#')))]=r
for d in range(1,126):
    p=ROOT/f'DAY{d}/original.jsonl'
    if p.exists():
        for r in rows(p): add(f'DAY{d}/'+r['qid'],r)
    for r in (live.get(f'DAY{d}/'+q) for q in ()): pass
for r in rows(ROOT/'temp/baseline.jsonl'): add(r['day']+'/'+r['qid'],r)
fx=0
for k,r in list(live.items()):   # pending fixes are what students would see
    c=(r.get('fix') or {}).get('changes') or {}
    if c:
        v=dict(passage=c.get('passage',r.get('passage')),stem=c.get('stem',r.get('stem')),choices={L:c.get('choices.'+L,t) for L,t in (r.get('choices') or {}).items()},key=c.get('key',r.get('key')))
        if norm(full(v))!=norm(full(r)): hist[k+'#fix']=v;fx+=1
slim=lambda k,r:dict(id=k,passage=r.get('passage'),stem=r.get('stem') or r.get('question') or '',choices=r.get('choices'),key=r.get('key') or r.get('answer') or '',skill=(r.get('tags') or {}).get('skill',''))
WK.mkdir(exist_ok=True)
for n,X in(('corpus',live),('corpus-original',hist)):
    with open(WK/f'{n}.jsonl','w',encoding='utf-8') as f:
        for k,r in X.items(): f.write(json.dumps(slim(k,r),ensure_ascii=False)+'\n')
git=lambda *a:subprocess.run(['git',*a],cwd=ROOT,capture_output=True,text=True).stdout.strip()
br={}
for b in git('branch','-r','--format=%(refname:short)').split():
    if '/' not in b: continue
    ds=sorted({int(x) for x in re.findall(r'^(?:temp/)?DAY(\d+)$',git('ls-tree','--name-only',b)+'\n'+git('ls-tree','--name-only',b,'temp/'),re.M)})
    br[b]=dict(commit=git('rev-parse',b),days_present=len(ds),days_above_125=[d for d in ds if d>125])
out=dict(base_commit=git('rev-parse','origin/main'),distinct_slots=len(main),peer_slots=len(peer),peer_days=sorted({k.split('/')[0] for k in peer}),peer_source='origin/claude/practical-ptolemy-o14sw2 '+subprocess.run(['git','rev-parse','origin/claude/practical-ptolemy-o14sw2'],cwd=ROOT,capture_output=True,text=True).stdout.strip()+' (unfinished checkpoint)',slots_day1_100=sum(int(k.split('/')[0][3:])<=100 for k in main),sources=dict(src),days_not_98={k:v for k,v in per.items() if v!=98},missing_days=[d for d in range(1,126) if f'DAY{d}' not in per],
 original_or_replaced_items=len(hist),pending_fix_versions=fx,branches=br,not_accessible=['DAY132-DAY150 (the parallel session had published only an unfinished checkpoint with DAY126-DAY131), DAY176 and higher, and any other range being generated in other sessions'])
wj(EV/'corpus-coverage.json',out);print({k:v for k,v in out.items() if k!='branches'})
