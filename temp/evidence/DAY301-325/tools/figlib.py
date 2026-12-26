"""figlib.py : draws a figure spec as clean, editable SVG (only the tags tools/review.py allows).
spec["type"]: graph | bar | line | scatter | geometry | svg. See prompts/figures.md."""
import math,re
W,H=560,440
def esc(s): return str(s).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def fmt(v): return ('%g'%round(v,6)).replace('-','\u2212')
def T(x,y,s,size=16,anchor='middle',extra=''): return f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="{size}" text-anchor="{anchor}" fill="#111"{extra}>{esc(s)}</text>'
def L(x1,y1,x2,y2,w=1.5,c='#111',extra=''): return f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{c}" stroke-width="{w}"{extra}/>'
def wrap(b,w=W,h=H): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>\n'+'\n'.join(b)+'\n</svg>\n'
NS={k:getattr(math,k) for k in('sin','cos','tan','sqrt','exp','log','log10','pi','e','fabs')};NS['abs']=abs
def rng(a,b,s):
    n=int(math.floor((b-a)/s+1e-9));return [a+i*s for i in range(n+1)]
def axes(sp,num=True):
    x0,x1=sp['x'][:2];y0,y1=sp['y'][:2];xs=sp['x'][2] if len(sp['x'])>2 else 1;ys=sp['y'][2] if len(sp['y'])>2 else 1
    xl=sp.get('xlabel');yl=sp.get('ylabel');title=sp.get('title')
    l=74 if yl and yl!='y' else 44;t=(46 if title else 26);r=30;bt=64 if xl and xl!='x' else 36
    if x0<0: l=max(l,30) if yl and yl!='y' else 28
    if y0<0 and not(xl and xl!='x'): bt=26
    pw,ph=W-l-r,H-t-bt
    if sp.get('equal'):
        u=min(pw/(x1-x0),ph/(y1-y0));pw,ph=u*(x1-x0),u*(y1-y0);l+=(W-l-r-pw)/2
    X=lambda v:l+(v-x0)/(x1-x0)*pw;Y=lambda v:t+(y1-v)/(y1-y0)*ph
    b=[]
    if title: b.append(T(W/2,24,title,17,extra=' font-weight="bold"'))
    xt=[v for v in rng(math.ceil(x0/xs-1e-9)*xs,x1,xs)];yt=[v for v in rng(math.ceil(y0/ys-1e-9)*ys,y1,ys)]
    if sp.get('grid',True):
        b+=[L(X(v),Y(y0),X(v),Y(y1),1,'#d0d0d0') for v in xt]+[L(X(x0),Y(v),X(x1),Y(v),1,'#d0d0d0') for v in yt]
    ax=0 if x0<=0<=x1 else x0;ay=0 if y0<=0<=y1 else y0
    b+=[L(X(x0),Y(ay),X(x1)+8,Y(ay),2),L(X(ax),Y(y0),X(ax),Y(y1)-8,2)]
    b+=[f'<polygon points="{X(x1)+14:.1f},{Y(ay):.1f} {X(x1)+4:.1f},{Y(ay)-5:.1f} {X(x1)+4:.1f},{Y(ay)+5:.1f}" fill="#111"/>',f'<polygon points="{X(ax):.1f},{Y(y1)-14:.1f} {X(ax)-5:.1f},{Y(y1)-4:.1f} {X(ax)+5:.1f},{Y(y1)-4:.1f}" fill="#111"/>']
    if sp.get('numbers',True):
        nx=sp.get('xnum',xs);ny=sp.get('ynum',ys)
        near=lambda v,s:abs(v/s-round(v/s))<1e-6
        for v in xt:
            if near(v,nx) and not(abs(v)<1e-9 and y0<0): b.append(T(X(v),Y(ay)+18,fmt(v),14))
        for v in yt:
            if near(v,ny) and not(abs(v)<1e-9 and (x0<0 or y0==0 and ax==0 and False)): b.append(T(X(ax)-8,Y(v)+5,fmt(v),14,'end'))
        if x0<0 and y0<0: b.append(T(X(0)-9,Y(0)+17,'O',14,'end',' font-style="italic"'))
    if xl=='x' or not xl: b.append(T(min(X(x1)+20,W-8),Y(ay)-10,'x',16,extra=' font-style="italic"')) if xl!='' else None
    else: b.append(T((X(x0)+X(x1))/2,H-14,xl,15))
    if yl=='y' or not yl: b.append(T(X(ax)+16,Y(y1)-6,'y',16,extra=' font-style="italic"')) if yl!='' else None
    else: b.append(T(20,(Y(y0)+Y(y1))/2,yl,15,extra=f' transform="rotate(-90 20 {(Y(y0)+Y(y1))/2:.1f})"'))
    return [z for z in b if z],X,Y,(x0,x1,y0,y1)
