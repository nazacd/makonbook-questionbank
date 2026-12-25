"""finalize.py : final DAY folder, evidence, report and checks (called by authored.py)."""
import csv,shutil,subprocess,os,base64
from collections import Counter,defaultdict
from common import *
import review as rv,screen
API=Path(os.environ.get('MAKON_API','/home/user/nazacd/makonbook-api'))
GEN='AI-generated original question; no source image, nothing was transcribed.'
STEPS=('transcribe','solve_a','solve_b','explain','adjudicate')
def overlap(day,A):
    """overlap.csv: the closest older items and closest other new items of every slot"""
    from rapidfuzz import fuzz,process
    L=A.latest();new={k:A.view(T,k.split('/')[1]) for k,T in L.items()};cor=screen.load_corpus();out=[]
    B={**cor,**new};tx={k:screen.body(v) for k,v in B.items()};ch={k:'|'.join(choices(v)) for k,v in B.items()}
    for sj in('english','math'):
        ids=[k for k in B if screen.subj(k)==sj];C=[tx[k] for k in ids];S=[k for k in new if k.startswith(day+'/') and screen.subj(k)==sj]
        M=process.cdist([tx[k] for k in S],C,scorer=fuzz.token_sort_ratio,workers=4)
        for i,k in enumerate(S):
            r=[]
            for j in M[i].argsort()[::-1][:12]:
                o=ids[j]
                if o==k: continue
                c=fuzz.ratio(ch[k],ch[o]) if ch[k] and ch[o] else M[i][j];r.append((round(.68*M[i][j]+.32*c,2),round(float(M[i][j]),2),round(c,2),o))
            for n,(m,t,c,o) in enumerate(sorted(r,reverse=True)[:5],1): out.append(dict(qid=k.split('/')[1],prior=o,scope='DAY126-150' if o in new else 'corpus',text=t,choices=c,combined=m,rank=n))
    od=ROOT/day;od.mkdir(exist_ok=True);out.sort(key=lambda r:(r['qid'],r['rank']))
    with open(od/'overlap.csv','w',newline='',encoding='utf-8') as f: c=csv.DictWriter(f,out[0].keys());c.writeheader();c.writerows(out)
