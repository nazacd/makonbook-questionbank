"""lint.py FILE : checks authored drafts (format, slot, key letter, forms, figures, similarity) and draws their figures.
FILE is work/DAYxxx/draft/<batch>.json, or work/revise/<batch>.json whose items carry a "day"."""
import warnings;warnings.filterwarnings('ignore')
import pickle
from common import *
import review,figlib,screen
MAN=rj(EV/'manifest.json')
Q={'Words in Context':[r'Which choice completes the text with the most logical and precise word or phrase\?',r'As used in the text, what does the (word|phrase) “.+” most nearly mean\?'],
'Boundaries':[r'Which choice completes the text so that it conforms to the conventions of Standard English\?'],'Transitions':[r'Which choice completes the text with the most logical transition\?'],
'Inferences':[r'Which choice most logically completes the text\?'],'Rhetorical Synthesis':[r'The student wants to .+Which choice most effectively uses relevant information from the notes to accomplish this goal\?']}
Q['Form, Structure, and Sense']=Q['Boundaries']
def figure_svg(f): return figlib.draw(f['spec']) if f.get('spec') else f.get('svg') or ''
def run_check(r):
    import subprocess
    src='import math\nfrom sympy import *\nfrom math import gcd,factorial,isclose\nfrom fractions import Fraction\nimport sympy as sp\ncorrect=None;value=None\n'+str(r.get('check') or '')+'\nimport json as _j\nprint("\\n@@"+_j.dumps([None if correct is None else [str(z) for z in correct],None if value is None else (list(map(str,value)) if isinstance(value,(list,tuple,set)) else [str(value)])]))'
    try: p=subprocess.run([sys.executable,'-c',src],capture_output=True,text=True,timeout=40)
    except subprocess.TimeoutExpired: return dict(ok=False,error='timeout',got=None)
    if '@@' not in p.stdout: return dict(ok=False,error=p.stderr.strip()[-160:],got=None)
    a,v=json.loads(p.stdout.split('@@')[-1])
    if r.get('choices') is not None: return dict(ok=a==[r['key']],error='' if a is not None else 'set correct = [letters that satisfy the question]',got=a)
    if v is None: return dict(ok=False,error='set value = answer (or a list of all answers)',got=None)
    acc=r.get('accepted') or [];num=lambda z:z if review.parse_num(z) is not None else str(sp_float(z))
    return dict(ok=all(any(review.same_number(num(z),y) for y in acc) for z in v) and bool(v),error='',got=v)
def wrong_letters(r): return set(re.findall(r'^\W*(?:Choice )?([A-D])\b[^.:\n]{0,20}(?:fails|is wrong|is incorrect|:)',str(r.get('explanation') or ''),re.M))
def sp_float(z):
    import sympy;return float(sympy.sympify(z))
