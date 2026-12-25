"""takeover.py : converts the parallel session's saved state (work/peerstate/work) into this pipeline: newest version of every slot,
its blind solves, explanation, adjudication, critic and exact-computation results, and the rewrite requests that were still open."""
import re,sys;from common import *
S=WK/'peerstate/work';PL={p['id']:p for p in rj(S/'batch/plan.json')}
U=[f'{m}-{h}' for m in('english-m1','english-m2','math-m1','math-m2') for h in 'ab']
def chain(d,b):
    u=f'{d}.{b}';k=0
    while (S/u/'author-out.json').exists(): yield u;k+=1;u=f'{d}.{b}.r{k}'
def newest():
    L={}
    for d in DAYS:
        for b in U:
            for u in chain(d,b):
                for x in rj(S/u/'author-out.json'):
                    if (S/u/'src'/f"{x['qid']}.json").exists(): L[f"{d}/{x['qid']}"]=(u,x)
    return L
def out(u,s):
    p=S/u/'out'/s/'x.json'
    try: return {x['qid']:x for x in rj(p)}
    except Exception: return {}
def adj(u): return {x['qid']:x for p in sorted((S/u/'out/adjudicate').glob('*.json')) for x in rj(p)} if (S/u/'out/adjudicate').exists() else {}
def curly(t):
    """straight quotes and apostrophes to typographic ones, outside math and figure references; wording is untouched"""
    if not isinstance(t,str): return t
    o=[]
    for i,z in enumerate(re.split(r'(\\\(.*?\\\)|\\\[.*?\\\]|\]\([^)]*\))',t,flags=re.S)):
        if i%2==0:
            z=re.sub(r'(^|[\s(\[\u2014\u2013*_>/|\u201c-])"',lambda m:m[1]+'\u201c',z);z=z.replace('"','\u201d')
            z=re.sub(r"(^|[\s(\[\u2014\u2013*_>/|\u201c-])'(?=\d0s)",lambda m:m[1]+'\u2019',z);z=re.sub(r"(^|[\s(\[\u2014\u2013*_>/|\u201c-])'",lambda m:m[1]+'\u2018',z);z=z.replace("'",'\u2019')
        o.append(z)
    return ''.join(o)
