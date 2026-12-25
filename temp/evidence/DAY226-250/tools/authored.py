"""authored.py : isolated adapter that puts AI-written questions through tools/review.py in place of source images.
  batches DAY..   author batches from manifest + seeds            work/DAY/batches
  prep DAY..      round 0: drafts -> review source files, stage solve + explain
  round DAY N     round N from work/DAYrN/draft.json (changed items only)
  adjudicate T..  stage tools/review.py adjudication
  pairs DAY..     similarity pairs for the inspector              work/pairs/<name>.json
  problems T..    what still needs a revision                     work/revise/in/<name>.json
  split NAME      revised items -> work/DAYrN/draft.json
  finalize DAY..  final record, evidence, reports, checks
Shared validators are not changed; nothing here writes outside work/, DAY1xx/, figures/ and temp/evidence/DAY226-250/."""
import warnings;warnings.filterwarnings('ignore')
import argparse,contextlib,csv,io,shutil,subprocess,os,base64,datetime,math
from collections import Counter,defaultdict
from common import *
import review as rv,figlib,lint,screen
MAN=lint.MAN
def slots(day): return [s for k,s in MAN.items() if s['day']==day]
def day_of(T): return re.match(r'DAY\d+',T)[0]
def rounds(day): return [day]+[f'{day}r{n}' for n in range(1,9) if (WK/f'{day}r{n}'/'manifest.json').exists()]
def quiet(f,*a):
    o=io.StringIO()
    with contextlib.redirect_stdout(o): f(*a)
    return o.getvalue()
def batches(day):
    for sj in('english','math'): wj(WK/day/'batches'/f'{sj}.json',[{k:s[k] for k in('qid','skill','domain','difficulty','type','key_letter','visual','territory','angle','avoid','recipe','numbers') if s.get(k)} for s in slots(day) if s['module'].startswith(sj)])
def explained(T,items):
    """the writer's own explanation and the blueprint's tags stand in for the separate explain step"""
    I={r['qid']:r for r in items};day=day_of(T)
    for b,q in rv.manifest(T)['batches'].items():
        rv.write_json(rv.batch_paths(T,'explain',b)[1],[dict(qid=x,bank_status='missing',disputed_quote=None,explanation=I[x]['explanation'],explanation_source='drafted',answer_stated=str(I[x]['key']),key_concern=None,**{z:MAN[f'{day}/{x}'][z] for z in('domain','skill','difficulty')},issues=[]) for x in q])
    M=[]
    for x,r in I.items():
        if 'math' in x: c=lint.run_check(r);M.append(dict(qid=x,answer=str(r['key']) if c['ok'] else str(c['got']),choice_results=None if r['choices'] is None else {L:L in (c['got'] or []) for L in 'ABCD'},all_answers=None if r['choices'] is not None else r['accepted'][:1] if c['ok'] else c['got'],method='writer code, run again by script',code=r['check']))
    if M: wj(WK/T/'out'/'mathcheck'/'all.json',M)
