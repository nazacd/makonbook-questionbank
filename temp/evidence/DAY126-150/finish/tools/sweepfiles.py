"""sweepfiles.py N : sweep inputs of round N, new items with one other batch at a time (b1 = DAY101-125, b2 = DAY151-175); from N=2 on, lines new since the previous round are starred"""
from common import *
n=int(sys.argv[1]);G={'a':('Linear','Systems'),'v':('Nonlinear','Equivalent')};out=[]
def part(l):
    s=l.split('[',1)[1];return 'a' if s.startswith(G['a']) else 'v' if s.startswith(G['v']) else 'g'
for b in('b1','b2'):
    F={'e':(WK/f'plan/digest-e-{b}.txt').read_text().split('\n')}
    for l in (WK/f'plan/digest-m-{b}.txt').read_text().split('\n'): F.setdefault('m'+part(l),[]).append(l)
    for k,L in F.items():
        c=0
        if n>1: o={l.lstrip('* ') for l in (WK/f'plan/sweepin-{k}-{b}-{n-1}.txt').read_text().split('\n')};L=[('* ' if l not in o else '')+l for l in L];c=sum(l.startswith('* ') for l in L)
        (WK/f'plan/sweepin-{k}-{b}-{n}.txt').write_text('\n'.join(L))
        if n==1 or c: out.append(f'{k}-{b}-{n}')
        print(k,b,len(L),c,sum(map(len,L)))
print(json.dumps(out))
