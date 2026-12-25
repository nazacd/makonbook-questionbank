"""finalize.py: merge the newest reviewed version of every slot into the root DAY folder.
  merge DAY...   write DAY/questions.jsonl (only if all 98 slots are verified), original.jsonl; stage the pipeline's fix step for yellow items
  fixed DAY...   take in the fix step's outputs (a fix that changes content is sent back as a rewrite, never applied unreviewed)
  package DAY... figures, audit.csv, overlap.csv, report.md, preview.html, evidence, checks
"""
import sys,json,csv,shutil,subprocess,re,os,base64
from collections import Counter
from pathlib import Path
import adapter as A,corpus as C
r=A.r;R=r.ROOT;API=Path(os.environ.get('MAKON_API','/home/user/nazacd/makonbook-api'))
def latest(d):
    """qid -> dict(unit, round, rec, why, history)"""
    out={}
    for u in A.units(d):
        k=0
        while (A.W(u)/'manifest.json').exists():
            try: o=A.outcome(u)
            except r.Fail as e: print(u,'incomplete',e);break
            for q,(x,w) in o.items(): h=out.get(q,{}).get('history',[])+[dict(unit=u,reasons=w)];out[q]=dict(unit=u,round=k,rec=x,why=w,history=h)
            u=A.nxt(u);k+=1
    return out
_LU={}
def latest_unit(i):
    d,q=i.split('/')
    if d not in _LU: _LU[d]={k:v['unit'] for k,v in latest(d).items()}
    return _LU[d][q]
def author_item(u,q): return next(x for x in A.authored(u) if x['qid']==q)
def order(d): return [p['qid'] for p in A.plan().values() if p['day']==d]
def merge(d):
    L=latest(d);o=order(d);pend=[q for q in o if q not in L or L[q]['why']]
    if pend: print(d,'PENDING',len(pend),pend);return False
    recs=[]
    for q in o:
        x=L[q]['rec'];x['source']['images']={};x['transcription']['notes']='Authored question (AI-generated); no source image. Initial version in original.jsonl.';recs.append(x)
    (R/d).mkdir(exist_ok=True);r.write_records(d,recs)
    it=[]
    for u in A.units(d):
        for q in A.authored(u): it.append(dict(qid=q['qid'],passage=q.get('passage'),question=q['stem'],choices=q.get('choices'),answer=str(q['answer']),provenance='AI-generated',design_seed=A.plan()[f"{d}/{q['qid']}"]['seed'],source_pdf=None,source_pages=None))
    it.sort(key=lambda z:o.index(z['qid']));r.write_original(R/d,it)
    y=[x['qid'] for x in recs if x['risk']!='green'];r.fetch_image=lambda c,b,k,w:dict(error='no source image') if not k.startswith('mb/') else dict(path=next(str(p) for p in (R/'work').glob(f'{d}.*/images/*.png') if r.upload_key(p.read_bytes())==k));r.r2_client=lambda:(None,None)
    (r.work(d)).mkdir(parents=True,exist_ok=True);r.cmd_fix(type('X',(),dict(test=d)));print(d,r.summary_line(recs));return True
def fixed(d):
    recs=r.records_of(d);todo=[x for x in recs if x['risk']!='green']
    if todo:
        fx=r.require(d,'fix')['fix'];back=[]
        L=latest(d)
        for x in recs:
            f=fx.get(x['qid'])
            if not f: continue
            if f['changes'] or f.get('figures'):
                back.append(x['qid']);u=L[x['qid']]['unit'];p=A.W(u)/'rewrite.json';e=r.read_json(p) if p.exists() else {};e[x['qid']]=f"the fix step wants a change: {f['note']} Suggested fields: {json.dumps(f['changes'],ensure_ascii=False)[:2500]}";r.write_json(p,e)
            else: x['fix']=dict(kinds=f['kinds'],changes={},figures=[],needs_person=None,note=f['note'],check=f['check'],confidence=f['confidence'],by=r.MODELS['fix'])
        if back: print(d,'SEND BACK',back);print(json.dumps([A.revise(u) for u in sorted({A.base_of(L[q]['unit']) for q in back})]));return False
    r.write_records(d,recs);print(d,'fix step taken in:',len(todo));return True
