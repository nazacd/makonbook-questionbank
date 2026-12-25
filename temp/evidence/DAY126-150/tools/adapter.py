"""adapter.py: brings authored questions into the shared review pipeline (tools/review.py, unchanged), in place of source images.
A unit is one author batch, e.g. DAY126.math-m1-a; its replacements are units DAY126.math-m1-a.r1, .r2 ...
  author-in DAY...        write the author inputs from plan.json and the briefs
  lint UNIT               check an authored batch (format, keys, exact check code, figures, similarity)
  intake UNIT             lint, then write the pipeline's source files and the blind solve / explain inputs
  adjudicate UNIT         run the pipeline's triage (plus the exact-computation result) and stage flagged items
  revise UNIT             list items that need a new version and write the next unit's author input
"""
import sys,json,re,subprocess,io,contextlib,os
from pathlib import Path
from fractions import Fraction
import corpus as C
sys.path.insert(0,str(C.ROOT/'tools'));import review as r
HERE=Path(__file__).resolve().parent
r.MODELS=dict(r.MODELS,transcribe='adapter')      # in memory only: no transcription model ran on authored text
W=r.work
def plan(): return {p['id']:p for p in r.read_json(C.W/'plan.json')}
def day(u): return u.split('.')[0]
def units(d): return [f'{d}.{m}-{h}' for m in('english-m1','english-m2','math-m1','math-m2') for h in 'ab']
def nxt(u): m=re.fullmatch(r'(.+)\.r(\d+)',u);return f'{m[1]}.r{int(m[2])+1}' if m else u+'.r1'
def csv_id(d,qid):
    s,m,n=qid.split('-');return 900000000+int(d[3:])*1000+{'english-m1':0,'english-m2':27,'math-m1':54,'math-m2':76}[f'{s}-{m}']+int(n)
def accepted(v):
    f=r.parse_num(v)
    if f is None: return None
    neg='-' if f<0 else '';a=abs(f)
    if a.denominator==1: return [str(f)]
    fr=f'{neg}{a.numerator}/{a.denominator}';d=a.denominator
    while d%2==0:d//=2
    while d%5==0:d//=5
    lim=5
    if d==1:
        s=format(float(a),'.10f').rstrip('0');
        if len(s)<=lim or (s.startswith('0.') and len(s)-1<=lim): out=[neg+s]+([neg+s[1:]] if s.startswith('0.') else [])
        else: out=[]
    else: out=[]
    if not out:
        ip=int(a);k=lim-1-len(str(ip)) if ip else lim-1
        t=int(a*10**k);rd=int(a*10**k+Fraction(1,2))
        for q in dict.fromkeys((t,rd)):
            s=str(q).rjust(k+1,'0');s=(s[:-k] or '0')+'.'+s[-k:]
            out+= [neg+s] if ip else [neg+s[1:],neg+s]
    if a<1 and any(len(x.lstrip('-'))>5 for x in out):   # the box holds 5 characters, so 0.384 and 0.385 are what a student who types the zero can enter
        t=int(a*1000);rd=int(a*1000+Fraction(1,2));out+=[f'{neg}0.{q:03d}' for q in dict.fromkeys((t,rd)) if q]
    return ([fr] if len(fr)<=5+len(neg) else [])+list(dict.fromkeys(out))
def run_code(code,extra=''):
    src='import sys\nsys.path.insert(0,%r)\nfrom math import *\nfrom fractions import Fraction\nimport sympy as sp\nfrom sympy import symbols,solve,Eq,simplify,sqrt,Rational,expand,factor\ncorrect=None;value=None\n'%str(HERE)+code+'\nimport json as _j\nprint("\\n@@"+_j.dumps(dict(correct=correct,value=(None if value is None else str(value)))))'
    try: p=subprocess.run([sys.executable,'-c',src],capture_output=True,text=True,timeout=40)
    except subprocess.TimeoutExpired: return None,'timeout'
    if p.returncode or '@@' not in p.stdout: return None,p.stderr[-400:]
    return json.loads(p.stdout.split('@@')[-1]),''
