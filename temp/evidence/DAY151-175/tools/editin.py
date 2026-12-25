"""editin.py DAY.. : inputs for the final editor's check (current items with keys)"""
from common import *;import authored as A
by0=[a for a in sys.argv[1:] if a.startswith('DAY')]
for mt in(False,True):
  by={}
  for k,T in A.latest().items():
      if ('math' in k)==mt and k.split('/')[0] in by0:
          q=k.split('/')[1];v=A.view(T,q);x=dict(qid=q,skill=A.MAN[k]['skill'],passage=v['passage'],stem=v['stem'],choices=v['choices'],key=v['key'])
          if mt: x.update(accepted=v['accepted'],figures={'r2:'+i['key']:i['path'] for i in A.rv.source(T,q)['images'].values()})
          by.setdefault(k.split('/')[0],[]).append(x)
  for d,x in by.items(): wj(WK/'edit'/f"{d}{'-math' if mt else ''}.json",x)
  print(len(by),sum(map(len,by.values())))
