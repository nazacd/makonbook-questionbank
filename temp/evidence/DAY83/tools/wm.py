"""Watermarks: image sizes repeated on most pages whose content is identical everywhere (same bytes), so page photos of one size are kept."""
import hashlib
from collections import Counter
def marks(d):
  c=Counter();dig={}
  for p in d:
    for i in {(i[0],i[2:4]) for i in p.get_images()}:
      if i[0] not in dig: dig[i[0]]=hashlib.md5(d.xref_stream_raw(i[0])).hexdigest()
    for h in {dig[i[0]] for i in p.get_images()}: c[h]+=1
  soft={i[1] for p in d for i in p.get_images()}
  return {x for x,h in dig.items() if c[h]>=len(d)*.5 and x not in soft}