def fig_svg(py):
    p=subprocess.run([sys.executable,'-c','import sys\nsys.path.insert(0,%r)\nfrom figlib import *\n'%str(HERE)+py+'\nprint("@@"+fig.svg())'],capture_output=True,text=True,timeout=40)
    if p.returncode: return None,p.stderr[-500:]
    return p.stdout.split('@@',1)[1].strip(),''
BLANK=('Words in Context','Transitions','Boundaries','Form, Structure, and Sense','Inferences')
def spec(u): return r.read_json(W(u)/'author-in.json')
def authored(u): return r.read_json(W(u)/'author-out.json')
def others(u):
    """current text of every other unit of this batch"""
    out={}
    for p in sorted((r.ROOT/'work').glob('DAY*/author-out.json')):
        n=p.parent.name
        if n==u: continue
        try: L=json.loads(p.read_text())
        except Exception: continue
        rd=int(n.rsplit('.r',1)[1]) if re.search(r'\.r\d+$',n) else 0
        for q in L if isinstance(L,list) else []:
            if not isinstance(q,dict) or not isinstance(q.get('stem'),str): continue
            k=f"{day(n)}/{q.get('qid')}"
            if k not in out or out[k][0]<rd: out[k]=(rd,q)
    return [dict(id=k,passage=q.get('passage'),stem=q['stem'],choices=q.get('choices')) for k,(_,q) in out.items()]
