# Häuser: Fassaden mit Kacheltextur, Läden im Erdgeschoss, Gesims, Dach mit Aufbauten, Feuerleitern
from netz_c import *; import plan_c as P_
from plan_c import *
M=Netz(); E0=4.5; FH=3.4; GY=.16; r=np.random.default_rng(77); LEITER=[]; DACH=[]; HOCH=[]   # HOCH: (Polygon, Höhe) für die Höhenkarte
LADEN=[]; STRB=STR.buffer(7.5)
def aussen(a,b,g):   # Außennormale einer Kante
    d=np.array(b)-a; n=np.array([d[1],-d[0]]); n=n/np.linalg.norm(n); m=(np.array(a)+b)/2; return -n if g.contains(sg.Point(*(m+n*.3))) else n
def ecken(g):
    q=np.array(sg.polygon.orient(g).exterior.coords)[:-1]; return q
AN=set()
def nachbar(m,n,h,self_):   # verdeckt ein gleich hohes Nachbarhaus diese Wand?
    p=sg.Point(*(m+n*.35)); return max([x['h'] for x in P_.HAUS if x is not self_ and x['p'].contains(p)] or [0.])
for x in P_.HAUS:
    st=x['st']; lo,hi=st['h']; d=math.hypot(x['p'].centroid.x-90,x['p'].centroid.y-250); k=r.beta(1.6,2.2); 
    if x['v']=='banken': k=k*.6+.4*max(0,1-d/160)
    if x['v']=='leucht': k=k*.7+.3*max(0,1-math.hypot(x['p'].centroid.x-180,x['p'].centroid.y-110)/70)
    x['f']=int(round(lo+(hi-lo)*k)); x['h']=E0+x['f']*FH; x['l']=st['f'][int(r.integers(len(st['f'])))]; x['seed']=float(r.random()); x['ab']=x['p'].area
def wand(a,b,y0,y1,lay,n,seed,**k):
    L=np.linalg.norm(np.array(b)-a); bay=max(1,round(L/3.2)); u=bay/2.; v=(y1-y0)/(2*FH); M.quad((a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1]),(a[0],y1,a[1]),lay,uv=[(0,v),(u,v),(u,0),(0,0)],n=(n[0],0,n[1]),seed=seed,licht=k.pop('licht',.2),**k)
def leer(a,b,y0,y1,lay,n,sc=4.,**k): L=np.linalg.norm(np.array(b)-a); M.quad((a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1]),(a[0],y1,a[1]),lay,uv=[(0,(y1-y0)/sc),(L/sc,(y1-y0)/sc),(L/sc,0),(0,0)],n=(n[0],0,n[1]),**k)
WM=dict(f_ziegel1='ziegel',f_ziegel2='ziegel',f_ziegel3='ziegelb',f_ziegel4='ziegelb',f_brown='ziegel',f_kalk='kalk',f_deko='kalk',f_beton='beton',f_putz='kalk',f_lager='ziegel',f_blech='metall',g_blau='beton',g_gruen='schwarz',g_bronze='schwarz',g_hell='weiss')
GES=dict(f_ziegel1='kalk',f_ziegel2='kalk',f_ziegel3='kalk',f_ziegel4='beton',f_brown='ziegel',f_kalk='kalk',f_deko='granit',f_beton='beton',f_putz='weiss',f_lager='beton',f_blech='metall',g_blau='metall',g_gruen='schwarz',g_bronze='schwarz',g_hell='weiss')
def dachauf(g,y,h,v,seed):   # Dach mit Attika und Aufbauten
    M.poly(g,y,'dachpappe' if seed<.6 else 'kies',5.,solid='concrete'); inn=g.buffer(-.35,join_style='mitre')
    if inn.is_empty or inn.geom_type!='Polygon': return
    M.poly(g.difference(inn),y+.85,'beton',3.,solid='concrete'); q=ecken(inn)
    for i in range(len(q)): a,b=q[i],q[(i+1)%len(q)]; n=-aussen(a,b,inn); leer(a,b,y,y+.85,'beton',n,3.)
    if h<30: Q=ecken(g.buffer(-.17,join_style='mitre')); M.rail('Dachkante',[(p[0],y+.87,p[1]) for p in np.r_[Q,Q[:1]]],'ledge',closed=False)
    c=inn.buffer(-1.6)
    if c.is_empty or c.area<12: return
    x0,z0,x1,z1=c.bounds; rr=np.random.default_rng(int(seed*1e6)); belegt=[]
    def platz(w,d,tr=14):
        for _ in range(tr):
            x,z=rr.uniform(x0,x1),rr.uniform(z0,z1); b=sg.box(x-w/2,z-d/2,x+w/2,z+d/2)
            if c.contains(b) and not any(b.buffer(1.4).intersects(o) for o in belegt): belegt.append(b); return x,z
    s=platz(2.6,4.)
    if s: x,z=s; M.box(x-1.3,x+1.3,y,y+2.7,z-2,z+2,'ziegelb' if v!='banken' else 'beton',top='dachpappe'); leer((x-.5,z+2.02),(x+.5,z+2.02),y+.05,y+2.15,'rost' if rr.random()<.4 else 'gruen',(0,1),solid=None)
    if 16<h<75 and rr.random()<.42 and v in('backstein','west','markt','nord','leucht'):   # Wassertank auf Stelzen
        s=platz(4.4,4.4)
        if s:
            x,z=s; H=rr.uniform(3.2,5.4)
            for dx in(-1.3,1.3):
                for dz in(-1.3,1.3): M.box(x+dx-.12,x+dx+.12,y,y+H,z+dz-.12,z+dz+.12,'schwarz')
            M.box(x-1.7,x+1.7,y+H,y+H+.2,z-1.7,z+1.7,'holz',skip=''); [M.rohr([(x-1.3,y+.3,z+dz),(x+1.3,y+H-.2,z+dz)],.05,'schwarz',4) for dz in(-1.3,1.3)]
            M.dreh((x,y+H+.2,z),[(1.75,0),(1.75,3.2)],'holz',14,'wood',sc=1.); M.dreh((x,y+H+3.4,z),[(1.95,0),(.05,1.5)],'dachpappe',14,None); [M.dreh((x,y+H+.6+1.0*i,z),[(1.79,0),(1.79,.07)],'schwarz',14,None) for i in range(3)]
    for _ in range(int(rr.integers(1,4)) if c.area>40 else 1):
        w,d,hh=rr.uniform(1.2,2.8),rr.uniform(1.,2.),rr.uniform(.8,1.7); s=platz(w,d)
        if s: x,z=s; M.box(x-w/2,x+w/2,y+.15,y+.15+hh,z-d/2,z+d/2,'metall',skip=''); M.dreh((x,y+.15+hh,z),[(min(w,d)*.34,0),(min(w,d)*.34,.12)],'schwarz',10,None)
    for _ in range(int(rr.integers(1,4))):
        s=platz(.5,.5)
        if s: M.dreh((s[0],y,s[1]),[(.16,0),(.16,.9),(.30,.95),(.02,1.2)],'metall',8,'metal')
