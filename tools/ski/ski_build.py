# Level 7: Skigebiet „Frostnase“ – Dorf, Piste mit Funpark und Superpipe, Alm, Gletscher, Gipfel, Eishöhle
src=open('/home/claude/studio/studio_build.py').read(); a=src.index("_K='mond"); b=src.index("def Zn("); c=src.index("NEONL=[]"); d=src.index("for f_ in('hallen_s.py'"); _s1=src[b:d]; main_=src[src.index("    for p in L.p: p['dens']*="):]
p0_=open('/home/claude/park/park_build.py').read(); exec(p0_[:p0_.index("exec(open('bahn.py').read())")]); from gelaende import *; from gelaende import ss,H,xs,zs
_K='schnee schneeb eis gletscher fels backstein ltweiss putz concwall'.split(); _M='schiene stahl schwarz alu frot fblau gelb zebra tread kupfer wellblech'.split(); _W='blockholz brett planks schindel brettr brettg brettb brettw schalung steg'.split()
geo.TILE.update(gelaende=5.,schnee=5.,schneeb=5.,eis=5.,gletscher=6.,fels=5.,putz=3.,kupfer=3.,blockholz=2.4,brett=2.4,brettr=2.4,brettg=2.4,brettb=2.4,brettw=2.4,schalung=2.2,steg=2.4,schindel=2.4,schiene=5.,stahl=1.8,schwarz=3.2,alu=4.,frot=5.,fblau=5.,gelb=2.6,zebra=2.4,wellblech=3.2,ltweiss=4.,backstein=2.6)
geo.SURF.update({k:'concrete' for k in _K},**{k:'metal' for k in _M},**{k:'wood' for k in _W}); geo.SURF.update(gelaende='snow',schnee='snow',schneeb='snow',eis='ice',gletscher='ice')
rng=np.random.default_rng(77); GRP=dict(Berg=0,Pipe=1,Bob=1,Hoehle=1,Tunnel=1,Dorf=2,Park=2,Alm=2,Gletscher=2,Gipfel=2); L=PL(); K=X(L); SPOT=[]
exec(_s1)
hsrc=open('/home/claude/studio/hallen_s.py').read(); exec(hsrc[hsrc.index("def lochrand("):hsrc.index("def tor(")]); GX_,GZ_=GX,GZ
_I=RegularGridInterpolator((xs,zs),H,bounds_error=False,fill_value=None)
def hh(x,z): r=_I(np.stack([np.asarray(x,float),np.asarray(z,float)],-1)); return float(np.ravel(r)[0]) if np.ndim(x)==0 and np.ndim(z)==0 else r
SCHNEEK=lambda p:(0,1,0)
def saum(a,b,yb,n,mat='schneeb',dens=6,off=0.,solid=True):
    """Wand unter einer Geländekante von a nach b=(x,z) hinunter auf yb(x,z)"""
    a=np.array(a,float);b=np.array(b,float); m=max(1,int(round(np.abs(b-a).max()))); P=[]
    for i in range(m+1):
        p=a+(b-a)*i/m; y1=hh(p[0],p[1])+off; y0=yb(p[0],p[1]) if callable(yb) else yb; P.append([(p[0],min(y0,y1),p[1]),(p[0],y1,p[1])])
    for i in range(0,m,14): L.patch(orient(P[i:i+15],lambda q:(n[0],0,n[1])),mat,dens=dens,solid=solid)
for f_ in('berg_b.py','pipe_b.py','bob_b.py','hoehle_b.py','park_b.py','dorf_b.py','alm_b.py','gipfel_b.py','deko_b.py','inhalt_b.py'):
    if os.path.exists(f_): exec(open(f_).read())
if 'game' not in globals(): game={}
if __name__=='__main__':
    ZD=dict(Berg=1.,Pipe=1.,Bob=.7,Hoehle=.9,Tunnel=.6,Dorf=1.,Park=1.,Alm=1.,Gletscher=.9,Gipfel=.9); src_=main_.replace("spots=SPOT)","spots=SPOT,baum=BAUM,halo=HALO,licht=LICHT,fens=FENS)").replace("*1.6*(1.5,1.3,1.6)[p['grp']]","*(2.85,2.8,2.25)[p['grp']]"); exec("if 1:\n"+src_)
