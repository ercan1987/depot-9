# Level 4: Hafen „Kap Klabauter“ – Trockendock, Containerterminal, Riesenschiff, Kran, Leuchtturm. Regel: über jeder Rampenkante mindestens 4,5 m Luft
src=open('/home/claude/park/park_build.py').read(); exec(src[:src.index("exec(open('bahn.py').read())")])
CO_='cr cb cg co cw ct cp'.split()
geo.TILE.update(kai=6.,weg=6.,dock=6.,rumpf=8.,unter=7.,deck=4.,dweiss=6.,orange=3.,kran=7.,hblau=3.5,grau=3.5,uboot=6.,ltrot=4.,ltweiss=4.,zebra=2.4,steg=2.4,pflaster=4.,backstein=2.0,fels=5.,planke=2.6,mblau=2.,mrot=2.,seil=.6,glas_d=2.,**{k:2.5 for k in CO_})
geo.SURF.update(kai='concrete',weg='asphalt',dock='concrete',rumpf='metal',unter='metal',deck='metal',dweiss='metal',orange='metal',kran='metal',hblau='metal',grau='metal',uboot='metal',ltrot='concrete',ltweiss='concrete',zebra='concrete',steg='wood',pflaster='concrete',backstein='concrete',fels='concrete',planke='wood',mblau='wood',mrot='wood',seil='wood',glas_d='concrete',**{k:'metal' for k in CO_})
rng=np.random.default_rng(44); L=PL(); K=X(L); GRP=dict(Kai=0,Dock=0,Ost=0,Schiff=1,Aufbau=1,Yard=2,Kran=2,Turm=1,Fern=2)
def Zn(z,g=None): L.zone=z; L.grp=GRP[z] if g is None else g
DB,KY,SD,WY=-8.,0.,5.,-2.2; ZC=-2.; NEONL=[];LAMPL=[];PROPL=[];CARDS=[];V=[];BOX_=[]
def pr(n,x,y,z,ry=0,s=1.,rx=0,rz=0): PROPL.append([n,round(x,3),round(y,3),round(z,3),ry,s,rx,rz])
def tramp(name,p,to,top,v=6.,style='tramp'): V.append(dict(name=name,p=[round(float(c),2) for c in p],to=[round(float(c),2) for c in to],top=top,v=v,style=style))
def pult(x0,x1,z0,z1,y0,h,name,mat='concwall',top=None,ax='x',edges=(0,1),dens=11): ledge(x0,x1,z0,z1,y0,y0+h,name,mat,ax=ax,dens=dens,top=top,edges=edges)
def wd(name,a,b,y,h,dens=11): a=np.array(a,float);b=np.array(b,float); L.quad((a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+h,b[1]),(a[0],y+h,a[1]),'decal_'+name,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=dens)
def bdr(name,x,z,w,l,rot,y=.006,dens=12):
    c,s=math.cos(rot),math.sin(rot); f=lambda u,v:(x+u*c-v*s,y,z+u*s+v*c); L.quad(f(-w/2,l/2),f(w/2,l/2),f(w/2,-l/2),f(-w/2,-l/2),'decal_'+name,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=dens)
