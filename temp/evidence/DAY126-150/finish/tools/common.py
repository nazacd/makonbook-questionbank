"""Shared paths and text helpers for the DAY126-150 authored batch."""
import json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[5]
EV=ROOT/'temp/evidence/DAY126-150/finish'
WK=ROOT/'work'
sys.path.insert(0,str(ROOT/'tools'))
DAYS=[f'DAY{d}' for d in range(126,151)]
def rows(p): return [json.loads(l) for l in open(p,encoding='utf-8') if l.strip()]
def rj(p): return json.load(open(p,encoding='utf-8'))
def wj(p,d):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
IMG=re.compile(r'!\[([^\]]*)\]\([^)]*\)')
def full(v,alt=False):
    s=((v.get('passage') or '')+' '+(v.get('stem') or v.get('question') or ''))
    return IMG.sub((lambda m:' '+m.group(1)+' ') if alt else '',s)
def norm(s): return ' '.join(re.findall(r'[a-z0-9]+',s.lower()))
def nn(s): return re.sub(r'[^a-z0-9./+\-=^]','',str(s).lower().replace('\\frac','').replace('\\dfrac','').replace('\\le ','<=').replace('\\leq','<='))
def mask(s): return re.sub(r'\d+(?:[.,]\d+)*','#',s)
def choices(v): return sorted(nn(c) for c in (v.get('choices') or {}).values())
