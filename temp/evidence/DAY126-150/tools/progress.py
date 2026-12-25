"""progress.py: writes PROGRESS.json, what is done per DAY and unit, and how to resume."""
import json,sys,io,contextlib,datetime
import finalize as F
A=F.A;r=A.r;out={};left=[]
for d in range(126,151):
    d=f'DAY{d}'
    with contextlib.redirect_stdout(io.StringIO()): L=F.latest(d)
    o=F.order(d);miss=[q for q in o if q not in L];pend=[q for q in o if q in L and L[q]['why']]
    un=[u for b in A.units(d) for u in A.rounds(b) if not list((A.W(u)/'out/explain').glob('*.json'))]
    out[d]=dict(verified=98-len(miss)-len(pend),pending_slots=pend,unreviewed_slots=miss,open_units=un,rewritten=sum(len(v['history'])>1 for v in L.values()),packaged=(r.ROOT/d/'audit.csv').exists());left+=un
r.write_json(A.HERE.parent/'PROGRESS.json',dict(updated=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),resume="Workflow({scriptPath:'temp/evidence/DAY126-150/tools/chain.workflow.js', args:{units:<open units>}}); units already taken in go in args.ready",open_units=left,days=out))
print({k:(v['verified'],len(v['open_units'])) for k,v in out.items()})