def wanne(x0,x1,z0,z1,y0,R,H,mat,name,offen='',dens=9,seg=14,fuell=None,cop='steel',fmat=None):
    """Becken mit runden Ecken: (x0..z1) = Bodenrechteck, Übergang R, Höhe H, Kante rundum als Coping. offen: Seiten ohne Wand (e/w)"""
    fm=math.acos(max(-1,1-min(H,R)/R)); ph=np.linspace(0,fm,seg+1); off=list(R*np.sin(ph)); hh=list(R*(1-np.cos(ph)))
    if H>R+1e-3: off.append(off[-1]); hh.append(H)
    e=off[-1]; run=[]   # Umlauf: (Fußpunkt, Richtung)
    def ger(a,b,o):
        n=max(1,int(math.dist(a,b)/6)); return [((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),o) for i in range(n+1)]
    def eck(c,a0,a1): return [(c,(math.cos(a),math.sin(a))) for a in np.radians(np.linspace(a0,a1,10))]
    if offen=='e': T=[ger((x1,z0),(x0,z0),(0,-1)),eck((x0,z0),270,180),ger((x0,z0),(x0,z1),(-1,0)),eck((x0,z1),180,90),ger((x0,z1),(x1,z1),(0,1))]
    else: T=[ger((x1,z0),(x0,z0),(0,-1)),eck((x0,z0),270,180),ger((x0,z0),(x0,z1),(-1,0)),eck((x0,z1),180,90),ger((x0,z1),(x1,z1),(0,1)),eck((x1,z1),90,0),ger((x1,z1),(x1,z0),(1,0)),eck((x1,z0),0,-90)]
    P=lambda b,o,k:np.array([b[0]+o[0]*off[k],y0+hh[k],b[1]+o[1]*off[k]]); lip=[]
    for t in T:
        k=max(1,int(round((len(t)-1)/4))) if t[0][0]!=t[-1][0] else 1
        for i in range(0,len(t)-1,3 if t[0][0]!=t[-1][0] else 9):
            q=t[i:i+(3 if t[0][0]!=t[-1][0] else 9)+1]; m=q[len(q)//2][1]; L.patch(orient([[P(b,o,j) for j in range(len(off))] for b,o in q],lambda p,m=m:(-m[0],.6,-m[1])),mat,dens=dens,surf='ramp_concrete')
        lip+=[P(b,o,len(off)-1) for b,o in t[:-1]]
    lip.append(P(*T[-1][-1],len(off)-1)) if offen else None; L.flat(x0,x1,z0,z1,y0,fmat or mat,dens=dens)
    if fuell:
        for c,a0 in(((x0,z0),180),((x0,z1),90))+(() if offen else (((x1,z1),0),((x1,z0),270))):
            A=np.radians(np.linspace(a0,a0+90,10)); Q=[]
            for a in A: d=np.array([math.cos(a),math.sin(a)]); m=max(abs(d[0]),abs(d[1])); Q.append([(c[0]+d[0]*e,y0+H,c[1]+d[1]*e),(c[0]+d[0]*e/m,y0+H,c[1]+d[1]*e/m)])
            L.patch(orient(Q,UP),fuell,dens=dens*.8)
    L.tube([tuple(p+[0,.0,0]) for p in lip],.045,cop,seg=8,dens=5,closed=not offen); L.rail(name,[tuple(p+[0,.045,0]) for p in lip],'coping',lip=True,closed=not offen,out='pool'); L.rails[-1]['c']=[(x0+x1)/2,(z0+z1)/2]; return e
exec(open('kai.py').read())
for f_ in('yard.py','schiff.py','ost.py','fern.py','deko_h.py','inhalt_h.py'):
    if os.path.exists(f_): exec(open(f_).read())
if 'game' not in globals(): game={}
if __name__=='__main__':
    ZD=dict(Kai=1.,Dock=1.05,Ost=1.,Schiff=1.,Aufbau=1.,Yard=.95,Kran=.8,Turm=.9,Fern=.25)
    for p in L.p: p['dens']*=ZD[p['zone']]*1.6*(1.17,1.42,1.47)[p['grp']]
    for g in(0,1,2):
        F=1.
        for _ in range(60):
            try: pack(L,2048,g); break
            except Exception as e:
                F*=.97
                for p in L.p:
                    if p['grp']==g: p['dens']*=.97
        print('Dichte',g,round(F,2))
    os.makedirs('lvl',exist_ok=True); PV=L.p
    np.savez_compressed('lvl/patches.npz',n=len(PV),**{f'P{i}':p['P'] for i,p in enumerate(PV)},**{f'u{i}':p['uv'] for i,p in enumerate(PV)},**{f'l{i}':p.get('uv2',np.zeros(p['P'].shape[:2]+(2,))) for i,p in enumerate(PV)})
    json.dump([dict(mat=p['mat'],vis=bool(p['vis']),grp=p['grp'],zone=p['zone'],proxy=p['proxy']) for p in PV],open('lvl/patches.json','w')); by={}
    for s,T in L.col: by.setdefault(s,[]).append(T)
    cj={}
    with open('lvl/collision.bin','wb') as f:
        off=0
        for s,T in by.items(): T=np.concatenate(T).astype('<f4'); f.write(T.tobytes()); cj[s]=[off,len(T)]; off+=len(T)
    game['rails']=L.rails; game['collision']=cj; jd=lambda o:o.item() if hasattr(o,'item') else str(o); json.dump(game,open('lvl/level.json','w'),default=jd,ensure_ascii=False); json.dump(dict(props=PROPL,cards=CARDS,lamps=LAMPL,neon=NEONL),open('lvl/deko.json','w'),default=jd); tri={}
    for p in PV:
        if p['vis']: tri[p['zone']]=tri.get(p['zone'],0)+(p['P'].shape[0]-1)*(p['P'].shape[1]-1)*2
    print('Patches',len(PV),'Kollisionsdreiecke',off,'Rails',len(L.rails),'Sichtdreiecke',tri,sum(tri.values()))