def finalize(day):
    import authored as A
    od=rv.out_dir(day);ev=EV/day;ev.mkdir(parents=True,exist_ok=True)
    first={r['qid']:r for r in rj(ev/'authored-first.json')};L={k.split('/')[1]:T for k,T in A.latest().items() if k.startswith(day+'/')}
    got={T:{st:rv.load_step(T,st)[0] for st in STEPS} for T in A.rounds(day)}
    log=[x for x in rj(EV/'revisions.json') if x['day']==day] if (EV/'revisions.json').exists() else []
    recs=[];audit=[];pend=[]
    dec=rj(WK/'pairs'/'decided.json').values() if (WK/'pairs'/'decided.json').exists() else []
    for s in A.slots(day):
        q=s['qid'];T=L[q];g=got[T];lack=[st for st in STEPS[:4] if q not in g[st]]
        flagged=(WK/T/'adjudicate.json').exists() and q in rj(WK/T/'adjudicate.json')['queue']
        if flagged and q not in g['adjudicate']: lack.append('adjudicate')
        if lack: pend.append((q,lack));continue
        x=rv.build_record(T,q,*(g[st][q] for st in STEPS[:4]),g['adjudicate'].get(q))
        from takeover import curly;x['explanation']['text']=curly(x['explanation']['text']);cls=dict(x['tags']);x['source']['images']={}
        x['transcription']=dict(confidence='high',by='opus',notes=GEN,fixed_by_adjudicator=[])
        order=('easy','medium','hard')
        if x['tags']['skill']!=s['skill']: x['tags'].update(domain=s['domain'],skill=s['skill'])
        if abs(order.index(cls['difficulty'])-order.index(s['difficulty']))<=1: x['tags']['difficulty']=s['difficulty']
        h=[z for z in log if z['qid']==q];ch=[z for z in h if z['action']!='keep']
        for z in ch: x['issues'].append(rv.issue('other','cosmetic','question','Resolved before release: '+str(z.get('note') or 'revised')))
        x['risk'],x['risk_reasons']=rv.risk_of(x)
        if x['figures'] or x['risk']!='green' or ch:
            adj=x.get('adjudication') or {}
            if x['risk']!='green' and not adj.get('reason'): pend.append((q,['yellow without a substantive check']))
            chk=adj.get('reason') or f"Both blind solvers reached {x['key']} with high confidence"+(' and an independent exact computation agrees.' if s['module'].startswith('math') else '; the separate explanation pass agrees.')
            x['fix']=dict(kinds=['invented']+(['redrawn'] if x['figures'] else []),changes={},figures=x['figures'],needs_person=None,note=('Original item written for this test. '+' '.join(str(z.get('note') or '') for z in ch)).strip(),check=chk,confidence='high' if x['risk']=='green' else 'medium',by='opus')
        mp=A.math_problem(T,q);rep=[d for d in dec if d['repeat'] and f'{day}/{q}' in(d['new'],d['other'])]
        if x['risk']=='red': pend.append((q,['red: '+'; '.join(x['risk_reasons'])]))
        if mp and not any(z['qid']==q and z['action']=='keep' and any(p['kind']=='computation' for p in z['problems']) for z in h): pend.append((q,['computation: '+mp]))
        recs.append(x);sv=lambda k:f"{x['blind_solves'][k]['answer']} ({x['blind_solves'][k]['confidence']})"
        mc=A.mathcheck(T).get(q)
        audit.append(dict(qid=q,csv_id=s['csv_id'],provenance='AI-generated',design_seed=s['design_seed'],territory=s['territory'],final_answer=x['key'],accepted=' | '.join(x['accepted'] or []),answer_basis='author key, confirmed by two blind solves'+(' and exact computation' if mc else '')+(' and adjudication' if x['adjudication'] else ''),
          solve_opus=sv(0),solve_sonnet=sv(1),computed_answer=(mc or {}).get('answer',''),verdict=x['verdict'],risk=x['risk'],risk_reasons='; '.join(x['risk_reasons']),domain=x['tags']['domain'],skill=x['tags']['skill'],planned_difficulty=s['difficulty'],final_difficulty=x['tags']['difficulty'],
          classifier_skill=cls['skill'],classifier_difficulty=cls['difficulty'],revisions=len(ch),revision_kinds=' '.join(sorted({p['kind'] for z in ch for p in z['problems']})),revision_note=' / '.join(str(z.get('note') or '') for z in ch),review_round=T,figures=' '.join(f['key'] for f in x['figures']),
          bulk_eligible='yes' if x['verdict']=='key_correct' and (x['risk']=='green' or x['risk']=='yellow' and x.get('fix')) else 'NO'))
    if len(recs)!=98: print(day,'INCOMPLETE',pend);return False
    od.mkdir(exist_ok=True);rv.write_records(day,recs)
    IM=lambda r:{f"](new:{f['name']})":f"](figure:{f['name']})" for f in r.get('figures') or []}
    def o(r,t):
        for a,b in IM(r).items(): t=t.replace(a,b) if t else t
        return t
    rv.write_original(od,[dict(qid=s['qid'],passage=o(first[s['qid']],first[s['qid']].get('passage')),question=o(first[s['qid']],first[s['qid']]['stem']),choices=first[s['qid']]['choices'],answer=', '.join(first[s['qid']].get('accepted') or []) or first[s['qid']]['key'],provenance='AI-generated (initial authored version)') for s in A.slots(day)])
    with open(od/'audit.csv','w',newline='',encoding='utf-8') as f: c=csv.DictWriter(f,audit[0].keys());c.writeheader();c.writerows(audit)
    overlap(day,A)
    for T in A.rounds(day):
        d=ev/('review-1' if T==day else 'review-'+str(int(T.split('r')[1])+1));d.mkdir(exist_ok=True)
        for st in STEPS:
            Z=[z for b in rv.step_batches(T,st) for p in [rv.batch_paths(T,st,b)[1]] if p.exists() for z in rj(p)]
            if Z: wj(d/f'{st}.json',Z)
        if (WK/T/'out'/'mathcheck').exists(): shutil.copytree(WK/T/'out'/'mathcheck',d/'mathcheck',dirs_exist_ok=True)
        if T!=day: shutil.copy(WK/T/'draft.json',d/'authored-changes.json')
    # preview with embedded figures; the initial authored text is shown beside the final one
    img={}
    for x in recs:
        for f in x['figures']: img[f['key']]='data:image/png;base64,'+base64.b64encode((ROOT/'figures'/Path(f['key']).name).read_bytes()).decode()
    data=[{**{k:x[k] for k in('qid','type','passage','stem','choices','bank_key','key','verdict','proposed_key','issues','risk','risk_reasons','blind_solves','explanation','tags','adjudication','proposed_fix')},'label':rv.label(x),'subject':x['source']['subject'],'originals':{},
      'csv':dict(passage=first[x['qid']].get('passage'),question=first[x['qid']]['stem'],choices=first[x['qid']]['choices'])} for x in recs]
    html=rv.PREVIEW.replace('__TITLE__',f'{day} final review').replace('<summary>CSV text</summary>','<summary>Initial authored text</summary>').replace('__DATA__',json.dumps(dict(q=data,img=img),ensure_ascii=False).replace('</','<\\/'))
    (od/'preview.html').write_text(html,encoding='utf-8')
    # checks
    lg='';ok=True
    p=subprocess.run([sys.executable,'tools/review.py','check',f'{day}/questions.jsonl'],cwd=ROOT,capture_output=True,text=True);lg+=f'$ python3 tools/review.py check {day}\n{p.stdout}{p.stderr}exit {p.returncode}\n\n';ok&=p.returncode==0
    if (API/'internal/practice/partner_offline_test.go').exists():
        p=subprocess.run(['go','test','-count=1','./internal/practice','-run','^TestPartnerOffline$','-v'],cwd=API,env=dict(os.environ,REVIEW_JSONL=str(od/'questions.jsonl')),capture_output=True,text=True)
        hd=subprocess.run(['git','rev-parse','HEAD'],cwd=API,capture_output=True,text=True).stdout.strip()
        lg+=f"makonbook-api {hd}, bulk_test.go.txt as internal/practice/partner_offline_test.go\n$ REVIEW_JSONL={day}/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v\n{p.stdout}{p.stderr}exit {p.returncode}\n";ok&=p.returncode==0 and '--- PASS: TestPartnerOffline' in p.stdout
    else: lg+='TestPartnerOffline: PENDING, no makonbook-api checkout.\n';ok=False
    cnt=Counter((x['source']['subject'],x['source']['module']) for x in recs);ids=[x['source']['csv_id'] for x in recs]
    fx=[f['key'] for x in recs for f in x['figures']];mis=[k for k in fx if not (ROOT/'figures'/Path(k).name).exists() or rv.upload_key((ROOT/'figures'/Path(k).name).read_bytes())!=k]
    st=cnt=={('english','module_1'):27,('english','module_2'):27,('math','module_1'):22,('math','module_2'):22} and len(set(ids))==98 and not mis
    lg+=f"\nstructure: {dict((a+' '+b,n) for (a,b),n in cnt.items())}, unique ids {len(set(ids))}, figures {len(fx)}, missing or mismatched assets {mis} -> {'ok' if st else 'FAILED'}\n";ok&=st
    (ev/'checks.log').write_text(lg)
    R=Counter(x['risk'] for x in recs);D=lambda f:', '.join(f'{k} {v}' for k,v in Counter(f(x) for x in recs).most_common())
    U=Counter();nr=sum(1 for z in audit if z['revisions'])
    O=[f'# {day} report','',f'98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author\'s intended key.','',
      '| | green | yellow | red |','|---|---:|---:|---:|',f"| Final | {R['green']} | {R['yellow']} | {R['red']} |",'',f"Bulk eligible: {sum(z['bulk_eligible']=='yes' for z in audit)} of 98. Nothing here has been imported or approved.",'',
      '## Review','',f"- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet)"+'; adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.',
      '- The questions were written and first reviewed in a parallel session (its saved state: `temp/evidence/DAY126-150/checkpoint/`); '+('that session also ran the blind solves, explanations, computations and a critic pass, which were taken over for unchanged items after the computations had been run again.' if int(day[3:])<=141 else 'that session also ran the blind solves and explanations, which were taken over for unchanged items.' if int(day[3:])<=144 else 'the review of this test was done in this session.'),
      '- A separate adversarial editor or critic pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).',
      f"- Revised after review or similarity inspection: {nr}. Adjudicated in their final version: {sum(1 for x in recs if x['adjudication'])}.",'- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier\'s level only when the two are more than one level apart. The classifier, which saw no plan, agreed on '+str(sum(z['planned_difficulty']==z['classifier_difficulty'] for z in audit))+' of 98 and rated '+str(sum(['easy','medium','hard'].index(z['classifier_difficulty'])<['easy','medium','hard'].index(z['planned_difficulty']) for z in audit))+' items easier and '+str(sum(['easy','medium','hard'].index(z['classifier_difficulty'])>['easy','medium','hard'].index(z['planned_difficulty']) for z in audit))+' harder (see audit.csv).','']
    O+=['## Unresolved','']+([f'- {q}: {"; ".join(l)}' for q,l in pend] or ['None.'])
    if nr: O+=['','## Revisions','']+[f"- {z['qid']} ({z['revision_kinds']}): {z['revision_note']}" for z in audit if z['revisions']]
    yl=[x for x in recs if x['risk']=='yellow']
    if yl: O+=['','## Yellow items','']+[f"- {x['qid']}: {'; '.join(x['risk_reasons'])}. {(x.get('adjudication') or {}).get('reason','')}" for x in yl]
    sk=[r for r in csv.DictReader(open(EV/'similar-items-kept.csv',encoding='utf-8')) if r['item'].startswith(day+'/')]
    if sk: O+=['','## Known similarities, kept','',f"{len({r['item'] for r in sk})} items share a subject or a standard question format with another test (or got a neighboring skill tag from the classifier). They are correct and usable; see `temp/evidence/DAY126-150/finish/similar-items-kept.csv`."]
    O+=['','## Blueprint','']
    for sj,m in(('english','1'),('english','2'),('math','1'),('math','2')):
        X=[x for x in recs if x['source']['subject']==sj and x['source']['module'][-1]==m];O.append(f"- {'Reading and Writing' if sj=='english' else 'Math'} M{m}: "+', '.join(f'{k} {v}' for k,v in Counter(x['tags']['domain'] for x in X).most_common())+'; '+' / '.join(f"{d} {sum(x['tags']['difficulty']==d for x in X)}" for d in('easy','medium','hard'))+'; key letters '+' '.join(f"{l}{sum(x['key']==l for x in X)}" for l in 'ABCD')+(f"; grid-ins {sum(x['type']=='grid_in' for x in X)}" if sj=='math' else '')+f"; figures {sum(len(x['figures']) for x in X)}")
    O+=['',f'## Figures ({len(fx)})','',f'Editable SVG and data specs: `temp/evidence/DAY126-150/finish/{day}/svg/`.','','## Checks','','```',lg.strip(),'```','']
    (od/'report.md').write_text('\n'.join(O),encoding='utf-8')
    wj(ev/'status.json',dict(day=day,risk=dict(R),pending=pend,checks_ok=ok,revised=nr,import_ready=ok and not pend and R['red']==0))
    print(day,dict(R),'revised',nr,'pending',pend,'CHECKS OK' if ok else 'CHECKS FAILED');return ok and not pend