def main():
    L=newest();print(len(L),'slots found; missing',[k for k in PL if k not in L][:5]);man={};M={}
    for k,p in PL.items():
        u,_=L[k];s=rj(S/u/'src'/f"{p['qid']}.json")
        man[k]=dict(day=p['day'],qid=p['qid'],number=p['number'],module=p['module'],domain=p['domain'],skill=p['skill'],difficulty=p['difficulty'],type=s['type'],key_letter=p['key_letter'],visual=None,csv_id=s['csv_id'],design_seed=p['seed'],territory=p['context'])
    wj(EV/'manifest.json',man);import review as rv
    first={};stat={};open_=[];note=[]
    for d in DAYS:
        items=[];ev={s:{} for s in('solve_a','solve_b','explain','mathcheck','adjudicate')};fst=[]
        for k in [k for k in PL if PL[k]['day']==d]:
            q=PL[k]['qid'];u,a=L[k];t=out(u,'transcribe')[q];s=rj(S/u/'src'/f'{q}.json');figs=[];tx=[t['passage'],t['stem'],dict(t['choices']) if t['choices'] else None]
            def sub(z,o,n): return z.replace(o,n) if isinstance(z,str) else z
            for i,f in enumerate(t['figures'],1):
                path=next(Path(x['path']) for x in s['images'].values() if x['key']==f['key']);svg=(S/u/'images'/path.name).with_suffix('.svg').read_text(encoding='utf-8');n=f'fig{i}'
                figs.append(dict(name=n,kind=f['kind'],alt=f['alt'],svg=svg));o,z=f"](r2:{f['key']})",f'](new:{n})'
                tx[0]=sub(tx[0],o,z);tx[1]=sub(tx[1],o,z)
                if tx[2]: tx[2]={c:sub(v,o,z) for c,v in tx[2].items()}
            grid=s['type']=='grid_in';acc=s['bank_accepted'] if grid else []
            raw=json.dumps(tx,ensure_ascii=False)
            tx=[curly(tx[0]),curly(tx[1]),{c:curly(v) for c,v in tx[2].items()} if tx[2] else None]
            if raw!=json.dumps(tx,ensure_ascii=False): note.append(dict(id=k,change='straight quotes and apostrophes made typographic'))
            if (tx[0] or '').rstrip().endswith('______') and tx[2] and not any(re.search(r'[.!?][”’]*$',v.strip()) for v in tx[2].values()): tx[0]=tx[0].rstrip()+'.';note.append(dict(id=k,change='period added after the final blank'))
            if grid and any(len(z)>(6 if z.startswith('-') else 5) for z in acc): acc=[z for z in acc if len(z)<=(6 if z.startswith('-') else 5)];note.append(dict(id=k,change='accepted forms that do not fit the grid removed'))
            for z in figs: z['alt']=curly(z['alt'])
            items.append(dict(qid=q,passage=tx[0],stem=tx[1],choices=tx[2],key=str(acc[0]) if grid else s['bank_key'],accepted=acc,figures=figs,rationale=a.get('explanation') or '',distractors=a.get('traps') or {},skill=PL[k]['skill'],domain=PL[k]['domain'],difficulty=PL[k]['difficulty'],peer_unit=u))
            for st in('solve_a','solve_b','explain'):
                x=out(u,st).get(q)
                if x: ev[st][q]=x
            x=adj(u).get(q)
            if x: ev['adjudicate'][q]=x
            if 'math' in q:
                x=out(u,'exact').get(q);er=(rj(S/u/'exact-result.json') if (S/u/'exact-result.json').exists() else {}).get(q)
                if x and er:
                    one=str(er[0]);ev['mathcheck'][q]=dict(qid=q,answer=one,choice_results=None if grid else {c:c==one for c in 'ABCD'},all_answers=[one] if grid else None,method=f"{er[1]}: {x.get('note')}",code=x.get('code'))
            r=S/u/'rewrite.json'
            if r.exists() and q in rj(r): open_.append(dict(id=k,unit=u,reason=rj(r)[q]))
            u0=f"{d}.{PL[k]['batch']}";f0=next(x for x in rj(S/u0/'author-out.json') if x['qid']==q);z=out(u0,'transcribe').get(q) or {}
            fst.append(dict(qid=q,passage=re.sub(r'\]\(r2:[^)]*\)','](figure)',z.get('passage') or f0.get('passage') or '') or None,stem=re.sub(r'\]\(r2:[^)]*\)','](figure)',z.get('stem') or f0['stem']),choices=z.get('choices',f0.get('choices')),key=str(f0['answer']),accepted=[],figures=[]))
        wj(WK/d/'takeover-items.json',items);wj(WK/d/'takeover-evidence.json',ev);wj(EV/d/'authored-first.json',fst);stat[d]={s:len(v) for s,v in ev.items()}
        # critic verdicts on exactly this version
        seen={};
        for p in (S/f'{d}.critic').glob('*-in*.json') if (S/f'{d}.critic').exists() else []:
            o=p.with_name(p.name.replace('-in','-out'))
            if not o.exists(): continue
            V={x['qid']:x for x in rj(o)}
            for x in rj(p):
                if x['qid'] in V and L[f"{d}/{x['qid']}"][0]==x['unit']: seen[x['qid']]=V[x['qid']]
        wj(WK/d/'takeover-critic.json',seen);stat[d]['critic']=len(seen);stat[d]['critic_fix']=sum(v['verdict']=='fix' for v in seen.values())
    wj(WK/'takeover-open.json',open_);wj(EV/'mechanical-changes.json',note);print(len(note),'mechanical changes')
    for d,v in stat.items(): print(d,v)
    print(len(open_),'open rewrite requests');[print(' ',o['id'],o['unit'],str(o['reason'])[:170]) for o in open_[:60]]
if __name__=='__main__': main()