def lint(u,quiet=False):
    errs=[];warn=[];want={x['qid']:x for x in spec(u)['questions']}
    try: L=authored(u)
    except Exception as e: return [f'author-out.json: {e}'],[]
    if not isinstance(L,list): return ['not a JSON array'],[]
    got=[q.get('qid') for q in L]
    if got!=list(want): errs.append(f'qids must be exactly, in order: {list(want)}; got {got}')
    long=[]
    for q in L:
        w=want.get(q.get('qid'))
        if not w: continue
        e=[];s=w['skill'];eng=q['qid'].startswith('eng');names={f.get('name') for f in q.get('figures') or []}
        for k in('stem','explanation'):
            if not isinstance(q.get(k),str) or not q[k].strip(): e.append(f'{k} missing')
        if eng and not str(q.get('passage') or '').strip(): e.append('passage missing')
        if not eng and q.get('passage'): e.append('math: put everything in stem, passage null')
        if e: errs+=[f"{q['qid']}: {x}" for x in e];continue
        T={'stem':q['stem'],'explanation':q['explanation']}
        if q.get('passage'): T['passage']=q['passage']
        ch=q.get('choices')
        if w['type']=='mcq':
            if not isinstance(ch,dict) or list(ch)!=list('ABCD') or not all(isinstance(c,str) and c.strip() for c in ch.values()): errs.append(f"{q['qid']}: choices A-D (strings) needed");continue
            T.update({f'choice {k}':v for k,v in ch.items()})
            if q.get('answer')!=w['key_letter']: e.append(f"answer must be the planned letter {w['key_letter']}")
            if len({re.sub(r'\s+','',c.lower()) for c in ch.values()})<4: e.append('duplicate choices')
            N=[r.parse_num(re.sub(r'\\[()]|[$%,\s{}]','',c)) for c in ch.values()]
            if all(x is not None for x in N) and N!=sorted(N): e.append('numeric choices must be in ascending order')
            if eng and sum(len(c.split()) for c in ch.values())>28:
                n=sorted(((len(c),k) for k,c in ch.items()),reverse=True);long.append(n[0][1]==q['answer'] and n[0][0]>1.06*n[1][0])
        else:
            if ch is not None: e.append('grid_in: choices must be null')
            a=accepted(str(q.get('answer')))
            if not a: e.append(f"answer {q.get('answer')!r}: an exact integer, terminating decimal or fraction needed")
            elif len(str(r.parse_num(str(q['answer']))).replace('-',''))>5 and not any(len(x)<=6 for x in a): e.append('answer does not fit the grid')
        for k,t in T.items():
            t2=re.sub(r'\]\(fig:([a-z0-9_-]+)\)',lambda m:f'](r2:{m[1]})',t);e+=r.content_errors(t2,k,names)
            if '$' in re.sub(r'\$\d','',t) : e.append(f'{k}: stray $')
        m=re.search(r'\*\*Answer:\*\*\s*(.+?)\s*$',q['explanation'])
        if not m or not r.matches(m[1].strip(' .*'),str(q['answer']),accepted(str(q['answer'])) or [],w['type']): e.append('explanation must end with **Answer:** and the answer')
        body=(q.get('passage') or '')+q['stem']+''.join((ch or {}).values())
        for n in names:
            if f'](fig:{n})' not in body: e.append(f'figure {n} is not placed as ![...](fig:{n})')
        if w['visual']=='figure' and not names: e.append('this slot needs a figure')
        if w['visual']=='table' and '|---' not in body: e.append('this slot needs a pipe table')
        if eng:
            n=len(q['passage'].split());
            if n>(210 if s in('Cross-Text Connections','Command of Evidence (Quantitative)') else 165): e.append(f'passage too long ({n} words)')
            if n<22: e.append('passage too short')
            if s in BLANK and '______' not in body and 'As used in the text' not in q['stem']: e.append('no blank (six underscores)')
            if 'underlined' in q['stem'] and '<u>' not in q['passage']: e.append('no <u> in the passage')
            if s=='Rhetorical Synthesis' and q['passage'].count('\n- ')<3: e.append('notes must be a bulleted list')
            if s=='Cross-Text Connections' and not('**Text 1**' in q['passage'] and '**Text 2**' in q['passage']): e.append('needs **Text 1** and **Text 2**')
        else:
            res,er=run_code(str(q.get('check') or 'raise SystemExit("no check code")'))
            if res is None: e.append(f'check code failed: {er}')
            elif w['type']=='mcq' and res['correct']!=[q['answer']]: e.append(f"check code: correct={res['correct']!r}, must be [{q['answer']!r}] computed by testing all four choices")
            elif w['type']=='grid_in':
                v=res['value']; 
                try: v=str(Fraction(str(v))) if v is not None and '/' not in v else v
                except ValueError: pass
                if v is None or not r.same_number(v,str(q['answer'])): e.append(f"check code: value={res['value']!r}, answer {q['answer']!r}")
        for f in q.get('figures') or []:
            if not re.fullmatch(r'[a-z0-9_-]{1,20}',str(f.get('name'))): e.append('figure name');continue
            if f.get('kind') not in r.FIGURE_KINDS or not str(f.get('alt') or '').strip(): e.append('figure kind/alt')
            svg,er=fig_svg(f.get('py') or '')
            if svg is None: e.append(f'figure code failed: {er}');continue
            e+=r.svg_errors(svg)
            if not e: d=W(u)/'images';d.mkdir(exist_ok=True);png=d/f"{q['qid']}-{f['name']}.png";png.write_bytes(r.render_svg(svg));png.with_suffix('.svg').write_text(svg);warn.append(f'LOOK at {png.relative_to(r.ROOT)}')
        errs+=[f"{q['qid']}: {x}" for x in e]
    if len(long)>=4 and sum(long)>len(long)*.45: errs.append(f'the key is clearly the longest choice in {sum(long)} of {len(long)} long-choice questions: rebalance lengths so it is in at most {int(len(long)*.45)}')
    if not errs:
        import dedup as D
        rows=[dict(id=f"{day(u)}/{q['qid']}",passage=q.get('passage'),stem=q['stem'],choices=q.get('choices')) for q in L]
        bank=D.bank_index();near=bank.near(rows,2);oth=[o for o in others(u) if o['id'] not in {x['id'] for x in rows}]+rows
        n2=D.Index(oth,bank.v).near(rows,2);allow=set(spec(u).get('similarity_ok',[]))
        for x in rows:
            for h in near[x['id']]+n2[x['id']]:
                h['flags']=[f for f in h['flags'] if not(f=='choices' and h['text']<.2)]
                if h['flags'] and x['id'] not in allow and h['prior']!=x['id']: errs.append(f"{x['id'].split('/')[1]}: too close to {h['prior']} ({', '.join(h['flags'])}; text {h['text']}, choices {h['choices']}): change the subject or the mathematical structure and wording, not only constants or names")
        r.write_json(W(u)/'near.json',{x['id']:near[x['id']]+n2[x['id']] for x in rows})
    if not quiet:
        print('\n'.join(errs) if errs else 'lint ok');print('\n'.join(warn))
    return errs,warn