def build(T,items):
    """one review folder from authored items; figures drawn, content-addressed and placed"""
    day=day_of(T);w=WK/T;errs=[]
    for d in('src','in','out','errors'): shutil.rmtree(w/d,ignore_errors=True)
    for f in('adjudicate.json',): (w/f).unlink(missing_ok=True)
    by=defaultdict(list);qs=[];svgd=EV/day/'svg'
    for r in items:
        s=MAN[f"{day}/{r['qid']}"];e,_=lint.check(r,s)
        if e: errs+=[f"{T} {r['qid']}: {x}" for x in e];continue
        figs=[];img={};rep={}
        for f in r.get('figures') or []:
            svg=lint.figure_svg(f);png=rv.render_svg(svg);key=rv.upload_key(png);(ROOT/'figures').mkdir(exist_ok=True);p=ROOT/'figures'/Path(key).name;p.write_bytes(png)
            svgd.mkdir(parents=True,exist_ok=True);(svgd/f"{r['qid']}-{f['name']}-{p.stem[:12]}.svg").write_text(svg,encoding='utf-8')
            if f.get('spec'): wj(svgd/f"{r['qid']}-{f['name']}-{p.stem[:12]}.spec.json",f['spec'])
            figs.append(dict(key=key,kind=f['kind'],alt=f['alt']));img[f['name']]=dict(key=key,path=str(p),orig=str(p));rep[f'](new:{f["name"]})']=f'](r2:{key})'
        def tx(t):
            for a,b in rep.items(): t=t.replace(a,b) if t else t
            return t
        ch={k:tx(v) for k,v in r['choices'].items()} if s['type']=='mcq' else None;acc=[str(x) for x in r.get('accepted') or []] if s['type']=='grid_in' else []
        src=dict(qid=r['qid'],subject=s['module'].split('-')[0],module='module_'+s['module'][-1],number=s['number'],csv_id=s['csv_id'],test_id=day,type=s['type'],passage=tx(r.get('passage')) or None,question=tx(r['stem']),choices=ch,
          images=img,explanation_images=[],bank_key=str(r['key']),bank_accepted=acc,bank_answer_raw=','.join(acc) or str(r['key']),bank_explanation=None,domain_hint=s['domain'],skill_hint=s['skill'],flags={},source_flags=[])
        rv.write_json(w/'src'/f"{r['qid']}.json",src);by[s['module']].append(r['qid']);qs.append({k:src[k] for k in('qid','subject','module','number','csv_id','type')})
        rv.write_json(w/'t'/f"{r['qid']}.json",dict(qid=r['qid'],passage=src['passage'],stem=src['question'],choices=ch,figures=figs,confidence='high',issues=[],notes='AI-generated original question; nothing was transcribed.'))
    if errs: print('\n'.join(errs));return False
    bt=dict(by) if T==day else {'all':[q['qid'] for q in qs]}
    wj(w/'manifest.json',dict(test=T,test_ids=[day],models=rv.MODELS,counts=dict(Counter(q['subject'] for q in qs)),questions=qs,batches=bt,authored=True))
    for b,q in bt.items(): rv.write_json(rv.batch_paths(T,'transcribe',b)[1],[rj(w/'t'/f'{x}.json') for x in q])
    shutil.rmtree(w/'t')
    for st in('solve','explain'): quiet(rv.cmd_stage,argparse.Namespace(test=T,step=st))
    M=[x for b in bt for x in rj(rv.batch_paths(T,'solve_a',b)[0]) if 'math' in x['qid']]
    if T!=day and M: wj(w/'in'/'mathcheck'/'all.json',M)
    elif T==day:
        for b in bt:
            if 'math' in b: shutil.copy(rv.batch_paths(T,'solve_a',b)[0],(w/'in'/'mathcheck').mkdir(parents=True,exist_ok=True) or w/'in'/'mathcheck'/f'{b}.json')
    explained(T,items);shutil.rmtree(w/'in'/'mathcheck',ignore_errors=True)
    return True
def prep(day):
    it=[r for b in('english','math') for r in rj(WK/day/'draft'/f'{b}.json')]
    order=[s['qid'] for s in slots(day)];it.sort(key=lambda r:order.index(r['qid']))
    assert [r['qid'] for r in it]==order,(day,'slots')
    ok=build(day,it)
    if ok and not (EV/day/'authored-first.json').exists(): wj(EV/day/'authored-first.json',it)      # never overwritten: the initial authored version
    (WK/day/'out'/'mathcheck').mkdir(parents=True,exist_ok=True);print(day,'staged' if ok else 'NOT staged')
def mathcheck(T):
    out={}
    d=WK/T/'out'/'mathcheck'
    for p in sorted(d.glob('*.json')) if d.exists() else []:
        for x in rj(p): out[x['qid']]=x
    return out
def math_problem(T,q):
    s=rv.source(T,q);
    if s['subject']!='math': return None
    m=mathcheck(T).get(q)
    if not m: return 'computation missing'
    if s['type']=='mcq':
        c=m.get('choice_results') or {};good=[k for k,v in c.items() if v]
        if m['answer']!=s['bank_key'] or (c and good!=[s['bank_key']]): return f"computed check says {m['answer']} (choices that satisfy: {good}), key {s['bank_key']}: {m.get('method')}"
    else:
        al=[str(x) for x in (m.get('all_answers') or [m['answer']])]
        if not all(any(rv.same_number(a,b) for b in s['bank_accepted']) for a in al) or not all(any(rv.same_number(a,b) for b in al) for a in s['bank_accepted']): return f"computed answers {al}, accepted {s['bank_accepted']}: {m.get('method')}"