def check(r,slot):
    e=[];w=[]
    need={'qid','stem','key','explanation'}|({'check'} if 'math' in slot['module'] else set())
    if need-set(r): return [f'missing {need-set(r)}'],[]
    fk=set();
    for f in r.get('figures') or []:
        fk.add(f.get('name'))
        if f.get('kind') not in review.FIGURE_KINDS or not str(f.get('alt') or '').strip(): e.append('figure kind/alt')
        if (f.get('spec') or {}).get('type')=='bar' and f['spec'].get('y',[0])[0]!=0: e.append('a bar chart must start at 0 on the vertical axis; use another data range or a line graph')
        try: e+=review.svg_errors(figure_svg(f))
        except Exception as x: e.append(f'figure {f.get("name")}: spec error {type(x).__name__}: {x}')
    if slot['visual'] in('graph','geometry','scatterplot','chart','bar chart','line graph') and not fk: e.append(f"slot needs a figure ({slot['visual']})")
    m=re.search(r'\*\*Answer:\*\*\s*(.+?)\s*$',str(r.get('explanation') or ''))
    if not m or m[1].strip(' .*')!=str(r['key']): e.append(f"explanation must end with **Answer:** {r['key']}")
    e+=review.content_errors(r.get('explanation') or '','explanation',set())
    if 'math' in slot['module']:
        c=run_check(r)
        if c['error']: e.append('check code failed: '+c['error'])
        elif not c['ok']: e.append(f"check code gives {c['got']}, key is {r['key']}")
    if slot['type']=='mcq' and 'english' in slot['module'] and r['key'] in wrong_letters(r): e.append(f"the explanation rejects choice {r['key']}, but {r['key']} is the key: a choice is under the wrong letter")
    T={'stem':r['stem']}
    if r.get('passage'): T['passage']=r['passage']
    if slot['type']=='mcq':
        c=r.get('choices')
        if not isinstance(c,dict) or set(c)!=set('ABCD'): return e+['needs choices A-D'],w
        T.update({f'choice {k}':v for k,v in c.items()})
        if r['key']!=slot['key_letter']: e.append(f"key must be {slot['key_letter']}, is {r['key']}")
        n=[re.sub(r'\s+|\\[()]','',v) if 'math' in slot['module'] else re.sub(r'\s+',' ',v.strip()) for v in c.values()]
        if len(set(n))<4: e.append('duplicate choices')
        if 'english' in slot['module'] and slot['skill'] not in('Boundaries','Form, Structure, and Sense','Words in Context','Transitions'):
            L={k:len(v) for k,v in c.items()};o=[v for k,v in L.items() if k!=r['key']]
            if L[r['key']]>1.3*max(o): w.append('the key is much longer than every other choice')
            if L[r['key']]*1.3<min(o): w.append('the key is much shorter than every other choice')
        if 'math' in slot['module']:
            v=[review.parse_num(re.sub(r'\\[()]|[$,%]|\\%','',x).strip()) for x in c.values()]
            if all(x is not None for x in v) and v!=sorted(v) and v!=sorted(v,reverse=True): e.append('numeric choices are not in order')
    else:
        a=r.get('accepted') or []
        if r.get('choices') is not None: e.append('grid-in: choices must be null')
        if not a or any(review.parse_num(x) is None for x in a): e.append('accepted: list of numbers')
        elif str(r['key'])!=str(a[0]): e.append('key must equal accepted[0]')
        else:
            if any(len(x)>(6 if x.startswith('-') else 5) for x in a): e.append('an accepted form is too long for the grid (5 characters, 6 if negative)')
            fr=review.parse_num(a[0])
            if fr.denominator>1 and not any('/' in x for x in a) : w.append('list the fraction form too')
            if fr.denominator>1 and not any('.' in x for x in a) : w.append('list the decimal form(s) too')
    t2={k:(v or '').replace('](new:','](r2:') for k,v in T.items()}
    used=set()
    for k,v in t2.items():
        if not v.strip(): e.append(f'{k}: empty')
        e+=review.content_errors(v,k,fk);used|=review.refs(v)
        if '\t' in v or '\x0c' in v or '\x08' in v or '\r' in v: e.append(f'{k}: control character (a lost LaTeX backslash?)')
        if '$' in v and re.search(r'\$[^\d]',v): w.append(f'{k}: a $ that is not money')
        if 'english' in slot['module'] and re.search(r"(\w'\w|\"\w)",v): e.append(f'{k}: use curly quotes and apostrophes')
        if re.search(r'(?<!\\)\b(frac|sqrt)\{',v): e.append(f'{k}: LaTeX command without backslash')
    if 'english' in slot['module']:
        if any(re.search(r'”[.,](?!\w)',screen.IMG.sub('',v)) for v in t2.values()): e.append('a period or comma stands outside a closing quotation mark')
        pp=(r.get('passage') or '').rstrip()
        if pp.endswith('______') and slot['type']=='mcq' and not all(re.search(r'[.!?][”’]*$',c.strip()) for c in r['choices'].values()): e.append('the blank ends the passage, so every choice must end with a period (or put a period after the blank)')
    if fk-used: e.append(f'figures not placed: {fk-used}')
    s=slot['skill'];p=r.get('passage') or ''
    if 'english' in slot['module']:
        if not p: e.append('passage is empty')
        if s in Q and not any(re.fullmatch(x,r['stem'].strip(),re.S) for x in Q[s]): e.append(f'question line not in the standard form for {s}')
        if s in('Boundaries','Form, Structure, and Sense','Transitions','Inferences') and p.count('______')!=1: e.append('passage needs exactly one blank ______')
        if s=='Words in Context' and p.count('______')!=1 and '<u>' not in p: e.append('needs a blank or an underlined word')
        if s=='Rhetorical Synthesis' and not re.match(r'While researching a topic, a student has taken the following notes:\n\n- ',p): e.append('notes intro/bullets')
        if s=='Command of Evidence (Quantitative)' and '|--' not in p and not fk: e.append('needs a table or chart')
        if s=='Cross-Text Connections' and not('**Text 1**' in p and '**Text 2**' in p): e.append('needs Text 1 and Text 2')
        n=len(re.sub(r'^\|.*$','',screen.IMG.sub('',p),flags=re.M).split());lo,hi={'Boundaries':(20,85),'Form, Structure, and Sense':(18,85),'Transitions':(30,90),'Words in Context':(28,95),'Rhetorical Synthesis':(40,130),'Cross-Text Connections':(90,190)}.get(s,(35,165))
        if not lo<=n<=hi: w.append(f'passage has {n} words (usual {lo}-{hi})')
    else:
        if p: e.append('math: passage must be null')
        if 'table' in str(slot['visual']) and '|--' not in r['stem']: e.append('slot needs a table')
    if r.get('skill')!=s or r.get('domain')!=slot['domain'] or r.get('difficulty')!=slot['difficulty']: e.append('skill/domain/difficulty must equal the slot')
    return e,w
