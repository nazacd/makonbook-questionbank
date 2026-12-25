"""recent.py WORDS : short view of the rewrites of the running round that other writers have already finished, for one skill"""
from common import *
w=' '.join(sys.argv[1:]).lower();c=(WK/'revise'/'current').read_text().strip()
for p in sorted((WK/'revise'/'out').glob(c+'-*.json')):
    try: R=rj(p)
    except Exception: continue
    for r in R:
        if r.get('action')!='keep' and w in r['skill'].lower(): print(f"{r['day'][3:]}/{r['qid']} [{r['skill'][:28]}]",re.sub(r'\\s+',' ',full(r))[:230])
