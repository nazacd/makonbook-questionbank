"""corpus.py: read-only comparison corpus. `build` writes work/batch/corpus.jsonl; later commands only read it.
live = DAY1-DAY100 at the root (DAY61/62 from temp/baseline.jsonl by DAY and qid). history = originals, first-review
versions and older branch versions whose text differs from every live version of the slot."""
import json,re,subprocess,sys,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]; W=ROOT/'work'/'batch'; OUT=W/'corpus.jsonl'
def text(r):
    t=(r.get('passage') or '')+' '+(r.get('stem') or r.get('question') or '')
    return re.sub(r'!\[[^\]]*\]\([^)]*\)','',t).strip()
def norm(t): return ' '.join(re.findall(r'[a-z0-9]+',t.lower()))
def rec(tag,day,r,kind):
    return dict(id=f'{day}/{r["qid"]}',kind=kind,tag=tag,passage=r.get('passage'),stem=r.get('stem') or r.get('question') or '',choices=r.get('choices'),key=r.get('key') or r.get('answer'),skill=(r.get('tags') or {}).get('skill'),figures=[f.get('alt') for f in r.get('figures') or []])
def lines(t): return [json.loads(x) for x in t.splitlines() if x.strip()]
def git(*a): return subprocess.run(['git',*a],cwd=ROOT,capture_output=True,text=True).stdout
def build():
    live={};gaps=[]
    for d in range(1,101):
        p=ROOT/f'DAY{d}/questions.jsonl'
        if p.exists():
            for r in lines(p.read_text()): live[(f'DAY{d}',r['qid'])]=rec('main',f'DAY{d}',r,'live')
    for r in lines((ROOT/'temp/baseline.jsonl').read_text()):
        if r['day'] in('DAY61','DAY62'): live[(r['day'],r['qid'])]=rec('baseline',r['day'],r,'live')
    print('live slots',len(live),'days',len({k[0] for k in live}))
    seen={norm(text(v)) for v in live.values()};hist=[]
    def add(tag,day,r):
        if not isinstance(r,dict) or not r.get('qid'): return
        v=rec(tag,day,r,'history');k=norm(text(v))
        if len(k)>12 and k not in seen: seen.add(k);hist.append(v)
    for r in lines((ROOT/'temp/baseline.jsonl').read_text()): add('baseline',r['day'],r)
    for p in sorted(ROOT.glob('DAY*/original.jsonl')):
        for r in lines(p.read_text()): add('original',p.parent.name,r)
    for p in sorted((ROOT/'temp/evidence').glob('DAY*/**/*.json*')):
        if p.parent.name.startswith(('first-review','fresh-review','rejected')) and ('questions' in p.name or 'transcribe' in p.name) and 'DAY126-150' not in str(p):
            try: d=lines(p.read_text()) if p.suffix=='.jsonl' else json.loads(p.read_text())
            except Exception as e: gaps.append(f'{p}: {e}');continue
            for r in d if isinstance(d,list) else []: add('evidence',p.relative_to(ROOT/'temp/evidence').parts[0],r)
    br=[];main=set(git('ls-tree','-r','origin/main').splitlines());newer={}
    for b in git('for-each-ref','--format=%(refname:short) %(objectname)','refs/remotes/origin').splitlines():
        b,sha=b.split();c=0
        if b in('origin','origin/HEAD'): continue
        for l in git('ls-tree','-r',b).splitlines():
            m=re.fullmatch(r'\S+ blob (\S+)\t(?:temp/)?(DAY\d+)/(questions|original)\.jsonl',l)
            if m and l not in main:
                rs=lines(git('cat-file','blob',m.group(1)));c+=len(rs)
                if int(m.group(2)[3:])>100: newer.setdefault(m.group(2),b)
                for r in rs: add(b,m.group(2),r)
        br.append(dict(branch=b,commit=sha,differing_records=c))
    W.mkdir(parents=True,exist_ok=True)
    with open(OUT,'w') as f:
        for v in [*live.values(),*hist]: f.write(json.dumps(v,ensure_ascii=False)+'\n')
    info=dict(live=len(live),history=len(hist),history_by_source=dict(collections.Counter(h['tag'] for h in hist)),branches=br,newer_days_found=newer,unreadable=gaps,main=git('rev-parse','origin/main').strip())
    (W/'corpus-info.json').write_text(json.dumps(info,indent=1));print(json.dumps(info,indent=1)[:3500])
def load(): return lines(OUT.read_text())
def known(terms):
    """How many corpus items and already planned/authored items mention each term. Counts only."""
    c=[norm(text(r)+' '+json.dumps(r.get('choices') or '')) for r in load()]
    p=[norm(x.read_text()) for x in sorted((W/'briefs').glob('*.json'))]
    for t in terms:
        k=norm(t);print(f'{t!r}: bank {sum(k in x for x in c)}, this batch {sum(x.count(k) for x in p)}')
if __name__=='__main__':
    build() if sys.argv[1]=='build' else known(sys.argv[2:])