def intake(u):
    errs,_=lint(u)
    if errs: raise r.Fail(f'{len(errs)} problems: nothing taken in')
    w=W(u);want={x['qid']:x for x in spec(u)['questions']};Q=[];tr=[]
    for q in authored(u):
        p=want[q['qid']];images={};figs=[];rep={}
        for f in q.get('figures') or []:
            png=w/'images'/f"{q['qid']}-{f['name']}.png";key=r.upload_key(png.read_bytes());images[f['name']]=dict(key=key,path=str(png),orig=str(png));figs.append(dict(key=key,kind=f['kind'],alt=f['alt']));rep[f['name']]=key
        put=lambda t:None if t is None else re.sub(r'\]\(fig:([a-z0-9_-]+)\)',lambda m:f'](r2:{rep[m[1]]})',t)
        subj,m,n=q['qid'].split('-');acc=accepted(str(q['answer'])) if p['type']=='grid_in' else []
        src=dict(qid=q['qid'],subject=subj,module='module_'+m[1],number=int(n),csv_id=csv_id(day(u),q['qid']),test_id=day(u),type=p['type'],passage=put(q.get('passage')),question=put(q['stem']),choices={k:put(v) for k,v in q['choices'].items()} if q.get('choices') else None,images=images,explanation_images=[],bank_key=q['answer'] if p['type']=='mcq' else acc[0],bank_accepted=acc,bank_answer_raw=str(q['answer']),bank_explanation=q['explanation'],domain_hint=p['domain'],skill_hint=p['skill'],flags={},source_flags=[])
        r.write_json(w/'src'/f"{q['qid']}.json",src);Q.append({k:src[k] for k in('qid','subject','module','number','csv_id','type')})
        tr.append(dict(qid=q['qid'],passage=src['passage'],stem=src['question'],choices=src['choices'],figures=figs,confidence='high',issues=[],notes='Authored question: no source image was transcribed; text taken in by adapter.py.'))
    r.write_json(w/'manifest.json',dict(test=u,test_ids=[day(u)],models=r.MODELS,counts={},questions=Q,batches={'x':[q['qid'] for q in Q]}))
    r.write_json(w/'out/transcribe/x.json',tr)
    with contextlib.redirect_stdout(io.StringIO()):
        for s in('solve','explain'): r.cmd_stage(type('A',(),dict(test=u,step=s)))
    print(f'intake ok {u} {len(Q)}')
def exact(u):
    """re-runs the exact checker's own code; returns {qid: (answer, note)}"""
    p=W(u)/'out/exact/x.json'
    if not p.exists(): return {}
    out={}
    for x in r.read_json(p):
        a=str(x.get('answer'));note='reasoned, no computation'
        if x.get('code'):
            res,er=run_code(x['code']);v=None if res is None else (res['correct'][0] if res['correct'] and len(res['correct'])==1 else res['value'] if res['correct'] is None else str(res['correct']))
            note='computation reproduced' if v is not None and (v==a or r.same_number(str(v),a)) else f'code gives {v!r} {er[:80]}'
        out[x['qid']]=(a,note)
    return out
def adjudicate(u):
    base=r.triage;ex=exact(u)
    if '.math' in u and not ex: raise r.Fail('no exact-check output')
    def tri(src,*a):
        why=base(src,*a);q=src['qid']
        if q in ex:
            if not r.matches(ex[q][0],src['bank_key'],src['bank_accepted'],src['type']): why.append(f'exact computation disagrees with key: {ex[q][0]}, key {src["bank_key"]}')
            elif ex[q][1].startswith('code gives'): why.append(f'exact computation not reproduced: {ex[q][1]}')
        return why
    r.triage=tri;r.write_json(W(u)/'exact-result.json',ex);r.cmd_stage(type('A',(),dict(test=u,step='adjudicate')))
    q=r.read_json(W(u)/'adjudicate.json');print(f"FLAGGED {len(q['queue'])}")