def missing(T):
    m=[]
    for st in('solve_a','solve_b','explain'):
        _,e,r=rv.load_step(T,st);m+=[f'{T} {st} {b}' for b in r]
    d=WK/T/'in'/'mathcheck'
    for p in sorted(d.glob('*.json')) if d.exists() else []:
        o=WK/T/'out'/'mathcheck'/p.name
        try: ok={x['qid'] for x in rj(p)}=={x['qid'] for x in rj(o)}
        except Exception: ok=False
        if not ok: m.append(f'{T} mathcheck {p.stem}')
    return m
def adjudicate(T):
    m=missing(T)
    if m: print('MISSING',m);return
    o=quiet(rv.cmd_stage,argparse.Namespace(test=T,step='adjudicate'))
    print(T,o.split('\n\n')[0].replace('\n',' | '),'->',list(rv.step_batches(T,'adjudicate')))
def latest():
    """id -> (round folder, source record) of the newest staged version"""
    X={}
    for d in DAYS:
        if not (WK/d/'manifest.json').exists(): continue
        for T in rounds(d):
            for q in rv.manifest(T)['questions']: X[f"{d}/{q['qid']}"]=T
    return X
def view(T,q):
    s=rv.source(T,q);return dict(passage=s['passage'],stem=s['question'],choices=s['choices'],key=s['bank_key'],accepted=s['bank_accepted'])
def tfidf_pairs(new,old,thr,k=2):
    from sklearn.feature_extraction.text import TfidfVectorizer
    txt=lambda v:screen.body(v)+' '+norm(' '.join((v.get('choices') or {}).values()))
    out=[]
    for sj,t in(('english',thr),('math',thr+.12)):
        a=[x for x in new if screen.subj(x)==sj];b=[x for x in old if screen.subj(x)==sj]
        if not a: continue
        V=TfidfVectorizer(sublinear_tf=True,min_df=1,max_df=.05,stop_words='english',ngram_range=(1,1) if sj=='english' else (1,2));V.fit([txt(new[x]) for x in a]+[txt(old[x]) for x in b])
        A=V.transform([txt(new[x]) for x in a])
        for nm,Y,ids in(('corpus',V.transform([txt(old[x]) for x in b]) if b else None,b),('batch',A,a)):
            if Y is None: continue
            S=(A@Y.T).tocsr()
            for i,x in enumerate(a):
                r=S.getrow(i);o=sorted(zip(r.data,r.indices),reverse=True)[:k+1]
                for sc,j in o:
                    y=ids[j]
                    if y!=x and sc>=t and not(nm=='batch' and y<x and False): out.append((x,y,f'topic and wording cosine {sc:.2f}'))
    return out
