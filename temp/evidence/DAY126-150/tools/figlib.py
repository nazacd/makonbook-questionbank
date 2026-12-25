"""figlib.py: exact SVG figures for authored questions (coordinates are computed, never eyeballed).
Every constructor returns an object with .svg(). Colours are black/gray so figures read like the SAT's."""
import math
from html import escape
F='font-family="sans-serif"'
def n(v): return f'{v:.2f}'.rstrip('0').rstrip('.') if isinstance(v,float) else str(v)
def lab(v):
    v=round(v,6); s=f'{int(v):,}' if v==int(v) else f'{v:g}'
    return s.replace('-','−')
class Canvas:
    def __init__(s,w,h): s.w,s.h,s.e=w,h,[]
    def line(s,x1,y1,x2,y2,sw=1.5,dash=None,c='#111'): s.e.append(f'<line x1="{n(float(x1))}" y1="{n(float(y1))}" x2="{n(float(x2))}" y2="{n(float(y2))}" stroke="{c}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def text(s,x,y,t,size=15,anchor='middle',italic=False,rot=None,bold=False):
        s.e.append(f'<text x="{n(float(x))}" y="{n(float(y))}" {F} font-size="{size}" text-anchor="{anchor}" fill="#111"'+(' font-style="italic"' if italic else '')+(' font-weight="bold"' if bold else '')+(f' transform="rotate({rot} {n(float(x))} {n(float(y))})"' if rot is not None else '')+f'>{escape(str(t))}</text>')
    def poly(s,pts,fill='none',sw=2,close=False,dash=None,c='#111',op=1):
        s.e.append(f'<{"polygon" if close else "polyline"} points="'+' '.join(f'{n(float(x))},{n(float(y))}' for x,y in pts)+f'" fill="{fill}" fill-opacity="{op}" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def circle(s,x,y,r,fill='none',sw=2,c='#111'): s.e.append(f'<circle cx="{n(float(x))}" cy="{n(float(y))}" r="{n(float(r))}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')
    def rect(s,x,y,w,h,fill='#fff',sw=1.2): s.e.append(f'<rect x="{n(float(x))}" y="{n(float(y))}" width="{n(float(w))}" height="{n(float(h))}" fill="{fill}" stroke="#111" stroke-width="{sw}"/>')
    def svg(s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}"><rect x="0" y="0" width="{s.w}" height="{s.h}" fill="#ffffff"/>'+''.join(s.e)+'</svg>'
def wrap(t,k):
    out=[''];
    for w in str(t).split():
        if len(out[-1])+len(w)+1>k and out[-1]: out.append(w)
        else: out[-1]=(out[-1]+' '+w).strip()
    return out

class XY:
    """xy-plane. XY(xmin,xmax,ymin,ymax,step=1,label=None). step/ystep = gridline spacing; label/ylabel_every = number every k gridlines."""
    def __init__(s,xmin,xmax,ymin,ymax,step=1,ystep=None,every=None,yevery=None,size=420,xname='x',yname='y',xtitle=None,ytitle=None,grid=True):
        ystep=ystep or step; s.b=(xmin,xmax,ymin,ymax); nx=(xmax-xmin)/step; ny=(ymax-ymin)/ystep
        assert nx<=26 and ny<=26,'too many gridlines: raise step'
        q=xmin>=0 and ymin>=0; L=64 if (q or ytitle) else 26; B=58 if (q or xtitle) else 26; R=30;Tt=30
        eq=abs(step-ystep)<1e-9 and not q; W=size; H=size*(ymax-ymin)/(xmax-xmin) if eq else size*0.8
        if H>500: W*=500/H;H=500
        s.L,s.Tt,s.W,s.H=L,Tt,W,H; s.c=Canvas(int(L+W+R),int(Tt+H+B)); c=s.c; X,Y=s.X,s.Y
        if grid:
            for i in range(int(round(nx))+1): v=xmin+i*step; c.line(X(v),Tt,X(v),Tt+H,0.8,c='#c4c4c4')
            for i in range(int(round(ny))+1): v=ymin+i*ystep; c.line(L,Y(v),L+W,Y(v),0.8,c='#c4c4c4')
        ax=min(max(0,xmin),xmax); ay=min(max(0,ymin),ymax)
        c.line(L-4,Y(ay),L+W+12,Y(ay),1.8); c.line(X(ax),Tt+H+4,X(ax),Tt-12,1.8)
        c.poly([(L+W+18,Y(ay)),(L+W+8,Y(ay)-5),(L+W+8,Y(ay)+5)],fill='#111',close=True,sw=0); c.poly([(X(ax),Tt-18),(X(ax)-5,Tt-8),(X(ax)+5,Tt-8)],fill='#111',close=True,sw=0)
        every=every or max(1,math.ceil(nx/12)); yevery=yevery or max(1,math.ceil(ny/12))
        for i in range(int(round(nx))+1):
            v=xmin+i*step
            if round(v/step)%every==0 and not(abs(v)<1e-9 and not q): c.text(X(v),Y(ay)+18,lab(v),14)
        for i in range(int(round(ny))+1):
            v=ymin+i*ystep
            if round(v/ystep)%yevery==0 and not(abs(v)<1e-9 ): c.text(X(ax)-7,Y(v)+5,lab(v),14,'end')
        if not q: c.text(X(ax)-8,Y(ay)+17,'O',14,'end',True)
        elif ymin==0: c.text(X(ax)-7,Y(0)+5,'0',14,'end') if xmin!=0 else None
        if xtitle: c.text(L+W/2,Tt+H+46,xtitle,15)
        elif xname: c.text(L+W+22 if L+W+22<c.w-4 else c.w-8,Y(ay)-9,xname,16,italic=True)
        if ytitle: c.text(18,Tt+H/2,ytitle,15,rot=-90)
        elif yname: c.text(X(ax)+13,Tt-8,yname,16,italic=True)
    def X(s,v): return s.L+(v-s.b[0])/(s.b[1]-s.b[0])*s.W
    def Y(s,v): return s.Tt+(s.b[3]-v)/(s.b[3]-s.b[2])*s.H
    def curve(s,f,a=None,b=None,dash=None,sw=2.4,N=600):
        a=s.b[0] if a is None else a; b=s.b[1] if b is None else b; run=[];lo,hi=s.b[2],s.b[3]
        def flush():
            if len(run)>1: s.c.poly([(s.X(x),s.Y(y)) for x,y in run],sw=sw,dash=dash)
            run.clear()
        pv=None
        for i in range(N+1):
            x=a+(b-a)*i/N
            try: y=f(x); y=None if isinstance(y,complex) or y!=y else y
            except (ZeroDivisionError,ValueError,OverflowError): y=None
            if y is not None and lo-1e-9<=y<=hi+1e-9:
                if not run and pv is not None and abs(pv[1]-y)<(hi-lo)*2:
                    e=hi if pv[1]>hi else lo; t=(e-pv[1])/(y-pv[1]) if y!=pv[1] else 0; run.append((pv[0]+t*(x-pv[0]),e))
                run.append((x,y))
            else:
                if run and y is not None and abs(run[-1][1]-y)<(hi-lo)*2:
                    p=run[-1]; e=hi if y>hi else lo; t=(e-p[1])/(y-p[1]); run.append((p[0]+t*(x-p[0]),e))
                flush()
            pv=(x,y) if y is not None else None
        flush(); return s
    def line(s,m,b,**k): return s.curve(lambda x:m*x+b,**k)
    def vline(s,x,dash=None): s.c.line(s.X(x),s.Tt,s.X(x),s.Tt+s.H,2.4,dash); return s
    def seg(s,p,q,dash=None,sw=2.4): s.c.line(s.X(p[0]),s.Y(p[1]),s.X(q[0]),s.Y(q[1]),sw,dash); return s
    def pt(s,x,y,label=None,dx=9,dy=-9,open=False,r=4.5): s.c.circle(s.X(x),s.Y(y),r,'#fff' if open else '#111',1.8); label and s.c.text(s.X(x)+dx,s.Y(y)+dy,label,15,'start' if dx>=0 else 'end'); return s
    def pts(s,P): [s.pt(x,y) for x,y in P]; return s
    def shade(s,poly): s.c.e.insert(0,''); s.c.poly([(s.X(x),s.Y(y)) for x,y in poly],fill='#888',close=True,sw=0,op=.35); return s
    def circ(s,h,k,r): s.c.poly([(s.X(h+r*math.cos(t*math.pi/180)),s.Y(k+r*math.sin(t*math.pi/180))) for t in range(0,361,2)]); return s
    def text(s,x,y,t,italic=False,size=15): s.c.text(s.X(x),s.Y(y),t,size,italic=italic); return s
    def svg(s): return s.c.svg()

FILLS=['#4d4d4d','#c9c9c9','#ffffff','#8c8c8c']
class Chart:
    """Bar or line chart: Chart(cats, {'series':[values]}, ytitle, xtitle, ymax, ystep, kind='bar'|'line', title=None)."""
    def __init__(s,cats,series,ytitle,xtitle='',ymax=None,ystep=None,kind='bar',title=None,ymin=0,w=640,h=430):
        c=s.c=Canvas(w,h); ns=list(series); L=82;Tt=(34 if title else 14)+(28 if len(ns)>1 else 0);k=max(8,int((w-L-20)/len(cats)/8)); ml=max(len(wrap(x,k)) for x in cats);B=26+18*ml+(26 if xtitle else 0);W=w-L-20;H=h-Tt-B
        assert ymax and ystep,'give ymax and ystep'
        Y=lambda v:Tt+H*(ymax-v)/(ymax-ymin)
        if title: c.text(w/2,22,title,16,bold=True)
        i=0
        while ymin+i*ystep<=ymax+1e-9: v=ymin+i*ystep;c.line(L,Y(v),L+W,Y(v),0.8,c='#c4c4c4');c.text(L-8,Y(v)+5,lab(v),14,'end');i+=1
        g=W/len(cats)
        for x in series.values():
            assert len(x)==len(cats)
            for v in x: assert ymin<=v<=ymax,'value outside axis'
        if kind=='bar':
            bw=min(64,g*.74/len(ns))
            for a in range(len(cats)):
                for b,m in enumerate(ns): x0=L+g*(a+.5)+(b-len(ns)/2)*bw; v=series[m][a]; c.rect(x0,Y(v),bw,Y(ymin)-Y(v),FILLS[b])
        else:
            for b,m in enumerate(ns):
                P=[(L+g*(a+.5),Y(v)) for a,v in enumerate(series[m])]; c.poly(P,sw=2.4,dash=[None,'7 5','2 4','12 4 2 4'][b])
                for p in P: c.circle(*p,4.5,['#111','#fff','#999','#ddd'][b],1.6)
        c.line(L,Tt,L,Tt+H,1.8);c.line(L,Tt+H,L+W,Tt+H,1.8)
        for a,x in enumerate(cats):
            for j,t in enumerate(wrap(x,k)): c.text(L+g*(a+.5),Tt+H+20+17*j,t,14)
        if xtitle: c.text(L+W/2,h-10,xtitle,15)
        c.text(22,Tt+H/2,ytitle,15,rot=-90)
        if len(ns)>1:
            tot=sum(38+8.2*len(m) for m in ns); x=max(6,(w-tot)/2); y=Tt-16
            for b,m in enumerate(ns):
                if kind=='bar': c.rect(x,y-12,16,13,FILLS[b])
                else: c.line(x-4,y-5,x+20,y-5,2.4,[None,'7 5','2 4','12 4 2 4'][b]); c.circle(x+8,y-5,4,['#111','#fff','#999','#ddd'][b],1.6)
                c.text(x+24,y,m,14,'start'); x+=38+8.2*len(m)
    def svg(s): return s.c.svg()
def hist(edges,counts,xtitle,ytitle='Frequency',ymax=None,ystep=1,w=560,h=390):
    c=Canvas(w,h);L,Tt,B=66,14,62;W=w-L-24;H=h-Tt-B;ymax=ymax or max(counts);Y=lambda v:Tt+H*(1-v/ymax);X=lambda v:L+W*(v-edges[0])/(edges[-1]-edges[0]);v=0
    while v<=ymax+1e-9: c.line(L,Y(v),L+W,Y(v),.8,c='#c4c4c4');c.text(L-8,Y(v)+5,lab(v),14,'end');v+=ystep
    for a,b,k in zip(edges,edges[1:],counts): c.rect(X(a),Y(k),X(b)-X(a),Y(0)-Y(k),'#bdbdbd')
    for e in edges: c.text(X(e),Tt+H+20,lab(e),14)
    c.line(L,Tt,L,Tt+H,1.8);c.line(L,Tt+H,L+W,Tt+H,1.8);c.text(L+W/2,h-12,xtitle,15);c.text(20,Tt+H/2,ytitle,15,rot=-90);return c
def dotplot(rows,xmin,xmax,step,xtitle,w=560):
    """rows: {'title or empty': {value: count}} ; stacked dot plots on the same scale."""
    mx=max(max(r.values()) for r in rows.values());hh=mx*17+64;c=Canvas(w,int(hh*len(rows)+26));L=40;W=w-80;X=lambda v:L+W*(v-xmin)/(xmax-xmin)
    for i,(t,r) in enumerate(rows.items()):
        y=hh*(i+1)-26; t and c.text(w/2,y-mx*17-16,t,15,bold=True); c.line(L-12,y,L+W+12,y,1.8);v=xmin
        while v<=xmax+1e-9: c.line(X(v),y-4,X(v),y+4,1.3);c.text(X(v),y+20,lab(v),14);v+=step
        for a,k in r.items():
            for j in range(k): c.circle(X(a),y-12-17*j,6,'#333',.5)
    c.text(w/2,c.h-8,xtitle,15);return c
def boxplots(rows,xmin,xmax,step,xtitle,w=600):
    """rows: {'label': (min,Q1,median,Q3,max)}"""
    c=Canvas(w,70*len(rows)+80);L=30+9*max(len(k) for k in rows);W=w-L-30;X=lambda v:L+W*(v-xmin)/(xmax-xmin)
    b=70*len(rows)+22;v=xmin
    while v<=xmax+1e-9: c.line(X(v),12,X(v),b,.8,c='#c4c4c4');c.text(X(v),b+20,lab(v),14);v+=step
    c.line(L-6,b,L+W+6,b,1.8)
    for i,(t,(a,q,m,Q,z)) in enumerate(rows.items()):
        y=50+70*i;c.line(X(a),y,X(q),y,2);c.line(X(Q),y,X(z),y,2);c.rect(X(q),y-18,X(Q)-X(q),36,'#ddd',2);c.line(X(m),y-18,X(m),y+18,2.6);c.line(X(a),y-10,X(a),y+10,2);c.line(X(z),y-10,X(z),y+10,2);c.text(L-14,y+5,t,14,'end')
    c.text(L+W/2,c.h-10,xtitle,15);return c

class Geo:
    """Geometry in math coordinates (y up). g=Geo({'A':(0,0),'B':(8,0)}, extra=[(x,y)...]) then g.seg('A','B',text='12'), g.label('A'), ..."""
    def __init__(s,P,extra=(),w=460,h=340,pad=46):
        s.P={k:(float(a),float(b)) for k,(a,b) in P.items()};A=list(s.P.values())+list(extra);x0=min(a for a,_ in A);x1=max(a for a,_ in A);y0=min(b for _,b in A);y1=max(b for _,b in A)
        s.k=min((w-2*pad)/max(1e-9,x1-x0),(h-2*pad)/max(1e-9,y1-y0));s.x0,s.y1,s.pad=x0,y1,pad;s.c=Canvas(int((x1-x0)*s.k+2*pad),int((y1-y0)*s.k+2*pad+20));s.cx=sum(a for a,_ in s.P.values())/len(s.P);s.cy=sum(b for _,b in s.P.values())/len(s.P)
    def p(s,a): return s.P[a] if isinstance(a,str) else a
    def T(s,a): x,y=s.p(a);return (s.pad+(x-s.x0)*s.k,s.pad+(s.y1-y)*s.k)
    def seg(s,a,b,text=None,off=16,side=None,dash=None,arrow=False,italic=False):
        """text is placed beside the midpoint, away from the figure's centre (side=+1/-1 forces a side)."""
        (x1,y1),(x2,y2)=s.T(a),s.T(b);s.c.line(x1,y1,x2,y2,2,dash)
        if arrow:
            for (px,py),(qx,qy) in(((x1,y1),(x2,y2)),((x2,y2),(x1,y1))):
                t=math.atan2(qy-py,qx-px);s.c.poly([(qx,qy)]+[(qx-11*math.cos(t+d),qy-11*math.sin(t+d)) for d in(.4,-.4)],fill='#111',close=True,sw=0)
        if text:
            mx,my=(x1+x2)/2,(y1+y2)/2;d=math.hypot(x2-x1,y2-y1);nx,ny=-(y2-y1)/d,(x2-x1)/d;cx,cy=s.T((s.cx,s.cy))
            if side is None: side=1 if (mx-cx)*nx+(my-cy)*ny>=0 else -1
            s.c.text(mx+side*nx*(off+3.2*len(str(text))*abs(nx)),my+side*ny*off+5,text,15,italic=italic)
        return s
    def label(s,a,t=None,dx=None,dy=None):
        x,y=s.T(a);cx,cy=s.T((s.cx,s.cy));d=math.hypot(x-cx,y-cy) or 1
        s.c.text(x+(dx if dx is not None else 17*(x-cx)/d),y+5+(dy if dy is not None else 17*(y-cy)/d),t or a,16,italic=True);return s
    def dot(s,a): s.c.circle(*s.T(a),3.6,'#111',1);return s
    def right(s,a,v,b,k=12):
        V=s.T(v);u=[]
        for q in(a,b): Q=s.T(q);d=math.hypot(Q[0]-V[0],Q[1]-V[1]);u.append(((Q[0]-V[0])/d*k,(Q[1]-V[1])/d*k))
        s.c.poly([(V[0]+u[0][0],V[1]+u[0][1]),(V[0]+u[0][0]+u[1][0],V[1]+u[0][1]+u[1][1]),(V[0]+u[1][0],V[1]+u[1][1])],sw=1.5);return s
    def angle(s,a,v,b,text=None,r=24,tr=None):
        V=s.T(v);t=[math.atan2(s.T(q)[1]-V[1],s.T(q)[0]-V[0]) for q in(a,b)];d=(t[1]-t[0]+math.pi)%(2*math.pi)-math.pi
        s.c.poly([(V[0]+r*math.cos(t[0]+d*i/24),V[1]+r*math.sin(t[0]+d*i/24)) for i in range(25)],sw=1.5)
        if text: m=t[0]+d/2;R=tr or r+14+3*len(str(text));s.c.text(V[0]+R*math.cos(m),V[1]+R*math.sin(m)+5,text,15)
        return s
    def circle(s,a,r): s.c.circle(*s.T(a),r*s.k);return s
    def text(s,x,y,t,italic=False): X,Y=s.T((x,y));s.c.text(X,Y+5,t,15,italic=italic);return s
    def note(s,t='Note: Figure not drawn to scale.'): s.c.h+=24;s.c.w=max(s.c.w,260);s.c.text(s.c.w/2,s.c.h-10,t,14);return s
    def svg(s): return s.c.svg()