def ev(e,x): return eval(re.sub(r'\^','**',e),{'__builtins__':{}},dict(NS,x=x))
def dash(d): return ' stroke-dasharray="7 5"' if d else ''
def graph(sp):
    b,X,Y,(x0,x1,y0,y1)=axes(sp)
    for r in sp.get('regions',[]):
        b.insert(0+1*bool(sp.get('title')),'<polygon points="'+' '.join(f'{X(p):.1f},{Y(q):.1f}' for p,q in r['points'])+'" fill="#bbbbbb" fill-opacity="0.55"/>')
    for c in sp.get('curves',[]):
        a,z=c.get('domain',[x0,x1]);n=600;seg=[];cur=[];prev=None
        def cl(p,q):   # crossing of the frame between an inside point p and an outside point q
            for _ in range(40):
                m=((p[0]+q[0])/2);v=ev(c['expr'],m)
                if y0<=v<=y1: p=(m,v)
                else: q=(m,v)
            return p
        for i in range(n+1):
            x=a+(z-a)*i/n
            try: v=ev(c['expr'],x);ok=not isinstance(v,complex) and v==v and abs(v)<1e9
            except (ValueError,ZeroDivisionError,OverflowError): ok=False;v=None
            ins=ok and y0-1e-9<=v<=y1+1e-9
            if ins:
                if not cur and prev and prev[1] is not None and not prev[2]: cur.append(cl((x,v),(prev[0],prev[1])))
                cur.append((x,v))
            elif cur:
                if ok and abs(v-cur[-1][1])<(y1-y0)*3: cur.append(cl(cur[-1],(x,v)))
                seg.append(cur);cur=[]
            prev=(x,v,ins) if ok else None
        if cur: seg.append(cur)
        for g in seg:
            if len(g)>1: b.append('<polyline points="'+' '.join(f'{X(p):.2f},{Y(q):.2f}' for p,q in g)+f'" fill="none" stroke="#111" stroke-width="2.6"{dash(c.get("dashed"))}/>')
    for s in sp.get('segments',[]):
        (p,q),(u,v)=s['points'][:2];b.append(L(X(p),Y(q),X(u),Y(v),2.6,extra=dash(s.get('dashed'))))
    for p in sp.get('points',[]):
        b.append(f'<circle cx="{X(p["at"][0]):.1f}" cy="{Y(p["at"][1]):.1f}" r="5" fill="{"#ffffff" if p.get("open") else "#111"}" stroke="#111" stroke-width="2"/>')
        if p.get('label'): dx,dy=p.get('offset',[10,-10]);b.append(T(X(p['at'][0])+dx,Y(p['at'][1])+dy,p['label'],15,'start' if dx>=0 else 'end'))
    for t in sp.get('labels',[]): b.append(T(X(t['at'][0]),Y(t['at'][1]),t['text'],15,t.get('anchor','middle'),' font-style="italic"' if t.get('italic') else ''))
    return wrap(b)
FILL=['#4d4d4d','#c4c4c4','#8a8a8a','#ececec']
def legend(b,names,line=False):
    x=70
    for i,n in enumerate(names):
        y=H-12
        if line: b.append(L(x,y-5,x+34,y-5,2.4,extra=dashes(i)));b.append(mark(i,x+17,y-5))
        else: b.append(f'<rect x="{x}" y="{y-13}" width="16" height="14" fill="{FILL[i]}" stroke="#111"/>')
        o=42 if line else 24;b.append(T(x+o,y,n,14,'start'));x+=o+22+8*len(n)
def dashes(i): return ['',' stroke-dasharray="8 5"',' stroke-dasharray="2 4"',' stroke-dasharray="10 4 2 4"'][i%4]
def mark(i,x,y):
    if i%3==0: return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#111"/>'
    if i%3==1: return f'<rect x="{x-5:.1f}" y="{y-5:.1f}" width="10" height="10" fill="#fff" stroke="#111" stroke-width="2"/>'
    return f'<polygon points="{x:.1f},{y-6:.1f} {x-6:.1f},{y+5:.1f} {x+6:.1f},{y+5:.1f}" fill="#888" stroke="#111"/>'