def treppe(a,b,n,h,seed):   # Feuerleiter: Podeste je Geschoss, schräge Treppen, Geländer; unten Leiter
    a,b=np.array(a),np.array(b); L=np.linalg.norm(b-a); u=(b-a)/L; W=5.2; m=(a+b)/2-u*W/2; F=int((h-E0)/FH); P=lambda s,o,y:(m[0]+u[0]*s+n[0]*o,y,m[1]+u[1]*s+n[1]*o)
    for i in range(F):
        y=E0+i*FH+.25; q=[P(0,.02,0),P(W,.02,0),P(W,1.25,0),P(0,1.25,0)]; q=[(p[0],p[2]) for p in q]; M.prisma(q,y-.07,y,'schwarz',skip='',solid='metal')
        for s0,o0,s1,o1 in((0,1.22,W,1.22),(0,.02,0,1.22),(W,.02,W,1.22)):
            for hh in(.5,1.): M.rohr([P(s0,o0,y+hh),P(s1,o1,y+hh)],.025,'schwarz',4)
            k=int(max(1,round(math.hypot(s1-s0,o1-o0)/.65))); [M.rohr([P(s0+(s1-s0)*t/k,o0+(o1-o0)*t/k,y),P(s0+(s1-s0)*t/k,o0+(o1-o0)*t/k,y+1.)],.018,'schwarz',3) for t in range(k+1)]
        if i<F-1:
            s0,s1=(.5,W-.9) if i%2 else (W-.5,.9); [M.rohr([P(s0,o,y+.05),P(s1,o,y+FH-.05)],.045,'schwarz',4) for o in(.38,.92)]; [M.quad(P(s0+(s1-s0)*t/11-.12,.38,y+FH*t/11),P(s0+(s1-s0)*t/11+.12,.38,y+FH*t/11),P(s0+(s1-s0)*t/11+.12,.92,y+FH*t/11),P(s0+(s1-s0)*t/11-.12,.92,y+FH*t/11),'schwarz',n=(0,1,0),solid=None) for t in range(1,11)]
    [M.rohr([P(W/2+o,1.36,.9),P(W/2+o,1.36,h+1.2)],.03,'schwarz',4) for o in(-.22,.22)]; [M.rohr([P(W/2-.22,1.36,1.1+.33*i),P(W/2+.22,1.36,1.1+.33*i)],.016,'schwarz',3) for i in range(int((h-.2)/.33))]
    c=P(W/2,1.36,0); LEITER.append([round(float(v),2) for v in(c[0],c[2],n[0],n[1],GY,h+.9)])