def imgs(d): return {r.upload_key(p.read_bytes()):p for p in (R/'work').glob(f'{d}.*/images/*.png')}
def package(d,near=None,judged=None):
    recs=r.records_of(d);L=latest(d);P=A.plan();ev=R/'temp/evidence'/d;shutil.rmtree(ev,ignore_errors=True);(ev/'svg').mkdir(parents=True);I=imgs(d);aud=[];ov=[];near=near or {};judged=judged or {}
    for x in recs:
        q=x['qid'];p=P[f'{d}/{q}'];l=L[q];ex=r.read_json(A.W(l['unit'])/'exact-result.json').get(q) if (A.W(l['unit'])/'exact-result.json').exists() else None
        for f in x['figures']: s=I[f['key']];shutil.copy(s,R/'figures'/Path(f['key']).name);shutil.copy(s.with_suffix('.svg'),ev/'svg'/(Path(f['key']).stem+'.svg'))
        n=near.get(f'{d}/{q}',[]);s=lambda k:f"{x['blind_solves'][k]['answer']} ({x['blind_solves'][k]['confidence']})"
        for h in n: ov.append(dict(qid=q,**{**h,'flags':'; '.join(h['flags'])},decision=judged.get((f'{d}/{q}',h['prior']),'below the reading threshold' if not h['flags'] else '')))
        aud.append(dict(qid=q,csv_id=x['source']['csv_id'],provenance='AI-generated',design_seed=p['seed'],author_role='opus',versions=len(l['history']),rewrite_reasons=' || '.join('; '.join(h['reasons'])[:400] for h in l['history'][:-1]),planned_key=p['key_letter'] or '',final_key=x['key'],accepted=' | '.join(x['accepted']),blind_opus=s(0),blind_sonnet=s(1),exact_check='' if not ex else f'{ex[0]} ({ex[1]})',adjudicated='yes' if x['adjudication'] else 'no',verdict=x['verdict'],risk=x['risk'],domain=x['tags']['domain'],skill=x['tags']['skill'],planned_skill=p['skill'],difficulty=x['tags']['difficulty'],planned_difficulty=p['difficulty'],type=x['type'],figures=' '.join(f['key'] for f in x['figures']),closest_prior=n[0]['prior'] if n else '',closest_score=n[0]['text'] if n else '',bulk_eligible='yes' if x['verdict']=='key_correct' and x['risk']!='red' and (x['risk']=='green' or x.get('fix')) else 'NO'))
    for n,rows in(('audit.csv',aud),('overlap.csv',ov or [dict(qid='',prior='')])):
        with open(R/d/n,'w',newline='') as f: w=csv.DictWriter(f,rows[0].keys());w.writeheader();w.writerows(rows)
    for u in A.units(d):
        while (A.W(u)/'author-out.json').exists():
            t=ev/'units'/u;t.mkdir(parents=True)
            for f in('author-in.json','author-out.json','exact-result.json','rewrite.json','adjudicate.json','near.json'):
                if (A.W(u)/f).exists(): shutil.copy(A.W(u)/f,t/f)
            for s in('solve_a','solve_b','explain','exact','adjudicate'):
                for p in (A.W(u)/'out'/s).glob('*.json'): shutil.copy(p,t/f'{s}-{p.name}')
            for p in (A.W(u)/'in/solve').glob('*.json'): shutil.copy(p,t/'blind-input.json')
            u=A.nxt(u)
    if (R/f'work/{d}.critic').exists(): shutil.copytree(R/f'work/{d}.critic',ev/'critic')
    for p in (r.work(d)/'out/fix').glob('*.json') if (r.work(d)/'out/fix').exists() else []: shutil.copy(p,ev/f'fix-{p.name}')
    log='';ok=True
    p=subprocess.run([sys.executable,'tools/review.py','check',d],cwd=R,capture_output=True,text=True);log+=f'$ python3 tools/review.py check {d}\n{p.stdout}{p.stderr}exit {p.returncode}\n\n';ok&=p.returncode==0
    if (API/'internal/practice/partner_offline_test.go').exists():
        p=subprocess.run(['go','test','-count=1','./internal/practice','-run','^TestPartnerOffline$','-v'],cwd=API,env=dict(os.environ,REVIEW_JSONL=str(R/d/'questions.jsonl')),capture_output=True,text=True);h=subprocess.run(['git','rev-parse','HEAD'],cwd=API,capture_output=True,text=True).stdout.strip()
        log+=f"makonbook-api {h} (disposable checkout, no database), bulk_test.go.txt as internal/practice/partner_offline_test.go\n$ REVIEW_JSONL={d}/questions.jsonl go test ./internal/practice -run '^TestPartnerOffline$' -v\n{p.stdout}{p.stderr}exit {p.returncode}\n";ok&=p.returncode==0 and '--- PASS: TestPartnerOffline' in p.stdout
    else: log+='TestPartnerOffline: PENDING, no makonbook-api checkout\n';ok=False
    e=[];q=Counter(x['qid'].rsplit('-',1)[0] for x in recs)
    if q!={'english-m1':27,'english-m2':27,'math-m1':22,'math-m2':22} or len({x['qid'] for x in recs})!=98: e.append(f'slots {q}')
    if len({x['source']['csv_id'] for x in recs})!=98: e.append('csv ids')
    for x in recs:
        for f in x['figures']:
            if not (R/'figures'/Path(f['key']).name).exists() or r.upload_key((R/'figures'/Path(f['key']).name).read_bytes())!=f['key']: e.append(f"{x['qid']} figure")
    e+=[a['qid']+' not bulk eligible' for a in aud if a['bulk_eligible']!='yes'];log+=f"\nslots, ids, figures and bulk eligibility: {'ok' if not e else e}\n";ok&=not e
    (ev/'checks.log').write_text(log);img={f['key']:'data:image/png;base64,'+base64.b64encode((R/'figures'/Path(f['key']).name).read_bytes()).decode() for x in recs for f in x['figures']}
    og={z['qid']:z for z in map(json.loads,(R/d/'original.jsonl').read_text().splitlines())}
    data=[{**{k:x[k] for k in('qid','type','passage','stem','choices','bank_key','key','verdict','proposed_key','issues','risk','risk_reasons','blind_solves','explanation','tags','adjudication','proposed_fix')},'label':r.label(x),'subject':x['source']['subject'],'originals':{},'csv':{k:og[x['qid']][k] for k in('passage','question','choices')}} for x in recs]
    (R/d/'preview.html').write_text(r.PREVIEW.replace('__TITLE__',f'{d} review').replace('__DATA__',json.dumps(dict(q=data,img=img),ensure_ascii=False).replace('</','<\\/')))
    c=Counter(x['risk'] for x in recs);rw=[a for a in aud if a['versions']>1];T=lambda k,m:', '.join(f'{a} {b}' for a,b in Counter(x['tags'][k] for x in recs if x['qid'].startswith(m)).most_common())
    M=[f'# {d} report','','98 original questions written by AI for this slot range (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source: no PDF, no partner key, no transcription. Every answer is AI-derived and was checked as described below. Nothing here has been imported, published or approved by a person.','','| | green | yellow | red |','|---|---:|---:|---:|',f"| Final | {c['green']} | {c['yellow']} | {c['red']} |",'','## How it was checked','','- Two blind solves (Opus and Sonnet roles) of every final question, without key, explanation or tags.','- A separate Sonnet role checked the explanation, wrote the Math explanations and assigned skill and difficulty.','- Math: another Sonnet role derived every answer in code from the blind input and tested every choice; the code was run again by the adapter.','- An Opus adjudicator decided every flagged item. Any item with a wrong solve, an upheld content issue or a requested change was rewritten and reviewed again from the start.',f'- Rewritten after review: {len(rw)}'+(f" ({', '.join(a['qid'] for a in rw)})" if rw else '')+'. First versions are in `original.jsonl`; reasons in `audit.csv`.','- Then an Opus critic, given the key, tried to argue for a second answer and checked facts, wording and figures; upheld findings, confirmed repeats and items rated off their planned difficulty were rewritten and went through the whole review again.','- Every yellow item carries a completed `fix` with no pending change.' if c['yellow'] else '- No item is yellow or red.','','## Make-up','','| Module | Domains | Difficulty (estimate) |','|---|---|---|']
    M+=[f'| {m} | {T("domain",m)} | {T("difficulty",m)} |' for m in('english-m1','english-m2','math-m1','math-m2')]
    M+=['','Difficulty is an estimate by the review role, not a psychometric calibration.','',f"Figures: {sum(len(x['figures']) for x in recs)} (editable SVG in `temp/evidence/{d}/svg/`). Grid-ins: {sum(x['type']=='grid_in' for x in recs)}.",'','## Similarity','','`overlap.csv` lists the closest items of every slot in the comparison corpus and in this batch, with the decision for each flagged pair. See the batch summary for the ranges that could not be compared.','','## Checks','','```',log.strip(),'```','']+([r.fix_report(recs)] if c['yellow'] else [])
    (R/d/'report.md').write_text('\n'.join(M));print(d,dict(c),'rewritten',len(rw),'ALL OK' if ok else 'FAILED',e);return ok
if __name__=='__main__':
    for d in sys.argv[2:]: dict(merge=merge,fixed=fixed,package=package)[sys.argv[1]](d)
