"""sweepfiles.py N : digest files for sweep N; from N=2 on, lines new since the previous sweep are starred"""
from common import *
n=int(sys.argv[1]);G={'a':('Linear','Systems'),'v':('Nonlinear','Equivalent')}
def part(l):
    s=l.split('[',1)[1]
    return 'a' if s.startswith(G['a']) else 'v' if s.startswith(G['v']) else 'g'
F={'e':(WK/'plan/digest-e.txt').read_text().split('\n')}
for l in (WK/'plan/digest-m.txt').read_text().split('\n'): F.setdefault('m'+part(l),[]).append(l)
for k,L in F.items():
    if n>1: o={l.lstrip('* ') for l in (WK/f'plan/sweepin-{k}{n-1}.txt').read_text().split('\n')};L=[('* ' if l not in o else '')+l for l in L]
    (WK/f'plan/sweepin-{k}{n}.txt').write_text('\n'.join(L));print(k,len(L),sum(l.startswith('* ') for l in L),sum(map(len,L)))
