"""progress.py : progress.md with the state of every DAY and the next command, for resuming after an interruption"""
from common import *;import authored as A,datetime
out=[];nx=[]
B=[f'{m}-{h}' for m in('english-m1','english-m2','math-m1','math-m2') for h in 'ab']
for d in DAYS:
    miss=[b for b in B if not (WK/d/'draft'/f'{b}.json').exists()]
    if miss: st=f'{8-len(miss)}/8 drafts';nx.append((d,f'wf-author.js args {{"jobs":{json.dumps([[d,b] for b in miss])}}}'))
    elif not (WK/d/'manifest.json').exists(): st='drafted';nx.append((d,f'authored.py prep {d}; authored.py pairs <name> {d}'))
    else:
        m=[x for T in A.rounds(d) for x in A.missing(T)]
        if m: st=f'in review, {len(m)} outputs missing';nx.append((d,'authored.py jobs review '+' '.join(A.rounds(d))+'  -> wf-review.js'))
        elif not (EV/d/'status.json').exists(): st='reviewed';nx.append((d,'authored.py adjudicate / problems / split, then finalize '+d))
        else:
            s=rj(EV/d/'status.json');st=('IMPORT READY ' if s['import_ready'] else 'PENDING ')+str(s['risk'])+(f" pending {s['pending']}" if s['pending'] else '')
    out.append(f'| {d} | {st} |')
t=['# Progress, DAY126-150','',datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC'),'','| DAY | State |','|---|---|',*out,'','## Next steps','']+([f'- {d}: `{c}`' for d,c in nx] or ['- none'])
(EV/'progress.md').write_text('\n'.join(t)+'\n');print('\n'.join(out))
