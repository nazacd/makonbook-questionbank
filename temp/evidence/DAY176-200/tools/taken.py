"""taken.py word word .. : how many older bank items and new items already use a subject (all words, prefix match). Prints counts and planned subjects, never question text."""
import sys;from common import *;import screen
if sys.argv[1]=='-f':      # file with one line per subject: "<slot id> <word> <word>"; prints only the taken ones
    C={k.split('#')[0]:'' for k in ()};B=[(k.split('#')[0],screen.body(v)) for k,v in screen.load_corpus().items()]
    for l in open(sys.argv[2]):
        z=l.split();r=[re.compile(r'\b'+re.escape(x.lower())) for x in z[1:]]
        h={k for k,t in B if r and all(q.search(t) for q in r)}
        if h: print('TAKEN',l.strip(),len(h),'items',sorted(h)[:3])
    print('checked');sys.exit()
w=[x.lower() for x in sys.argv[1:]]
hit=lambda t:all(re.search(r'\b'+re.escape(x),t) for x in w)
o={k.split('#')[0] for k,v in screen.load_corpus().items() if hit(screen.body(v))}
n=[k for k,v in screen.drafts().items() if hit(screen.body(v))]
s=[l for l in (WK/'plan/topics.txt').read_text().splitlines() if hit(l.lower())]
print(f'{len(o)} older items, {len(n)} new items mention all of {w}.',('Planned subjects: '+' | '.join(s[:8])) if s else 'No planned subject.')
print('TAKEN: choose another subject' if len(o)+len(n)+len(s)>1 else 'free')
