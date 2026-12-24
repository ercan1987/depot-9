# Level 8: Raumstation „Schraube locker“ – Reaktorkern, vier Module, Maschinendeck, Außenhaut, Gewächskuppel, Dockturm und ein Wohnring, in dem man im Kreis fährt
_s=open('/home/claude/studio/studio_build.py').read(); _s=_s[:_s.index("for f_ in(")]
_s=_s.replace("GRP=dict(Mond=0,Monster=0,Keller=1,Feld=1,West=2,Bahn=2,Dach=2,Turm=2,Fern=2)","GRP=dict(Kern=0,Fracht=0,Hangar=0,Labor=0,Keller=1,Ring=1,Prom=1,Kuppel=1,Feld=2,Dach=2,Turm=2,Bahn=2,Fern=2)").replace("default_rng(66)","default_rng(88)"); exec(_s)
_K='labor hex kachel schale schalet gras erde kies ltweiss fels'.split(); _M='huelle deck dunkel wand wandt wandd wand0 wandt0 wandd0 solar oranger weissr petrol alu frot fgrau zebra schwarz stahl gelb tread folie kupfer gitter'.split(); _W='brett parkett teppichr'.split()
geo.TILE.update(labor=4.2,hex=4.6,kachel=5.,schale=5.,schalet=5.,gras=4.,erde=3.,kies=3.,huelle=7.,deck=7.,wand0=3.5,wandt0=3.5,wandd0=3.5,dunkel=6.,wand=3.5,wandt=3.5,wandd=3.5,solar=2.4,oranger=3.,weissr=3.,petrol=3.,kupfer=2.4,gitter=1.6,parkett=3.,teppichr=3.)
geo.SURF.update({k:'concrete' for k in _K},**{k:'metal' for k in _M},**{k:'wood' for k in _W}); geo.SURF.update(gras='asphalt',erde='asphalt',kies='asphalt',huelle='concrete',deck='concrete',wand0='concrete',wandt0='concrete',wandd0='concrete',dunkel='concrete',wand='concrete',wandt='concrete',wandd='concrete',schale='ramp_concrete',schalet='ramp_concrete',solar='concrete')
_op=PL.patch
def _patch(s,P,mat,**k):   # Wandpaneele: Farbband und Sockel liegen überall auf gleicher Höhe
    _op(s,P,mat,**k)
    if mat in WAN_ and k.get('uv') is None:
        Q=s.p[-1]['P']; n=np.cross(Q[-1,0]-Q[0,0],Q[0,-1]-Q[0,0]); n/=np.linalg.norm(n)+1e-9
        if abs(n[1])<.5: b=Q[...,1]-(FR if Q[0,0,1]<-20 else 0); u=(Q[...,0]*abs(n[2])>=0)*0+ (Q[...,0] if abs(n[2])>abs(n[0]) else Q[...,2]); s.p[-1]['uv']=np.stack([u/3.5,b/3.5],2)
PL.patch=_patch; FR=-40.; WAN_=('wand','wandt','wandd','wand0','wandt0','wandd0')
_wl=wandl
def wandl(p,q,y0,y1,n,mat,hs=(),split=12.,**k):   # Farbband nur im unteren Paneel jedes Geschosses
    if mat not in('wand','wandt','wandd'): return _wl(p,q,y0,y1,n,mat,hs,split,**k)
    o=FR if y0<-20 else 0.; a=y0
    while a<y1-1e-6: j=math.floor((a-o)/3.5+1e-6); b=min(y1,o+(j+1)*3.5); _wl(p,q,a,b,n,mat if j%2==0 else mat+'0',[h for h in hs if h[2]<b and h[3]>a],split,**k); a=b
_gl=glas
def glas(a,b,c,d,art=0):   # Scheiben halten von beiden Seiten
    _gl(a,b,c,d,art); q=[np.array(p,float) for p in(a,b,c,d)]; L.col.append(('glass',np.array([[q[0],q[1],q[2]],[q[0],q[2],q[3]],[q[0],q[2],q[1]],[q[0],q[3],q[2]]])))
exec(open('/home/claude/studio/hallen_s.py').read().split('def lochrand')[0].split('GY,RY,BY,CE')[0]); _h=open('/home/claude/studio/hallen_s.py').read(); exec(_h[_h.index('def lochrand'):_h.index('# ---------- Außenhaut')])
for f_ in('kern_r.py','module_r.py','keller_r.py','aussen_r.py','kuppel_r.py','ring_r.py','bahn_r.py','fern_r.py','einbau_r.py','deko_r.py','inhalt_r.py'):
    if os.path.exists(f_) and f_ not in globals().get('OHNE',()): exec(open(f_).read())
if 'SPOT' not in globals(): SPOT=[]
if 'game' not in globals(): game={}
if __name__=='__main__':
    ZD=dict(Kern=1.,Fracht=.95,Hangar=.9,Labor=.95,Keller=.95,Ring=1.,Prom=.95,Kuppel=.9,Feld=.9,Dach=.85,Turm=.9,Bahn=.7,Fern=.3)
    for p in L.p: p['dens']*=ZD[p['zone']]*1.6*(1.5,1.4,1.5)[p['grp']]
    _m=open('/home/claude/studio/studio_build.py').read(); _m=_m[_m.index("    for g in(0,1,2):\n        F=1."):]; import textwrap; exec(textwrap.dedent(_m))
