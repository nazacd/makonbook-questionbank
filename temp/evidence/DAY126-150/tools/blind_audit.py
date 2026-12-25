"""blind_audit.py: reads the agents' transcripts and lists every file or command each blind role (solve_a, solve_b, exact) used.
Anything outside its prompt, its own input/output, figures and its own scratch code is reported."""
import json,glob,re,sys,collections
base=sys.argv[1] if len(sys.argv)>1 else '/root/.claude/projects/-home-user-makonbook-questionbank'
bad=[];n=collections.Counter();models=collections.defaultdict(collections.Counter)
for p in glob.glob(base+'/**/agent-*.jsonl',recursive=True):
    L=[json.loads(l) for l in open(p) if l.strip()];
    first=next((json.dumps(x.get('message',{}).get('content','')) for x in L if x.get('type')=='user'),'')
    m=re.search(r'Batch: (DAY\S+)\. Input: \S+ Output: work/\S+/out/(\w+)/x\.json',first)
    if not m: continue
    u,role=m.groups();n[role]+=1
    for x in L:
        if x.get('type')!='assistant': continue
        models[role][x['message'].get('model')]+=1
        if role=='explain': continue
        for c in x['message'].get('content',[]):
            if c.get('type')!='tool_use': continue
            s=json.dumps(c['input'])
            if re.search(r'author-(in|out)|/src/|in/explain|out/(explain|adjudicate|transcribe|%s)|briefs|plan\.json|adjudicate|exact-result|near\.json|DAY\d+/(questions|original)'%('solve_b|out/exact' if role=='solve_a' else 'solve_a|out/exact' if role=='solve_b' else 'solve_a|out/solve_b'),s): bad.append((role,u,s[:300]))
print('agents checked',dict(n));print('models that answered',{k:dict(v) for k,v in models.items()});print('violations',len(bad));[print(b) for b in bad]
