"""par94.py OP ARGS : parallel.py for DAY94-DAY100, without editing the shared script. The changes are in memory only:
- a DAY's source is taken from sources.json (explicit DAY -> PDF ID, reserves included), because catalog.csv has no Proposed DAY for these PDFs;
- screen accepts DAY63-DAY100 and writes overlap.csv only for the last DAY named: every earlier DAY (DAY1-62 baseline, DAY63-93 and earlier new DAYs) only joins the comparison pool."""
import sys,json
from pathlib import Path
base=Path(__file__).resolve()
while not (base/'parallel.py').exists(): base=base.parent
MAP=json.load(open(Path(__file__).resolve().parent/'sources.json'))
def load():
  s=(base/'parallel.py').read_text()
  for a,b in (("x['Proposed DAY']==test)","x['Source'][:6]==MAP[test])"),("'DAY(6[3-9]|7[0-9]|8[0-5])'","'DAY(6[3-9]|[789][0-9]|100)'")):
    assert s.count(a)==1,a;s=s.replace(a,b)
  a="  with (base/t/'overlap.csv').open('w',newline='') as f:"
  assert s.count(a)==1
  return s.replace(a,"  if t!=max(days,key=lambda t:int(t[3:])):\n   for v in lines(base/t/'questions.jsonl'):old[v['qid'].split('-')[0]].append((t+'/'+v['qid'],*sig(v)))\n   continue\n"+a)
if __name__=='__main__':
  sys.path.insert(0,str(base));f=str(base/'parallel.py');exec(compile(load(),f,'exec'),{'__name__':'__main__','__file__':f,'MAP':MAP})