def index():
    p=WK/'index.pkl';src=max((WK/f'{n}.jsonl').stat().st_mtime for n in('corpus','corpus-original'))
    if p.exists() and p.stat().st_mtime>max(src,Path(screen.__file__).stat().st_mtime): return pickle.load(open(p,'rb'))
    ix=screen.Index(screen.load_corpus());ix.g=dict(ix.g);ix.ch=dict(ix.ch);ix.eq=dict(ix.eq);t=p.with_suffix('.tmp%d'%__import__('os').getpid());pickle.dump(ix,open(t,'wb'));t.replace(p);return ix
if __name__=='__main__':
    f=Path(sys.argv[1]).resolve();day0=next((x for x in f.parts if re.fullmatch(r'DAY\d+',x)),None)
    try: data=rj(f)
    except Exception as x: print('ERROR not valid JSON:',x);sys.exit(1)
    ix=index();mine={f"{r.get('day') or day0}/{r['qid']}":r for r in data};dr=screen.drafts(exclude=f);dr={k:v for k,v in dr.items() if k not in mine};dx=screen.Index({**dr,**mine})
    bf=f.parent.parent/'batches'/f.name;want=rj(bf) if bf.exists() else None;ne=0;figs=[]
    if want:
        miss=[s['qid'] for s in want if s['qid'] not in {r['qid'] for r in data}]
        if miss: print('ERROR missing slots',miss);ne+=1
    for k,r in mine.items():
        if k not in MAN: print('ERROR unknown slot',k);ne+=1;continue
        e,w=check(r,MAN[k])
        for x in e: print(f'ERROR {k}: {x}')
        for x in w: print(f'WARN {k}: {x}')
        ne+=len(e)
        for l,o,why in [h for h in ix.hits(k,r) if h[0]=='BLOCK'][:1]: print(f'SIMILAR {k}: {l} with older item {o} ({why})')
        for l,o,why in [h for h in dx.hits(k,r) if h[0]=='BLOCK'][:1]: print(f'SIMILAR {k}: {l} with another new item {o} ({why})')
        if not e:
            for g in r.get('figures') or []:
                o=f.parent/'png'/f'{f.stem}-{r["qid"]}-{g["name"]}.png';o.parent.mkdir(exist_ok=True);o.write_bytes(review.render_svg(figure_svg(g)));figs.append(o)
    for o in figs: print('FIGURE drawn:',o)
    import repeats
    for k,o,why in repeats.pairs({**dr,**mine},repeats.old()):
        if k in mine or o in mine: print(f'REPEAT {k if k in mine else o}: {why} as {o if k in mine else k}')
    print(f'{len(data)} items, {ne} errors')