def pairs(days,name,thr=.42):
    L=latest();new={k:view(T,k.split('/')[1]) for k,T in L.items()};focus={k for k in new if k.split('/')[0] in days}
    cor=screen.load_corpus();ix=lint.index();dx=screen.Index(new);P={}
    for k in focus:
        for X in(ix,dx):
            for l,o,why in X.hits(k,new[k]): P.setdefault((k,o),[]).append(f'{l}: {why}')
    for a,b,why in tfidf_pairs(new,cor,thr):
        if a in focus: P.setdefault((a,b),[]).append(why)
    for k,o in (rj(EV/'seeds'/'topic-dups.json') if (EV/'seeds'/'topic-dups.json').exists() else {}).items():
        if k in new and o in new and (k in focus or o in focus) and False: P.setdefault((k,o),[]).append('planned subjects overlap')
    for f in sorted((WK/'plan').glob('sweep-*.json')):    # pairs named by the whole-batch semantic sweep
        x=lambda t:'DAY'+t.strip().replace('/e-','/english-').replace('/m-','/math-')
        for a,b,why in rj(f):
            a,b=sorted((x(a),x(b)),key=lambda t:(int(t[3:].split('/')[0]),t),reverse=True)
            if a in new and (b in new or b in cor) and a!=b: P.setdefault((a,b),[]).append('semantic sweep: '+why)
    sg=defaultdict(list)                                # geometry diagrams with the same structure
    for k,r in screen.drafts().items():
        for f in r.get('figures') or []:
            z=f.get('spec') or {}
            if k in new and z.get('type')=='geometry': sg[tuple(len(z.get(x) or []) for x in('points','segments','circles','angles','right','shade'))].append(k)
    for v in sg.values():
        for i,a in enumerate(v):
            for b in v[:i]:
                if (a in focus or b in focus) and len(v)<=6: P.setdefault((a,b),[]).append('same diagram structure')
    import pickle                                      # algebraic equivalence, with the same kind of ask
    ep=WK/'eqs.pkl'
    if ep.exists(): ce=pickle.load(open(ep,'rb'))
    else: ce={k:screen.eqs(v) for k,v in cor.items() if 'math' in k};pickle.dump(ce,open(ep,'wb'))
    ne={k:screen.eqs(v) for k,v in new.items() if 'math' in k};where=defaultdict(list)
    for D in(ce,ne):
        for k,v in D.items():
            for e in v: where[e].append(k)
    for k in focus:
        for e in ne.get(k,[]):
            for o in where[e]:
                if o!=k and len(where[e])<=12: P.setdefault((k,o),[]).append(f'algebraically equivalent equation {e}=0')
    done=set();al={**cor,**new};out=[];seen=rj(WK/'pairs'/'decided.json') if (WK/'pairs'/'decided.json').exists() else {}
    seen=set(seen)|{x['sig'] for q in (WK/'pairs').glob('*.json') if q.name!='decided.json' and not q.name.endswith('.out.json') for x in rj(q)}
    fp=lambda v:norm(full(v))+'|'.join(choices(v))
    for (a,b),why in sorted(P.items()):
        if (b,a) in done or a.split('#')[0]==b.split('#')[0]: continue
        done.add((a,b));sig=__import__('hashlib').md5((fp(al[a])+'@'+fp(al[b])).encode()).hexdigest()
        if sig in seen: continue
        s=lambda k:{x:al[k].get(x) for x in('passage','stem','choices','key')}
        out.append(dict(pair=len(out)+1,sig=sig,new=a,other=b,why=why,new_item=s(a),other_item=s(b)))
    fs=[]
    for i in range(0,len(out),35): f=WK/'pairs'/f'{name}-{i//35+1}.json';wj(f,out[i:i+35]);fs.append(f.name)
    print(len(out),'pairs to inspect',fs)
def decisions():
    D=[]
    for p in sorted((WK/'pairs').glob('*.out.json')):
        src={x['pair']:x for x in rj(p.with_name(p.name.replace('.out.json','.json')))}
        for x in rj(p):
            y=src.get(x['pair'])
            if y: D.append(dict(y,repeat=bool(x['repeat']),reason=x['reason'],revise=x.get('revise') or y['new']))
    return D
def record_decisions():
    D=decisions();wj(WK/'pairs'/'decided.json',{d['sig']:dict(new=d['new'],other=d['other'],repeat=d['repeat'],reason=d['reason'],why=d['why']) for d in D});print(len(D),'decided,',sum(d['repeat'] for d in D),'repeats')
def topics_used(t,_c={}):
    if not _c:
        for p in (EV/'seeds').glob('*.json'):
            if p.stem not in('wic-avoid','retopic','topic-dups'):
                for k,v in rj(p).items():
                    if 'pure math' not in v['topic'].lower(): _c.setdefault(MAN[k]['territory'],[]).append(v['topic'])
    return _c.get(t,[])