def two(s,n=13):
    out=[''];
    for w in str(s).split(): 
        if len(out[-1])+len(w)>n and out[-1]: out.append(w)
        else: out[-1]=(out[-1]+' '+w).strip()
    return out
def cat(sp,kind):
    se=sp['series'];ca=sp['categories'];y0,y1,ys=sp['y'];leg=len(se)>1 or sp.get('legend')
    l,r,t=78,20,48 if sp.get('title') else 24;n=len(ca);pw=W-l-r;step=pw/n
    lab=[two(c,max(6,int(step/8))) for c in ca];ml=max(map(len,lab));bt=22+17*ml+(24 if sp.get('xlabel') else 0)+(30 if leg else 0);ph=H-t-bt
    Y=lambda v:t+(y1-v)/(y1-y0)*ph;b=[]
    if sp.get('title'): b.append(T(W/2,24,sp['title'],min(17,int(W*1.75/max(1,len(sp['title'])))),extra=' font-weight="bold"'))
    for v in rng(y0,y1,ys): b+=[L(l,Y(v),W-r,Y(v),1,'#d0d0d0'),T(l-8,Y(v)+5,fmt(v),14,'end')]
    for i,c in enumerate(ca):
        cx=l+step*(i+.5)
        for j,x in enumerate(lab[i]): b.append(T(cx,Y(y0)+20+17*j,x,14))
        if kind=='bar':
            bw=min(54,step*.8/len(se))
            for j,s in enumerate(se):
                v=s['values'][i];x=cx-bw*len(se)/2+bw*j;b.append(f'<rect x="{x:.1f}" y="{Y(v):.2f}" width="{bw:.1f}" height="{Y(y0)-Y(v):.2f}" fill="{FILL[j]}" stroke="#111"/>')
    if kind=='line':
        for j,s in enumerate(se):
            P=[(l+step*(i+.5),Y(v)) for i,v in enumerate(s['values']) if v is not None]
            b.append('<polyline points="'+' '.join(f'{x:.1f},{y:.2f}' for x,y in P)+f'" fill="none" stroke="#111" stroke-width="2.4"{dashes(j)}/>');b+=[mark(j,x,y) for x,y in P]
    b+=[L(l,t,l,Y(y0),2),L(l,Y(y0),W-r,Y(y0),2)]
    if sp.get('ylabel'): b.append(T(22,(t+Y(y0))/2,sp['ylabel'],15,extra=f' transform="rotate(-90 22 {(t+Y(y0))/2:.1f})"'))
    if sp.get('xlabel'): b.append(T(l+pw/2,Y(y0)+20+17*ml+6,sp['xlabel'],15))
    if leg: legend(b,[s['name'] for s in se],kind=='line')
    return wrap(b)
def scatter(sp):
    b,X,Y,(x0,x1,y0,y1)=axes(sp)
    if sp.get('fit'):
        m,c=sp['fit'];a,z=sp.get('fit_domain',[x0,x1]);P=[(x,m*x+c) for x in(a,z)]
        def clip(p,q):
            for v in(y0,y1):
                if (p[1]-v)*(q[1]-v)<0 and not y0<=p[1]<=y1: p=((v-c)/m,v)
            return p
        P=[clip(P[0],P[1]),clip(P[1],P[0])];b.append(L(X(P[0][0]),Y(P[0][1]),X(P[1][0]),Y(P[1][1]),2.4))
    b+=[f'<circle cx="{X(p):.1f}" cy="{Y(q):.1f}" r="5" fill="#111"/>' for p,q in sp['data']]
    return wrap(b)
