"""blind_audit.py TRANSCRIPT_DIR : lists every file a blind solver or the computation checker touched, and flags any that could hold keys"""
import glob
from common import *
from collections import Counter
base=sys.argv[1];C=Counter();bad=[]
for f in glob.glob(base+'/**/agent-*.jsonl',recursive=True):
    L=[]
    for l in open(f,encoding='utf-8'):
        try: L.append(json.loads(l))
        except ValueError: pass
    first=''
    for x in L[:4]:
        m=x.get('message') or {};c=m.get('content')
        if m.get('role')=='user': first+=c if isinstance(c,str) else ' '.join(y.get('text','') for y in c if isinstance(y,dict))
    role='solve' if 'tools/prompts/solve.md' in first else 'compute' if 'prompts/mathcheck.md' in first else None
    if not role: continue
    C[role+' agents']+=1
    for x in L:
        for y in ((x.get('message') or {}).get('content') or []):
            if isinstance(y,dict) and y.get('type')=='tool_use':
                i=y.get('input') or {};s=json.dumps({k:v for k,v in i.items() if k not in('content','description')});C[f"{role}: {y['name']}"]+=1
                if re.search(r'draft|/seeds|authored-first|in/explain|out/explain|/src/|in/adjudicate|manifest\.json|batches/|revise|questions\.jsonl|work/edit|digest|transcribe',s) or (role=='solve' and y['name']=='Read' and re.search(r'/out/',s)): bad.append((role,f.split('/')[-1],y['name'],[s[max(0,m.start()-50):m.end()+30] for m in re.finditer(r'draft|/seeds|authored-first|in/explain|out/explain|/src/|in/adjudicate|manifest|batches/|revise|questions.jsonl|work/edit|digest|transcribe',s)]))
print(dict(C));print(len(bad),'suspicious accesses')
for b in bad[:25]: print(b)
