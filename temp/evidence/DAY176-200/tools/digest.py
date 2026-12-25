"""digest.py : one line per current item, for the semantic sweep over the whole batch"""
from common import *;import authored as A,screen
E=[];M=[]
for k,T in A.latest().items():
    v=A.view(T,k.split('/')[1]);sk=A.MAN[k]['skill'];key=(v['choices'] or {}).get(v['key'],v['key']) or ''
    if 'english' in k:
        t=re.sub(r'\s+',' ',re.sub(r'^\|.*$','',screen.IMG.sub('',v['passage']),flags=re.M).replace('While researching a topic, a student has taken the following notes:','NOTES').replace('**','')).split()
        E.append(f"{k[3:].replace('english','e')} [{sk}] {' '.join(t[:26])} => {' '.join(key.split()[:8])}")
    else: M.append(f"{k[3:].replace('math','m')} [{sk[:28]}] {re.sub(chr(92)+'s+',' ',screen.IMG.sub(lambda m:'(FIG '+m.group(1)[:70]+')',v['stem']))[:240]} => {key}")
if 'with-earlier' in sys.argv:
    for d in range(101,126):
        for r in rows(ROOT/f'DAY{d}/questions.jsonl'):
            q=r['qid'];key=(r['choices'] or {}).get(r['key'],r['key'])
            if 'english' in q: E.append(f"{d}/{q.replace('english','e')} [{r['tags']['skill']}] {' '.join(re.sub(r'[*|_-]{2,}',' ',re.sub(r'^\|.*$','',screen.IMG.sub('',r['passage']),flags=re.M).replace('While researching a topic, a student has taken the following notes:','NOTES')).split()[:16])}")
            else: M.append(f"{d}/{q.replace('math','m')} [{r['tags']['skill'][:28]}] {re.sub(chr(92)+'s+',' ',screen.IMG.sub('(FIG)',r['stem']))[:170]} => {key}")
if 'with-peer' in sys.argv:
    for p in sorted((WK/'peer').glob('DAY*.questions.jsonl')):
        d=p.name[3:6]
        for r in rows(p):
            q=r['qid'];c=(r.get('fix') or {}).get('changes') or {};key=(r['choices'] or {}).get(r['key'],r['key'])
            if 'english' in q: E.append(f"* {d}/{q.replace('english','e')} [{r['tags']['skill']}] {' '.join(re.sub(r'[*|_-]{2,}',' ',re.sub(r'^\|.*$','',screen.IMG.sub('',r['passage'] or ''),flags=re.M).replace('While researching a topic, a student has taken the following notes:','NOTES')).split()[:26])} => {' '.join(str(key).split()[:8])}")
            else: M.append(f"* {d}/{q.replace('math','m')} [{r['tags']['skill'][:28]}] {screen.IMG.sub('(FIG)',r['stem'])[:240]} => {key}")
E=[re.sub(r'\s+',' ',l) for l in E];M=[re.sub(r'\s+',' ',l) for l in M]
(WK/'plan/digest-e.txt').write_text('\n'.join(E));(WK/'plan/digest-m.txt').write_text('\n'.join(M));print(len(E),len(M))