def geometry(sp):
    P=sp['points'];xs=[p[0] for p in P.values()];ys=[p[1] for p in P.values()]
    for c in sp.get('circles',[]): (cx,cy),r=P[c['center']],c['r'];xs+=[cx-r,cx+r];ys+=[cy-r,cy+r]
    m=60;u=min((W-2*m)/((max(xs)-min(xs)) or 1),(H-2*m)/((max(ys)-min(ys)) or 1))
    ox=(W-u*(max(xs)-min(xs)))/2;oy=(H-u*(max(ys)-min(ys)))/2
    X=lambda v:ox+(v-min(xs))*u;Y=lambda v:oy+(max(ys)-v)*u;q=lambda n:(X(P[n][0]),Y(P[n][1]));b=[]
    for s in sp.get('shade',[]): b.append('<polygon points="'+' '.join('%.1f,%.1f'%q(n) for n in s)+'" fill="#cfcfcf"/>')
    for c in sp.get('circles',[]): x,y=q(c['center']);b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{c["r"]*u:.2f}" fill="{"#cfcfcf" if c.get("shade") else "none"}" stroke="#111" stroke-width="2"{dash(c.get("dashed"))}/>')
    for e in sp.get('ellipses',[]): x,y=q(e['center']);b.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{e["rx"]*u:.2f}" ry="{e["ry"]*u:.2f}" fill="none" stroke="#111" stroke-width="2"{dash(e.get("dashed"))}/>')
    for s in sp.get('segments',[]):
        a,z=q(s[0]),q(s[1]);o=s[2] if len(s)>2 else {};b.append(L(*a,*z,2,extra=dash(o.get('dashed'))))
        d=math.hypot(z[0]-a[0],z[1]-a[1]) or 1;ux,uy=(z[0]-a[0])/d,(z[1]-a[1])/d
        for k,(p,sg) in enumerate(((z,1),(a,-1))):
            if o.get('arrow') in('both',['end','start'][k]): b.append(f'<polygon points="{p[0]+sg*ux*8:.1f},{p[1]+sg*uy*8:.1f} {p[0]-sg*ux*4-uy*5:.1f},{p[1]-sg*uy*4+ux*5:.1f} {p[0]-sg*ux*4+uy*5:.1f},{p[1]-sg*uy*4-ux*5:.1f}" fill="#111"/>')
        if o.get('ticks'):
            mx,my=(a[0]+z[0])/2,(a[1]+z[1])/2
            for i in range(o['ticks']): f=(i-(o['ticks']-1)/2)*6;b.append(L(mx+ux*f-uy*7,my+uy*f+ux*7,mx+ux*f+uy*7,my+uy*f-ux*7,1.6))
        if o.get('label'):
            side=o.get('side',1);b.append(T((a[0]+z[0])/2+uy*18*side,(a[1]+z[1])/2-ux*18*side+5,o['label'],16))
    for r in sp.get('right',[]):   # [vertex, a, b]
        v,a,c=map(q,r);k=14;da=math.hypot(a[0]-v[0],a[1]-v[1]);dc=math.hypot(c[0]-v[0],c[1]-v[1]);A=((a[0]-v[0])/da*k,(a[1]-v[1])/da*k);C=((c[0]-v[0])/dc*k,(c[1]-v[1])/dc*k)
        b.append(f'<polyline points="{v[0]+A[0]:.1f},{v[1]+A[1]:.1f} {v[0]+A[0]+C[0]:.1f},{v[1]+A[1]+C[1]:.1f} {v[0]+C[0]:.1f},{v[1]+C[1]:.1f}" fill="none" stroke="#111" stroke-width="1.6"/>')
    for g in sp.get('angles',[]):  # {at,from,to,label,r}
        v,a,c=q(g['at']),q(g['from']),q(g['to']);r=g.get('r',26);t1=math.atan2(a[1]-v[1],a[0]-v[0]);t2=math.atan2(c[1]-v[1],c[0]-v[0]);d=(t2-t1+math.pi)%(2*math.pi)-math.pi
        b.append(f'<path d="M {v[0]+r*math.cos(t1):.1f} {v[1]+r*math.sin(t1):.1f} A {r} {r} 0 0 {1 if d>0 else 0} {v[0]+r*math.cos(t2):.1f} {v[1]+r*math.sin(t2):.1f}" fill="none" stroke="#111" stroke-width="1.6"/>')
        if g.get('label'): tm=t1+d/2;R=r+g.get('gap',20);b.append(T(v[0]+R*math.cos(tm),v[1]+R*math.sin(tm)+5,g['label'],16))
    for n,o in (sp.get('names') or {}).items():
        x,y=q(n);cx,cy=X((min(xs)+max(xs))/2),Y((min(ys)+max(ys))/2)
        if o is True: d=math.hypot(x-cx,y-cy) or 1;o=[(x-cx)/d*20,(y-cy)/d*20]
        b.append(T(x+o[0],y+o[1]+5,n,17,extra=' font-style="italic"'))
    for n in sp.get('dots',[]): x,y=q(n);b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="#111"/>')
    for t in sp.get('labels',[]): b.append(T(X(t['at'][0]),Y(t['at'][1]),t['text'],16))
    if sp.get('note',True): b.append(T(W/2,H-12,'Note: Figure not drawn to scale.',14))
    return wrap(b)
def draw(sp):
    t=sp['type']
    if t=='svg': return sp['svg']
    return {'graph':graph,'bar':lambda s:cat(s,'bar'),'line':lambda s:cat(s,'line'),'scatter':scatter,'geometry':geometry}[t](sp)
