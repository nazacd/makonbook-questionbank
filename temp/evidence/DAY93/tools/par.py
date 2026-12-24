"""par.py OP ARGS : parallel.py for DAY86-DAY93, without editing the shared script.
DAY86-93 are the PDFs that catalog.csv lists as DAY63-70 (those numbers were already taken by original practice tests).
Three things differ, all in memory: the catalog lookup (DAY86 -> DAY63 row, ...), the DAY range that screen accepts,
and screen writes overlap.csv only for the last DAY named (earlier DAYs just join the comparison pool, their files stay as committed)."""
import sys,runpy
from pathlib import Path
base=Path(__file__).resolve()
while not (base/'parallel.py').exists(): base=base.parent
MAP={f'DAY{d}':f'DAY{d-23}' for d in range(86,94)}
def load():
  s=(base/'parallel.py').read_text()
  for a,b in (("x['Proposed DAY']==test)","x['Proposed DAY']==MAP.get(test,test))"),("8[0-5])',t)","8[0-9]|9[0-3])',t)")):
    assert s.count(a)==1,a;s=s.replace(a,b)
  a="  with (base/t/'overlap.csv').open('w',newline='') as f:"
  assert s.count(a)==1
  return s.replace(a,"  if t!=max(days,key=lambda t:int(t[3:])):\n   for v in lines(base/t/'questions.jsonl'):old[v['qid'].split('-')[0]].append((t+'/'+v['qid'],*sig(v)))\n   continue\n"+a)
if __name__=='__main__':
  sys.path.insert(0,str(base));f=str(base/'parallel.py');exec(compile(load(),f,'exec'),{'__name__':'__main__','__file__':f,'MAP':MAP})