def etext(x): return re.sub(r'\s+',' ',json.dumps([x.get('passage'),x.get('stem'),x.get('choices'),x.get('key'),x.get('accepted') or []],ensure_ascii=False))
def edits(day,_c={}):
    if day not in _c:
        _c[day]=[]
        for f in(day,day+'-math',day+'-changed',day+'-repeat'):
            o=WK/'edit'/f'{f}.out.json'
            if o.exists(): i={x['qid']:etext(x) for x in rj(WK/'edit'/f"{f.replace('-repeat','')}.json")};_c[day]+=[dict(x,_text=i[x['qid']]) for x in rj(o)]
    return _c[day]
def problems(Ts,name):
    L=latest();out=[];cur={}
    rep=defaultdict(list)
    for d in decisions() if (WK/'pairs').exists() else []:
        if d['repeat']:
            k=d['revise'];T=L.get(k)
            if T and norm(full(view(T,k.split('/')[1])))==norm(full(d['new_item'] if k==d['new'] else d['other_item'])): rep[k].append(dict(kind='similarity',with_=d['other'] if k==d['new'] else d['new'],reason=d['reason'],other_item=d['other_item'] if k==d['new'] else d['new_item']))
    for T in Ts:
        day=day_of(T);g={st:rv.load_step(T,st)[0] for st in('solve_a','solve_b','explain','adjudicate')};aq=rj(WK/T/'adjudicate.json')['queue'] if (WK/T/'adjudicate.json').exists() else {}
        miss=[q for q in aq if q not in g['adjudicate']]
        if miss: print(T,'adjudication missing',miss)
        for x in rv.manifest(T)['questions']:
            q=x['qid'];k=f'{day}/{q}'
            if L[k]!=T: continue
            P=[];a=g['adjudicate'].get(q)
            if a:
                bad=[i for i in a['issues'] if i['severity']!='cosmetic']
                if a['verdict']!='key_correct' or bad or a.get('proposed_fix') or a.get('transcription_fix'):
                    P.append(dict(kind='review',verdict=a['verdict'],reason=a['reason'],proof=a.get('proof'),issues=a['issues'],proposed_fix=a.get('proposed_fix'),proposed_key=a.get('proposed_key'),solvers=[g[s][q] for s in('solve_a','solve_b')],flags=aq.get(q)))
                elif any(not rv.matches(g[s][q]['answer'],rv.source(T,q)['bank_key'],rv.source(T,q)['bank_accepted'],x['type']) for s in('solve_a','solve_b')):
                    P.append(dict(kind='solver split',reason='A blind solver reached another answer; sharpen the question so that only the key can be defended. '+a['reason'],solvers=[g[s][q] for s in('solve_a','solve_b')]))
            for e in edits(day):
                if e['qid']==q and e['_text']==etext(view(T,q)): P.append(dict(kind='editor',detail=f"{e['kind']}: {e['detail']}",suggested=e.get('fix')))
            m=math_problem(T,q)
            if m and m!='computation missing': P.append(dict(kind='computation',detail=m))
            if P:
                r=screen.drafts().get(k) if not cur else cur.get(k)
                if not cur: cur=screen.drafts();r=cur[k]
                out.append(dict(day=day,qid=q,slot={**{z:MAN[k][z] for z in('module','skill','domain','difficulty','type','key_letter','visual')},'territory':MAN[k]['territory'],**{z:MAN[k][z] for z in('angle','recipe','numbers') if MAN[k].get(z)}},current=r,problems=P))
    fs=[]
    for i in range(0,len(out),10): f=WK/'revise'/'in'/f'{name}-{i//10+1}.json';wj(f,out[i:i+10]);fs.append(f.name)
    print(len(out),'items to revise',fs,Counter(p['kind'] for o in out for p in o['problems']))
