# Level 3: Einkaufszentrum „Miramar“ – sechs Ebenen von der Tiefgarage bis aufs Parkdach
src=open('/home/claude/park/park_build.py').read(); exec(src[:src.index("exec(open('bahn.py').read())")])
geo.TILE.update(terrazzo=4.,terrazzo2=4.,karo=4.8,karo2=4.8,schach=4.2,schwarz=3.2,rosaf=2.0,weissf=2.0,teppich=4.2,kinot=3.2,rosa=3.2,mint=3.2,creme=3.2,nacht=3.2,petrol=3.2,weiss=3.2,decke=4.8,messing=1.6,stahl=1.8,pink=2.4,blau=2.4,gelb=2.4,gruen=2.4,rot=2.4,baelle=1.9,garage=6.,parkett=3.,bahn=2.6,kletter=3.0,gitter=1.4,rollo=2.4,granit=3.6,marmor=4.0,noppen=2.0)
geo.SURF.update({k:'concrete' for k in 'terrazzo terrazzo2 karo karo2 schach schwarz rosaf weissf rosa mint creme nacht petrol weiss decke garage kletter granit marmor'.split()},**{k:'wood' for k in 'teppich kinot pink blau gelb gruen rot baelle parkett bahn'.split()},**{k:'metal' for k in 'messing stahl gitter rollo noppen'.split()})
rng=np.random.default_rng(33); GRP=dict(EG=0,OG1=0,OG2=1,TECH=1,DACH=1,UG=2,TURM=2)
L=PL(); K=X(L)
def Zn(z,g=None): L.zone=z; L.grp=GRP[z] if g is None else g
ST=7.5; UG,EG,O1,O2,TE,DA=-ST,0.,ST,2*ST,3*ST,4*ST; WX,EX,TZ=-48.,46.,28.; KZ=17.; CH=ST-.95
GLAS=[]   # sichtbare Scheiben (nur im Spiel): [a,b,c,d,art]
BELTS=[]; PANES=[]; V=[]; BORD=[]
def tramp(name,p,to,top,v=6.,style='bett'): V.append(dict(name=name,p=[round(float(c),2) for c in p],to=[round(float(c),2) for c in to],top=top,v=v,style=style))
def glas(a,b,c,d,art=0): GLAS.append([[round(float(v),3) for v in p] for p in(a,b,c,d)]+[art])
def brust(a,b,y,name,h=1.0,rail=True,post=2.4):
    """Glasbrüstung mit Edelstahl-Handlauf"""
    a=np.array(a,float);b=np.array(b,float); n=max(1,int(round(np.linalg.norm(b-a)/post))); d=(b-a)/np.linalg.norm(b-a); q=np.array([-d[1],d[0]])*.03; f=lambda p,yy:(p[0],yy,p[1])
    L.beam(f(a,y+.05),f(b,y+.05),.09,.12,'messing',solid=False,dens=5); L.tube([f(a,y+h),f(b,y+h)],.036,'stahl',seg=8,dens=8)
    for i in range(n+1): p=a+(b-a)*i/n; L.tube([f(p,y),f(p,y+h)],.022,'stahl',seg=6,dens=5)
    glas(f(a,y+.12),f(b,y+.12),f(b,y+h-.05),f(a,y+h-.05)); x0,x1=sorted((a[0]-q[0]-abs(q[0]),b[0]+abs(q[0]))); lo=np.minimum(a,b)-np.abs(q); hi=np.maximum(a,b)+np.abs(q); solid(lo[0],hi[0],y,y+h-.02,lo[1],hi[1],'glass')
    if rail: L.rail(name,[f(a,y+h+.036),f(b,y+h+.036)],'metal',group=name)
def pfeiler(x,z,y,h=CH,r=.42,mat='marmor',k=.12):
    K.cyl((x,y,z),r,h,mat,seg=20,dens=9); K.cyl((x,y,z),r+k,.18,'messing',seg=20,top=None,dens=6,solid=False)
def neon(a,b,col,e):
    NEONL.append(dict(a=[float(v) for v in a],b=[float(v) for v in b],col=list(NC[col]),e=e)); L.tube([a,b],.03,'neon_'+col,seg=6,solid=False,light=False)
