import json
from fractions import Fraction as F
out=[]
def mcq(q,res,m):
    t=[c for c in res if res[c]]
    out.append({"qid":q,"answer":t[0] if len(t)==1 else ("none" if not t else "multiple"),"choice_results":res,"method":m})
# m1-10: K=origin, W straight down; A and B must be on the horizontal ceiling above K.
# Directions measured in integer degrees from downward; search both sides for KA and KB.
cands=set()
for a in (128,-128):
    for b in range(-179,181):
        sep=abs(a-b)%360; sep=min(sep,360-sep)
        if sep==87 and abs(b)>90:  # B above K
            elev_b=abs(b)-90  # KB elevation above horizontal = angle ABK (alternate angles)
            ax_side=1 if a>0 else -1; bx_side=1 if b>0 else -1
            # angle at B between BA and BK: interior, obtuse if A and B on same side with B nearer
            if bx_side!=ax_side or abs(b)==180: ang=elev_b
            else:
                ang=elev_b if abs(b)<abs(a) else 180-elev_b
            cands.add(ang)
mcq("math-m1-10",{c:(v in cands) for c,v in {"A":93,"B":55,"C":38,"D":35}.items()},"direction search around K with A,B above K; angle ABK from ceiling geometry, candidates %s"%sorted(cands))
# m1-17
sin=F(15,17); cos2=1-sin**2
L=F(34)-F("8.5")
mcq("math-m1-17",{c:(v>=0 and v*v==L*L*cos2) for c,v in {"A":F(4),"B":F("7.5"),"C":F(12),"D":F(16)}.items()},"remaining length 34-8.5, horizontal d^2 = L^2(1-sin^2)")
print(json.dumps(out,indent=1))