def split(name):
    """revised items: changed ones start a new round, kept ones are logged"""
    by=defaultdict(list);log=rj(EV/'revisions.json') if (EV/'revisions.json').exists() else []
    for f in sorted((WK/'revise'/'in').glob(f'{name}-*.json')):
        inp={(x['day'],x['qid']):x for x in rj(f)};got={(x.get('day'),x['qid']):x for x in rj(WK/'revise'/'out'/f.name)}
        assert set(inp)==set(got),(f.name,set(inp)^set(got))
        for (d,q),r in got.items():
            same=all((r.get(z) or None)==(inp[(d,q)]['current'].get(z) or None) for z in('passage','stem','choices','key','accepted','figures'))
            log.append(dict(day=d,qid=q,round=name,action='keep' if same else (r.get('action') if r.get('action')!='keep' else 'edit'),note=r.get('note'),problems=[{k:v for k,v in p.items() if k!='other_item'} for p in inp[(d,q)]['problems']],before=inp[(d,q)]['current']))
            if not same: by[d].append(r)
    wj(EV/'revisions.json',log);Ts=[]
    for d,it in sorted(by.items()):
        n=len(rounds(d));T=f'{d}r{n}';o=[s['qid'] for s in slots(d)];it.sort(key=lambda r:o.index(r['qid']));wj(WK/T/'draft.json',it)
        if build(T,it): Ts.append(T)
    for T in Ts: (WK/T/'out'/'mathcheck').mkdir(parents=True,exist_ok=True)
    print('math',json.dumps([T for T in Ts if (WK/T/'in'/'mathcheck'/'all.json').exists()]));print('changed',{d:len(v) for d,v in by.items()},'rounds',Ts)
def jobs(step,a):
    """prints the workflow arguments for whatever is still missing; small revision rounds are grouped"""
    R=lambda p:str(Path(p).relative_to(ROOT));J=[]
    if step in('pairs','revise'):
        d=WK/'pairs' if step=='pairs' else WK/'revise'/'in'
        for f in sorted(d.glob(a[0]+'-*.json')):
            if f.name.endswith('.out.json'): continue
            o=f.with_name(f.stem+'.out.json') if step=='pairs' else WK/'revise'/'out'/f.name
            if not o.exists(): J.append([step,[[f.stem,R(f),R(o)]]])
    else:
        for st in(['adjudicate'] if step=='adjudicate' else ['solve_a','solve_b','explain','mathcheck']):
            L=[]
            for T in a:
                if st=='mathcheck':
                    d=WK/T/'in'/'mathcheck';mm=[m.split()[-1] for m in missing(T) if ' mathcheck ' in m]
                    for b in mm: L.append((T,[f'{T} {b}',R(d/f'{b}.json'),R(WK/T/'out'/'mathcheck'/f'{b}.json'),R(WK/T/'out'/'mathcheck'/f'{b}.py')],len(rj(d/f'{b}.json'))))
                    (WK/T/'out'/'mathcheck').mkdir(parents=True,exist_ok=True)
                else:
                    if st=='adjudicate' and not rv.step_batches(T,st): continue
                    for b in rv.load_step(T,st)[2]:
                        i,o=rv.batch_paths(T,st,b);o.parent.mkdir(parents=True,exist_ok=True);L.append((T,[f'{T} {b}',R(i),R(o)],len(rj(i))))
            cur=[];n=0
            for T,x,k in L:
                if cur and n+k>(12 if st=='adjudicate' else 27): J.append([st,cur]);cur=[];n=0
                cur.append(x);n+=k
            if cur: J.append([st,cur])
    print(json.dumps(dict(jobs=J)))
from finalize import finalize
if __name__=='__main__':
    c,*a=sys.argv[1:]
    def ex(L):      # 101-110 -> DAY101 .. DAY110; '+' after a DAY adds its revision rounds
        o=[]
        for x in L:
            m=re.fullmatch(r'(\d+)-(\d+)(\+?)',x)
            for d in ([f'DAY{i}{m[3]}' for i in range(int(m[1]),int(m[2])+1)] if m else [x]): o+=rounds(d[:-1]) if d.endswith('+') else [d]
        return o
    a=ex(a)
    if c=='batches': [batches(d) for d in a]
    elif c=='prep': [prep(d) for d in a]
    elif c=='jobs': jobs(a[0],a[1:])
    elif c=='adjudicate': [adjudicate(T) for T in a]
    elif c=='missing': print([m for T in a for m in missing(T)] or 'all present')
    elif c=='pairs': pairs(a[1:],a[0])
    elif c=='decided': record_decisions()
    elif c=='problems': problems(a[1:],a[0])
    elif c=='split': split(a[0])
    elif c=='finalize': sys.exit(0 if all([finalize(d) for d in a]) else 1)