def haus(x):
    g=sg.polygon.orient(x['p']); q=ecken(g); lay,h,st=x['l'],x['h'],x['st']; ls=[lay]; n_=len(q); glas=lay[0]=='g'
    hoch=x['f']>=14 and x['ab']>260; y1=E0+FH*max(6,int(x['f']*r.uniform(.35,.6))) if hoch else h; HOCH.append((g,y1+.8)); feu=False
    for i in range(n_):
        a,b=q[i],q[(i+1)%n_]; L=np.linalg.norm(b-a)
        if L<.05: continue
        n=aussen(a,b,g); m=(a+b)/2; front=STRB.contains(sg.Point(*(m+n*3.))) and STR.distance(sg.Point(*m))<GA+1.5; nb=nachbar(m,n,h,x)
        y0=min(nb,y1) if nb else 0.
        if y1-y0>.3:
            if front and y0==0:
                k=max(1,round(L/6.4))
                for j in range(k):
                    p0,p1=a+(b-a)*j/k,a+(b-a)*(j+1)/k; z=r.random()
                    if r.random()<st['lad'] and L/k>3.2: l=['l_0','l_1','l_2','l_3','l_4','l_5','l_6','l_7'][int(r.choice(8,p=[.15,.14,.14,.13,.14,.12,.05,.13]))] if x['v'] not in('banken','nord') else 'l_lobby'; M.quad((p0[0],GY,p0[1]),(p1[0],GY,p1[1]),(p1[0],E0,p1[1]),(p0[0],E0,p0[1]),l,uv=[(0,1),(1,1),(1,0),(0,0)],n=(n[0],0,n[1]),seed=float(z),licht=1.); LADEN.append([float(v) for v in((p0[0]+p1[0])/2,(p0[1]+p1[1])/2,n[0],n[1],L/k)])
                    elif x['v']=='hafen': leer(p0,p1,GY,E0,WM[lay],n); (L/k>4.5 and leer(*(lambda c,u:(c-u*1.9+n*.03,c+u*1.9+n*.03))((p0+p1)/2,(p1-p0)/np.linalg.norm(p1-p0)),GY,3.8,'metall',n,2.,solid=None))
                    else: M.quad((p0[0],GY,p0[1]),(p1[0],GY,p1[1]),(p1[0],E0,p1[1]),(p0[0],E0,p0[1]),'l_haus',uv=[(0,.5),(L/k/6.4,.5),(L/k/6.4,0),(0,0)],n=(n[0],0,n[1]),seed=float(z),licht=.2)
                wand(a,b,E0,y1,lay,n,x['seed'])
                # Schildband/Gesims über dem Erdgeschoss
                u=(b-a)/L; c=[a,b,b+n*.28,a+n*.28]; M.prisma(c,E0-.10,E0+.22,GES[lay],skip='' )
                if not feu and st['lt']>r.random() and L>7. and not hoch and not glas and h<36: treppe(a,b,n,h,x['seed']); feu=True
            else:
                sicht=L>5 and not nb and r.random()<.75
                if y0<E0: leer(a,b,max(y0,GY),E0,WM[lay],n)
                y=max(y0,E0); (wand(a,b,y,y1,lay,n,x['seed']) if sicht or glas else leer(a,b,y,y1,WM[lay],n))
            if not nb or nb<y1-1.5: 
                u=(b-a)/L; t=.32 if front else .12; c=[a-u*t*0,b+u*0,b+n*t,a+n*t]; M.prisma(c,y1+.15,y1+.85,GES[lay],skip='',solid=None); leer(a,b,y1,y1+.85,GES[lay],n,solid='concrete')
            else: leer(a,b,y1,y1+.85,WM[lay],n)
        else: leer(a,b,y1,y1+.85,WM[lay],n,solid='concrete')
    dachauf(g,y1,y1,x['v'],x['seed']); DACH.append([g.representative_point().x,round(y1,2),g.representative_point().y])
    if hoch:   # Turm über dem Sockel, ein- oder zweimal zurückgesetzt
        y=y1; s=g.buffer(-r.uniform(2.,3.6),join_style='mitre'); stufen=[h] if r.random()<.5 or lay[0]=='g' else [y1+(h-y1)*.62,h]
        for t in stufen:
            if s.is_empty or s.geom_type!='Polygon' or s.area<60: break
            Q=ecken(s); HOCH.append((s,t+.8))
            for i in range(len(Q)):
                a,b=Q[i],Q[(i+1)%len(Q)]
                if np.linalg.norm(b-a)<.2: continue
                n=aussen(a,b,s); wand(a,b,y,t,lay,n,x['seed']); c=[a,b,b+n*.2,a+n*.2]; M.prisma(c,t+.15,t+.85,GES[lay],skip='',solid=None); leer(a,b,t,t+.85,GES[lay],n)
            dachauf(s,t,t,x['v'],x['seed']*.97); y=t; s=s.buffer(-r.uniform(2.,3.4),join_style='mitre')
        if h>95 and not s.is_empty: c=s.centroid; M.dreh((c.x,y,c.y),[(1.6,0),(1.2,5),(.5,8),(.28,16),(.06,24)],'metall',8,None)
