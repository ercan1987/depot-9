"""Logikprüfung eines Levels: Höhenschichten rastern, daraus Luft über Rampen, Anlauf davor, Kopffreiheit und Karten je Etage"""
import numpy as np, json, sys, math, cv2
A='/home/claude/depot-9/assets/'; S=.25
class Welt:
    def __init__(w,d,box):   # box x0,x1,z0,z1
        w.J=json.load(open(d+'level.json')); D=np.fromfile(d+'collision.bin','<f4').reshape(-1,3,3); w.x0,w.x1,w.z0,w.z1=box; w.nx,w.nz=int((w.x1-w.x0)/S),int((w.z1-w.z0)/S); w.L=[[[] for _ in range(w.nx)] for _ in range(w.nz)]
        names=[None]*len(D)
        for s,(o,c) in w.J['collision'].items():
            for i in range(int(o),int(o+c)): names[i]=s
        N=np.cross(D[:,1]-D[:,0],D[:,2]-D[:,0]); l=np.linalg.norm(N,axis=1)+1e-12; N/=l[:,None]; w.D,w.N,w.names=D,N,names
        for i in range(len(D)):
            if abs(N[i,1])<.02: continue
            T=D[i]; a0=max(0,int((T[:,0].min()-w.x0)/S-.5)); a1=min(w.nx,int((T[:,0].max()-w.x0)/S+1.5)); b0=max(0,int((T[:,2].min()-w.z0)/S-.5)); b1=min(w.nz,int((T[:,2].max()-w.z0)/S+1.5))
            if a1<=a0 or b1<=b0: continue
            X,Z=np.meshgrid(w.x0+(np.arange(a0,a1)+.5)*S+.003,w.z0+(np.arange(b0,b1)+.5)*S+.002); (x0,y0,z0),(x1,y1,z1),(x2,y2,z2)=T; d=(x1-x0)*(z2-z0)-(x2-x0)*(z1-z0)
            if abs(d)<1e-9: continue
            u=((X-x0)*(z2-z0)-(x2-x0)*(Z-z0))/d; v=((x1-x0)*(Z-z0)-(X-x0)*(z1-z0))/d; m=(u>=-1e-5)&(v>=-1e-5)&(u+v<=1.00001); Y=y0+u*(y1-y0)+v*(y2-y0)
            for j,k in zip(*np.nonzero(m)): w.L[b0+j][a0+k].append((float(Y[j,k]),float(N[i,1]),names[i]))
        for r in w.L:
            for c in r: c.sort()
    def zelle(w,x,z): return w.L[min(w.nz-1,max(0,int((z-w.z0)/S)))][min(w.nx-1,max(0,int((x-w.x0)/S)))]
    def boden(w,x,z,y,auf=.4,ab=6):   # höchste begehbare Fläche knapp unter y
        q=[c for c in w.zelle(x,z) if c[1]>.25 and y-ab<c[0]<=y+auf]; return q[-1] if q else None
    def luft(w,x,z,y):
        q=[c[0]-y for c in w.zelle(x,z) if c[0]>y+.3]; return min(q) if q else 99.
    def wand(w,p,d,L):   # Weg bis zum ersten steilen Hindernis in Richtung d, .45 über p
        o=np.array([p[0],p[1]+.45,p[2]]); d=np.array(d,float); E1=w.D[:,1]-w.D[:,0]; E2=w.D[:,2]-w.D[:,0]; h=np.cross(d,E2); a=(E1*h).sum(1); ok=np.abs(a)>1e-9; f=np.where(ok,1/np.where(ok,a,1),0); s=o-w.D[:,0]; u=f*(s*h).sum(1); q=np.cross(s,E1); v=f*(q*d).sum(1); t=f*(E2*q).sum(1); m=ok&(u>=0)&(v>=0)&(u+v<=1)&(t>.05)&(t<L)&(w.N[:,1]<.45)&((w.N*d).sum(1)<-.05); return float(t[m].min()) if m.any() else L
    def rampen(w):
        out=[]
        for R in w.J['rails']:
            if not R['lip']: continue
            P=np.array(R['pts'],float); c=P.mean(0); o=R['out']; n=len(P) if R['closed'] else len(P)-1; Ls=[];An=[];Hs=[]
            for i in range(n):
                a,b=P[i],P[(i+1)%len(P)]
                for t in((.25,.75) if n>3 else (.1,.3,.5,.7,.9)):
                    p=a+(b-a)*t; q=np.array([-o[0],0,-o[1]],float) if isinstance(o,list) else (np.array(R.get('c',[c[0],c[2]]),float)[[0,1]]-p[[0,2]]) ; q=q if len(q)==3 else np.array([q[0],0,q[1]]); q/=max(np.linalg.norm(q),1e-6); Ls.append(min(w.luft(*(p+q*k)[[0,2]],p[1]) for k in(.4,.9)))
                    for k in np.arange(1.,5.,.5):   # Fuß der Rampe suchen
                        g=w.boden(*(p+q*k)[[0,2]],p[1]-.2,0)
                        if g and g[1]>.985: break
                    else: g=None
                    if g: f=p+q*k; f[1]=g[0]; Hs.append(p[1]-g[0]); An.append(w.wand(f,q,30))
            out.append(dict(name=R['name'],y=P[:,1].mean(),x=c[0],z=c[2],luft=min(Ls),luftm=float(np.median(Ls)),hoehe=float(np.median(Hs)) if Hs else 0,anlauf=float(np.median(An)) if An else 0,anlauf_min=min(An) if An else 0,l=float(np.linalg.norm(np.diff(P,axis=0),axis=1).sum())))
        return out
    def karte(w,y0,y1,f,k=8):
        """Aufsicht einer Etage: Farbe = Kopffreiheit (rot <2.2, orange <3, gelb <4.5, grün darüber), Rails blau, Rampenkanten rosa"""
        im=np.full((w.nz,w.nx,3),30,np.uint8)
        for j in range(w.nz):
            for i in range(w.nx):
                q=[c for c in w.L[j][i] if c[1]>.25 and y0<=c[0]<=y1]
                if not q: continue
                y,ny,s=q[-1]; h=w.luft(w.x0+(i+.5)*S,w.z0+(j+.5)*S,y); c=(60,60,220) if h<2.2 else (40,140,240) if h<3 else (60,210,230) if h<4.5 else (90,170,90); g=.55+.45*(y-y0)/(y1-y0+.01); g*=1 if ny>.98 else .75; im[j,i]=[int(v*g) for v in c]
        im=cv2.resize(im,None,fx=k*S*4/4*1,fy=k*S*4/4*1,interpolation=cv2.INTER_NEAREST) if k!=4 else im; q=im.shape[1]/w.nx/S; X=lambda x,z:(int((x-w.x0)*q),int((z-w.z0)*q))
        for R in w.J['rails']:
            P=R['pts']
            if not y0-.2<=np.mean([p[1] for p in P])<=y1+1: continue
            cv2.polylines(im,[np.array([X(p[0],p[2]) for p in P],np.int32)],R['closed'],(200,80,255) if R['lip'] else (255,170,60),2 if R['lip'] else 1)
        for x in range(int(w.x0)//10*10,int(w.x1)+1,10): cv2.putText(im,str(x),(X(x,0)[0],10),0,.35,(255,255,255),1); cv2.line(im,(X(x,0)[0],12),(X(x,0)[0],18),(255,255,255),1)
        for z in range(int(w.z0)//10*10,int(w.z1)+1,10): cv2.putText(im,str(z),(1,X(0,z)[1]+4),0,.35,(255,255,255),1)
        cv2.imwrite(f,im); return im
def flug(w,v=8.):
    """Schanzen: von jeder schrägen Rampenfläche bergauf bis zur freien Kante, dann Flugbahn. Meldet Wand im Flug, Decke über dem Kopf, kurze Landung"""
    G=14.; seen={}; lip=np.array([q for R in w.J['rails'] if R['lip'] for a,b in zip(R['pts'],R['pts'][1:]+(R['pts'][:1] if R['closed'] else [])) for q in np.linspace(a,b,max(2,int(math.dist(a,b)/.8)))]).reshape(-1,3)
    for j in range(0,w.nz,2):
        for i in range(0,w.nx,2):
            for y,ny,s in w.L[j][i]:
                if not(.75<ny<.985) or (len(lip) and ((np.hypot(lip[:,0]-(w.x0+(i+.5)*S),lip[:,2]-(w.z0+(j+.5)*S))<3.6)&(lip[:,1]>y-.2)&(lip[:,1]<y+3.4)).any()) or not str(s).startswith('ramp'): continue
                x,z=w.x0+(i+.5)*S,w.z0+(j+.5)*S; g=np.array([(w.boden(x+.3,z,y,.5,.5) or (y,))[0]-(w.boden(x-.3,z,y,.5,.5) or (y,))[0],(w.boden(x,z+.3,y,.5,.5) or (y,))[0]-(w.boden(x,z-.3,y,.5,.5) or (y,))[0]]); n=np.linalg.norm(g)
                if n<.05: continue
                d=g/n; p=np.array([x,z]); h=y; ok=False
                for _ in range(60):
                    q=p+d*.125; b=w.boden(*q,h,.35,.35)
                    if b is None or b[0]<h-.02: ok=b is None or b[1]>.5; break
                    p,h2=q,b[0]
                    if h2-h<1e-3 and b[1]>.985: break   # Oberseite erreicht: Pult, keine Schanze
                    sl=(h2-h)/.125; h=h2
                if not ok: continue
                k=(round(p[0]/3),round(p[1]/3),round(h/1.5),round(math.atan2(d[1],d[0])*2/3)); 
                if k in seen: continue
                a=math.atan(min(max(sl,.1),1.2)); vx,vy=v*math.cos(a),v*math.sin(a); X,Y=p.copy(),h; kopf=99.; wand=0; t=0; land=None
                while t<3:
                    t+=.03; X=X+d*vx*.03; Y+=vy*.03; vy-=G*.03; kopf=min(kopf,w.luft(*X,Y+.3)+.3)
                    if vy<0:
                        b=w.boden(*X,Y+.3,.05,.5)
                        if b: land=b; break
                D_=np.array([d[0],0,d[1]]); r=w.wand((p[0],h+.4,p[1]),D_,14.); weit=float(np.linalg.norm(X-p)); seen[k]=dict(x=p[0],y=h,z=p[1],d=(round(float(d[0]),1),round(float(d[1]),1)),kopf=kopf,weit=weit,wand=r,ok=land is not None and kopf>2.2 and r>weit+2)
    return list(seen.values())
LV=dict(halle=(A,(-33,73,-23,23)),park=(A+'park/',(-59,59,-45,45)),mall=(A+'mall/',(-49,72,-29,29)))
def bericht(w):
    b=0
    for r in sorted(w.rampen(),key=lambda r:r['luft']):
        soll=5. if r['hoehe']>1.4 else 3.6; s=[]
        if r['luft']<soll: s.append('Decke')
        if r['anlauf']<8: s.append('Anlauf')
        b+=bool(s); print(f"{'!!' if s else 'ok'} {r['name']:22s} Höhe {r['hoehe']:.1f} Luft {r['luft']:5.1f} (Mitte {r['luftm']:.1f}) Anlauf {r['anlauf']:4.1f} (min {r['anlauf_min']:.1f}) Länge {r['l']:.0f} bei ({r['x']:.0f}, {r['y']:.1f}, {r['z']:.0f}) {' + '.join(s)}")
    return b
if __name__=='__main__':
    for n in sys.argv[1:] or LV:
        w=Welt(*LV[n]); print('\n==',n); print('auffällig',bericht(w)); F=flug(w); B=[f for f in F if not f['ok']]; print('Schanzen',len(F),'auffällig',len(B)); [print('   (%.0f, %.1f, %.0f) Richtung %s Kopf %.1f Weite %.1f Wand nach %.1f'%(f['x'],f['y'],f['z'],f['d'],f['kopf'],f['weit'],f['wand'])) for f in B]