def outcome(u):
    """qid -> (record, reasons to rewrite)"""
    got=r.require(u,'transcribe','solve_a','solve_b','explain','adjudicate');out={};extra=r.read_json(W(u)/'rewrite.json') if (W(u)/'rewrite.json').exists() else {}
    for q in r.manifest(u)['questions']:
        q=q['qid'];adj=got['adjudicate'].get(q);x=r.build_record(u,q,*(got[s][q] for s in('transcribe','solve_a','solve_b','explain')),adj);why=[]
        if x['verdict']!='key_correct': why.append(f"verdict {x['verdict']}: {adj['reason']}")
        if x['transcription']['fixed_by_adjudicator'] or x.get('proposed_fix'): why.append(f"adjudicator asked for a change: {json.dumps(adj.get('transcription_fix') or adj.get('proposed_fix'),ensure_ascii=False)[:700]}")
        why+=[f"{i['severity']} issue: {i['detail']}" for i in x['issues'] if i['severity']!='cosmetic']
        why+=[f"blind solver answered {s['answer']}: {s['reasoning']}" for s in x['blind_solves'] if not s['matches_key']]
        if not r.matches(x['explanation']['answer_stated'],x['key'],x['accepted'],x['type']): why.append('the explanation concludes another answer')
        if q in extra: why.append(extra[q])
        out[q]=(x,why)
    return out
def base_of(u): return re.sub(r'\.r\d+$','',u)
def rounds(b):
    out=[b];
    while (W(A_nxt(out[-1]))/'author-in.json').exists(): out.append(A_nxt(out[-1]))
    return out
A_nxt=nxt
def revise(u):
    """one new unit with every item of this base unit whose newest reviewed version still has a reason to change"""
    b=base_of(u);R=rounds(b);new={};open_=set()
    for v in R:
        if (W(v)/'manifest.json').exists() and list((W(v)/'out').glob('explain/*')):
            try: o=outcome(v)
            except r.Fail:
                if v==u: raise
                open_|={x['qid'] for x in spec(v)['questions']};continue
            for q,(x,w) in o.items(): new[q]=(v,w)
        else: open_|={x['qid'] for x in spec(v)['questions']}
    bad={q:t for q,t in new.items() if t[1] and q not in open_};n=nxt(R[-1])
    if bad: r.write_json(W(n)/'author-in.json',dict(unit=n,questions=[dict({k:z for k,z in next(x for x in spec(v)['questions'] if x['qid']==q).items() if k not in('previous_version','review_findings')},previous_version=next(x for x in authored(v) if x['qid']==q),review_findings=w) for q,(v,w) in sorted(bad.items())],similarity_ok=[]))
    print(f'REVISE {len(bad)}'+(f' -> {n}: '+', '.join(bad) if bad else ''));return n if bad else None
def author_in(days):
    P=list(plan().values());br={}
    for p in sorted((C.W/'briefs').glob('*.json')):
        for x in r.read_json(p): br[x['id']]=x['brief']
    miss=[p['id'] for p in P if p['day'] in days and p['id'] not in br]
    if miss: raise r.Fail(f'no brief: {miss[:20]} ({len(miss)})')
    for d in days:
        for u in units(d):
            b=u.split('.')[1];r.write_json(W(u)/'author-in.json',dict(unit=u,questions=[dict({k:p[k] for k in('qid','seed','domain','skill','difficulty','type','key_letter','visual','lane','context')},brief=br[p['id']]) for p in P if p['day']==d and p['batch']==b]))
    print('author inputs',len(days)*8)
def refresh():
    n=0
    for p in (r.ROOT/'work').glob('DAY*/src/math-*.json'):
        x=r.read_json(p)
        if x['type']=='grid_in' and (a:=accepted(x['bank_answer_raw']))!=x['bank_accepted']: x['bank_accepted']=a;r.write_json(p,x);n+=1
    print('accepted lists extended',n)
if __name__=='__main__':
    c,*a=sys.argv[1:]
    try:
        if c=='lint': sys.exit(1 if lint(a[0])[0] else 0)
        elif c=='author-in': author_in(a)
        elif c=='refresh': refresh()
        else: dict(intake=intake,adjudicate=adjudicate,revise=revise)[c](a[0])
    except r.Fail as e: print('error:',e);sys.exit(1)
