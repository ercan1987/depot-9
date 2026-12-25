import sys; from geo import *; from ghost import RI; import collections
SEE={'halle':None,'park':None,'mall':None,'hafen':-2.2,'flug':-.1,'studio':-.1,'ski':None,'raum':None,'schloss':None,'kinder':None}
def lade(l):
    T=[];M=[]
    for f in('level.glb','props.glb','klein.glb'):
        for n,m,v,t in glb(D+P[l]+f):
            m=m.split('.')[0]
            if m.startswith('decal'): continue
            T.append(v[t]); M+=[m]*len(t)
    if l=='ski': q=np.load('/home/claude/ski/out/fern.npz'); t=q['p'][q['f'].reshape(-1,3).astype(int)][:,::-1]; T.append(t.astype('f8')); M+=['fern']*len(t)
    return np.concatenate(T),np.array(M)
def fan(c,nx=22,ny=12):
    f=np.tan(np.radians(c[:,12])/2); x=np.linspace(-.97,.97,nx)*16/9; y=np.linspace(-.95,.95,ny); X,Y=np.meshgrid(x,y); X=X.ravel();Y=Y.ravel()
    bx,by,bz=c[:,3:6],c[:,6:9],c[:,9:12]; d=(bx[:,None]*X[None,:,None]+by[:,None]*Y[None,:,None])*f[:,None,None]-bz[:,None]; d/=np.linalg.norm(d,axis=2,keepdims=True); return np.repeat(c[:,None,:3],len(X),1).reshape(-1,3),d.reshape(-1,3),len(X)
def pruef(l,verbose=True):
    T,M=lade(l); tm=trimesh.Trimesh(T.reshape(-1,3),np.arange(len(T)*3).reshape(-1,3),process=False); N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); ray=RI(tm); c=np.loadtxt(f'/tmp/blick_{l}.txt',delimiter=','); O,Dd,k=fan(c); 
    loc,ri,ti=ray.intersects_location(O,Dd,multiple_hits=False); hit=np.full(len(O),-1); hit[ri]=ti; dist=np.full(len(O),1e9); dist[ri]=np.linalg.norm(loc-O[ri],axis=1)
    karte=np.char.startswith(M[np.maximum(hit,0)].astype(str),'karte')&(hit>=0); back=(hit>=0)&((N[np.maximum(hit,0)]*Dd).sum(1)>0)&~karte
    # Rückseite, direkt davor/dahinter deckungsgleiche Vorderseite? (doppelt gezeichnete Flächen sind dicht)
    b=np.nonzero(back)[0]; o2=O[b]+Dd[b]*(dist[b]-.03)[:,None]; l2,r2,t2=ray.intersects_location(o2,Dd[b],multiple_hits=True); dd=np.linalg.norm(l2-o2[r2],axis=1); ok=(dd<.06)&((N[t2]*Dd[b][r2]).sum(1)<0); back[b[np.unique(r2[ok])]]=False
    leer=(hit<0); s=SEE[l]
    if s is not None:
        t=(s-O[:,1])/np.where(np.abs(Dd[:,1])<1e-6,-1e-6,Dd[:,1]); pl=leer&(t>0); weit=pl&(t>85); leer&=~pl
    else: weit=np.zeros(len(O),bool)
    unter=leer&(Dd[:,1]<.0); B=back.reshape(-1,k).mean(1); U=unter.reshape(-1,k).mean(1); We=weit.reshape(-1,k).mean(1)
    print(f'== {l}: Bilder mit Durchsicht >2%: {(B>.02).mean():.1%}  >15%: {(B>.15).mean():.1%} | Leere unter Horizont >2%: {(U>.02).mean():.1%} >15%: {(U>.15).mean():.1%} | Weite >2% {(We>.02).mean():.1%}')
    mats=collections.Counter(M[hit[back]]); print('   Rückseiten:',mats.most_common(14))
    cs=np.round(c[:,:3]/np.array([6,4,6])); 
    for nm,Q in(('Durchsicht',B),('Leere',U)):
        g=collections.defaultdict(list); [g[tuple(a)].append(i) for i,a in enumerate(cs) if Q[i]>.06]; print('  ',nm,[( [float(x) for x in np.median(c[v][:,13:16],axis=0).round(1)],len(v),round(float(Q[v].mean()),2)) for v in sorted(g.values(),key=lambda v:-Q[v].sum())[:9]])
    return dict(B=B,U=U,We=We,c=c,back=back,O=O,D=Dd,dist=dist,hit=hit,M=M,leer=leer,k=k,T=T)
if __name__=='__main__':
    for l in sys.argv[1:] or P: pruef(l)
