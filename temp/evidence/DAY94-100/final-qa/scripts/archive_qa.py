"""archive_qa.py OUT.zip : seven packages, figures, evidence, checks and scripts, plus CHANGED-FILES.txt (against main) and SHA256SUMS."""
import sys,json,zipfile,hashlib,subprocess,re
from pathlib import Path
out=Path(sys.argv[1]);P=set();figs=set()
for d in range(94,101):
  P|={p for b in(f'DAY{d}',f'evidence/DAY{d}') for p in Path(b).rglob('*')}
  figs|={g['key'] for l in open(f'DAY{d}/questions.jsonl') for g in json.loads(l)['figures']}
P|=set(Path('evidence/DAY94-100').rglob('*'))|{Path('bulk_test.go.txt'),Path('parallel.py')}|{p for p in Path('tools').iterdir() if p.suffix=='.py'}
for f in figs: p=Path('figures')/Path(f).name;assert p.exists(),f;P.add(p)
P=sorted(p for p in P if p.is_file() and '__pycache__' not in str(p))
sec=[str(p) for p in P if p.suffix in('.json','.jsonl','.md','.csv','.py','.log','.txt','.html','.sh') and re.search(r'(gh[pousr]_[A-Za-z0-9]{20}|sk-ant-[a-z0-9]|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY-----|postgres(ql)?://\S+:\S+@)',p.read_text(errors='ignore'))]
ch=subprocess.run(['git','diff','--name-status','origin/main','HEAD'],capture_output=True,text=True).stdout
S=''.join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  temp/{p}\n" for p in P)+f"{hashlib.sha256(ch.encode()).hexdigest()}  CHANGED-FILES.txt\n"
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for p in P: z.write(p,'temp/'+str(p))
  z.writestr('CHANGED-FILES.txt',ch);z.writestr('SHA256SUMS',S)
with zipfile.ZipFile(out) as z:
  assert z.testzip() is None
  for l in z.read('SHA256SUMS').decode().splitlines(): h,n=l.split('  ',1);assert hashlib.sha256(z.read(n)).hexdigest()==h,n
print(out,len(P)+2,'files',len(figs),'figures',round(out.stat().st_size/1e6,1),'MB, changed files',len(ch.splitlines()),'possible credentials:',sec or 'none')