def leucht(pts,col,r=.028): L.tube(pts,r,'neon_'+col,seg=6,solid=False,light=False)   # nur sichtbar, ohne eigene Lichtquelle
NC=dict(w=(.86,.94,1),p=(1,.16,.55),c=(.10,.85,1),y=(1,.72,.16),v=(.50,.16,1),g=(.25,1,.40),r=(1,.12,.10),b=(.14,.36,1),o=(1,.42,.10))
NEONL=[];LAMPL=[];PROPL=[];CARDS=[]
def licht(x,y,z,e,c=(1,.86,.68)): LAMPL.append([x,y,z,e,*c])
def wd(name,a,b,y,h,off=.0,dens=11):
    """Wandbild von a=(x,z) nach b=(x,z), links->rechts aus Sicht des Betrachters"""
    a=np.array(a,float);b=np.array(b,float); L.quad((a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+h,b[1]),(a[0],y+h,a[1]),'decal_'+name,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=dens)
def bd(name,x0,x1,z0,z1,y=.005,dens=13): L.quad((x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0),'decal_'+name,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=dens)
def bdr(name,x,z,w,l,rot,y=.005):
    c,s=math.cos(rot),math.sin(rot); f=lambda u,v:(x+u*c-v*s,y,z+u*s+v*c); L.quad(f(-w/2,l/2),f(w/2,l/2),f(w/2,-l/2),f(-w/2,-l/2),'decal_'+name,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=12)
exec(open('grund.py').read())
if os.path.exists('laeden.py'): exec(open('laeden.py').read())
if os.path.exists('oben.py'): exec(open('oben.py').read())
if os.path.exists('deko_m.py'): exec(open('deko_m.py').read())
if os.path.exists('inhalt_m.py'): exec(open('inhalt_m.py').read())
else: game={}
if __name__=='__main__':
    F=[1.0,1.0,1.0]; GD=(1.19,1.32,1.62)
    for p in L.p: p['dens']*=dict(EG=1.0,OG1=1.0,OG2=1.0,TECH=.85,DACH=.8,UG=1.0,TURM=.9)[p['zone']]*1.15*GD[p['grp']]
    for g in(0,1,2):
        for _ in range(40):
            try: pack(L,2048,g); break
            except Exception as e:
                F[g]*=.97
                for p in L.p:
                    if p['grp']==g: p['dens']*=.97
    print('Dichtefaktoren',[round(f,2) for f in F]); PV=L.p
    np.savez_compressed('lvl/patches.npz',n=len(PV),**{f'P{i}':p['P'] for i,p in enumerate(PV)},**{f'u{i}':p['uv'] for i,p in enumerate(PV)},**{f'l{i}':p.get('uv2',np.zeros(p['P'].shape[:2]+(2,))) for i,p in enumerate(PV)})
    json.dump([dict(mat=p['mat'],vis=bool(p['vis']),grp=p['grp'],zone=p['zone'],proxy=p['proxy']) for p in PV],open('lvl/patches.json','w'))
    by={}
    for s,T in L.col: by.setdefault(s,[]).append(T)
    cj={}
    with open('lvl/collision.bin','wb') as f:
        off=0
        for s,T in by.items(): T=np.concatenate(T).astype('<f4'); f.write(T.tobytes()); cj[s]=[off,len(T)]; off+=len(T)
    game['rails']=L.rails; game['collision']=cj; game['glas']=GLAS; game['belts']=BELTS; game['panes']=PANES; game['borders']=BORD; game['tubes']=[[*[round(v,2) for v in n['a']+n['b']],min(NC,key=lambda k:sum((a-b)**2 for a,b in zip(NC[k],n['col'])))] for n in NEONL]; json.dump(game,open('lvl/level.json','w'),default=lambda o:o.item() if hasattr(o,'item') else str(o),ensure_ascii=False); json.dump(dict(props=PROPL,cards=CARDS,lamps=LAMPL,neon=NEONL),open('lvl/deko.json','w'),default=lambda o:o.item() if hasattr(o,'item') else str(o))
    tri={}
    for p in PV:
        if p['vis']: tri[p['zone']]=tri.get(p['zone'],0)+(p['P'].shape[0]-1)*(p['P'].shape[1]-1)*2
    print('Patches',len(PV),'Kollisionsdreiecke',off,'Rails',len(L.rails),'Sichtdreiecke',tri,sum(tri.values()),'Lampen',len(NEONL),len(LAMPL))
