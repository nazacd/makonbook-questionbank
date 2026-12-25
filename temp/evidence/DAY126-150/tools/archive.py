"""archive.py: batch-level evidence, fingerprint index, checksums and the ZIP. Run after every DAY is packaged."""
import json,csv,hashlib,re,zipfile,subprocess,shutil,sys,datetime
from collections import Counter,defaultdict
import finalize as F,corpus as C,dedup as D
A=F.A;r=A.r;R=r.ROOT;B=A.HERE.parent;DAYS=[f'DAY{d}' for d in range(126,151)]
def git(*a): return subprocess.run(['git',*a],cwd=R,capture_output=True,text=True).stdout.strip()
def fp(t): w=C.norm(t).split();S=sorted({hashlib.md5(' '.join(w[i:i+5]).encode()).hexdigest()[:12] for i in range(max(1,len(w)-4))});return S[:32]
def main():
    recs=[(d,x) for d in DAYS for x in r.records_of(d)];aud=[dict(z,day=d) for d in DAYS for z in csv.DictReader(open(R/d/'audit.csv'))]
    assert len(recs)==2450 and len({x['source']['csv_id'] for _,x in recs})==2450
    bank_ids={json.loads(l)['source']['csv_id'] for d in range(1,101) if (R/f'DAY{d}/questions.jsonl').exists() for l in open(R/f'DAY{d}/questions.jsonl') if l.strip()};assert not bank_ids&{x['source']['csv_id'] for _,x in recs},'csv_id collision with the bank'
    B.mkdir(exist_ok=True)
    orig={(d,z['qid']):z for d in DAYS for z in map(json.loads,open(R/d/'original.jsonl'))}
    with open(B/'fingerprints.jsonl','w') as f:
        def put(d,q,ver,p,s,c,k,sk):
            i=dict(id=f'{d}/{q}',passage=p,stem=s);t=C.text(i);f.write(json.dumps(dict(id=i['id'],version=ver,text=t,choices=c,key=k,skill=sk,sha256=hashlib.sha256(C.norm(t).encode()).hexdigest(),template=D.mathmask(i) if 'math' in q else None,choice_set=list(D.cset(dict(choices=c))) if c else None,shingles=fp(t)),ensure_ascii=False)+'\n')
        for d,x in recs:
            put(d,x['qid'],'final',x['passage'],x['stem'],x['choices'],x['key'],x['tags']['skill']);o=orig[(d,x['qid'])]
            if C.norm(C.text(dict(passage=o['passage'],stem=o['question'])))!=C.norm(C.text(x)): put(d,x['qid'],'replaced first version',o['passage'],o['question'],o['choices'],o['answer'],x['tags']['skill'])
    shutil.copy(C.W/'plan.json',B/'plan.json');shutil.copy(C.W/'corpus-info.json',B/'corpus-info.json')
    (B/'briefs').mkdir(exist_ok=True);[shutil.copy(p,B/'briefs'/p.name) for p in (C.W/'briefs').glob('*.json')]
    for n in('judged.json','near.json'): shutil.copy(C.W/n,B/n)
    info=r.read_json(C.W/'corpus-info.json');J=r.read_json(C.W/'judged.json');c=Counter(x['risk'] for _,x in recs);rew=[a for a in aud if int(a['versions'])>1]
    kind=lambda t:[k for k,p in(('similarity','similarity check'),('critic','adversarial editor'),('difficulty','independent reviewer rated')) if p in t] or ['solver or adjudicator']
    K=Counter(k for a in rew for k in kind(a['rewrite_reasons']));dis=Counter();
    for d in DAYS:
        for p in (R/'work').glob(f'{d}.*/adjudicate.json'):
            for q,w in r.read_json(p)['queue'].items(): dis['adjudicated']+=1
    crit=Counter(v['verdict'] for d in DAYS for p in (R/f'work/{d}.critic').glob('*-out*.json') for v in r.read_json(p))
    M=['# DAY126 to DAY150: batch summary','',f"Generated {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d %H:%M} UTC from source commit `{info['main']}` (main). Local commits only; nothing was pushed, imported, uploaded or published.",'','| | |','|---|---:|',f'| Authored slots | {len(recs)} |',f"| Verified (key_correct, bulk-eligible) | {sum(a['bulk_eligible']=='yes' for a in aud)} |",f"| Pending | {sum(a['bulk_eligible']!='yes' for a in aud)} |",f"| Green / yellow / red | {c['green']} / {c['yellow']} / {c['red']} |",f'| Slots rewritten at least once | {len(rew)} |',f"| Rewrites by cause (a slot can have several) | {', '.join(f'{k} {n}' for k,n in K.most_common())} |",f"| Sent to the adjudicator, all versions | {dis['adjudicated']} |",f"| Critic readings: ok / fix | {crit['ok']} / {crit['fix']} |",f"| Similar pairs read: distinct / repeat (replaced) | {sum(v['decision']=='distinct' for v in J.values())} / {sum(v['decision']=='repeat' for v in J.values())} |",'']
    M+=['## Blueprint against result','','Average per form. Difficulty is a review-role estimate, not a psychometric calibration.','','| Module | easy / medium / hard | domains | grid-ins | with a figure | keys A/B/C/D |','|---|---|---|---:|---:|---|']
    for m in('english-m1','english-m2','math-m1','math-m2'):
        X=[x for _,x in recs if x['qid'].startswith(m)];t=Counter(x['tags']['difficulty'] for x in X);dm=Counter(x['tags']['domain'] for x in X);k=Counter(x['key'] for x in X if x['type']=='mcq');M.append(f"| {m} | {t['easy']/25:.1f} / {t['medium']/25:.1f} / {t['hard']/25:.1f} | {', '.join(f'{a} {b/25:.1f}' for a,b in dm.most_common())} | {sum(x['type']=='grid_in' for x in X)/25:.1f} | {sum(bool(x['figures']) for x in X)/25:.1f} | {'/'.join(str(k[l]) for l in 'ABCD')} |")
    sk=Counter(x['tags']['skill'] for _,x in recs);M+=['','Skills over the batch: '+', '.join(f'{a} {b}' for a,b in sk.most_common())+'.','','## Forms','','| DAY | green | yellow | red | rewritten | checks |','|---|---:|---:|---:|---:|---|']
    for d in DAYS:
        c=Counter(x['risk'] for e,x in recs if e==d);l=(R/'temp/evidence'/d/'checks.log').read_text();ok='check: ok' in l and '--- PASS: TestPartnerOffline' in l and 'bulk eligibility: ok' in l;M.append(f"| {d} | {c['green']} | {c['yellow']} | {c['red']} | {sum(a['day']==d and int(a['versions'])>1 for a in aud)} | {'review.py check ok, TestPartnerOffline PASS, assets ok' if ok else 'FAILED'} |")
    M+=['','## Comparison corpus','',f"{info['live']} live slots (DAY1 to DAY100; DAY61 and DAY62 from `temp/baseline.jsonl`) and {info['history']} replaced or older versions from `original.jsonl` files, earlier evidence and the other branches. Branches and commits are in `corpus-info.json`.",'','**Not compared, because no accessible branch held them when this archive was made: DAY101 to DAY125 and DAY151 and later.** Global uniqueness is therefore not certified. Use `fingerprints.jsonl` for the final combined check (`python3 search.py fingerprints.jsonl "words"`).','','## Limits','','- All answers are AI-derived. No person or partner has confirmed any of them.','- Solvers, checkers, critic and author are models of one family, so shared blind spots are possible.','- Facts in passages were checked by the author and critic from general knowledge, not against sources.','- Comparison is by text, number-masked template, choice sets, figure descriptions and a latent-topic pass, with every flagged pair read; images were not compared pixel by pixel.']
    (B/'SUMMARY.md').write_text('\n'.join(M)+'\n')
    (B/'search.py').write_text('"""search.py fingerprints.jsonl words... : lists the questions whose text or choices hold every word."""\nimport json,sys\nw=[x.lower() for x in sys.argv[2:]]\nfor l in open(sys.argv[1],encoding="utf-8"):\n    r=json.loads(l);t=(r["text"]+" "+json.dumps(r["choices"],ensure_ascii=False)).lower()\n    if all(x in t for x in w): print(r["id"],r["version"],"|",r["text"][:200].replace("\\n"," "),"|",r["key"])\n')
    figs={f['key'].split('/')[-1] for _,x in recs for f in x['figures']}
    files=[p for d in DAYS for p in (R/d).iterdir()]+[R/'figures'/x for x in sorted(figs)]+[p for d in DAYS for p in (R/'temp/evidence'/d).rglob('*') if p.is_file()]+[p for p in B.rglob('*') if p.is_file() and '__pycache__' not in str(p) and p.name!='SHA256SUMS']+[R/'temp/bulk_test.go.txt']
    (B/'SHA256SUMS').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(R)}\n' for p in files))
    z=R/'work/DAY126-DAY150.zip';z.unlink(missing_ok=True)
    with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as f:
        for p in [*files,B/'SHA256SUMS']: f.write(p,p.relative_to(R))
    print('\n'.join(M[:22]));print(z,round(z.stat().st_size/1e6,1),'MB',len(files)+1,'files, sha256',hashlib.sha256(z.read_bytes()).hexdigest())
if __name__=='__main__': main()
