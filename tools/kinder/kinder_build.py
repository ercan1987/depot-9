# Level 10: Riesiges Kinderzimmer Kuddelmuddel – der Skater ist so groß wie eine Spielfigur (1 m im Zimmer = 20 m im Spiel)
_s=open('/home/claude/studio/studio_build.py').read(); _s=_s[:_s.index("for f_ in(")]
_s=_s.replace("GRP=dict(Mond=0,Monster=0,Keller=1,Feld=1,West=2,Bahn=2,Dach=2,Turm=2,Fern=2)","GRP=dict(Boden=0,Bett=0,Puppen=1,Maus=1,Krakel=1,Tisch=2,Regal=2,Schrank=2,Raum=0)").replace("default_rng(66)","default_rng(1010)"); exec(_s)
_K='tapete putz ziegel daemm staub kr_g kr_b kr_p kr_y kr_r'.split(); _M='eisen stahl gold'.split(); _P='rot blau gelb gruen lila tuerk weiss schwarz nopr nopb nopy nopg'.split()
_W='diele teppich rand leiste holzw buche kiefer schrankw klr klb klg klw lineal laken decke kissen papier seiten pappe balken wolle samt kreide'.split()
geo.TILE.update(tapete=12.,putz=9.,ziegel=5.,daemm=5.,staub=4.,kr_g=9.,kr_b=9.,kr_p=12.,kr_y=9.,kr_r=9.,eisen=2.,stahl=2.,gold=2.,diele=10.,teppich=4.,rand=4.,leiste=6.,holzw=5.,buche=8.,kiefer=6.,schrankw=8.,klr=3.,klb=3.,klg=3.,klw=3.,lineal=6.,laken=5.,decke=16.,kissen=6.,papier=10.,seiten=4.,pappe=5.,balken=4.,wolle=5.,samt=3.,kreide=4.,**{k:3. for k in _P}); geo.TILE.update({k:3.2 for k in('nopr','nopb','nopy','nopg')})
geo.SURF.update({k:'concrete' for k in _K},**{k:'metal' for k in _M},**{k:'wood' for k in _W},**{k:'ramp_concrete' for k in _P}); geo.SURF.update(teppich='asphalt',rand='asphalt',laken='asphalt',decke='asphalt',kissen='asphalt',wolle='asphalt',daemm='asphalt',staub='asphalt',kr_g='ramp_wood',kr_b='ramp_wood',kr_p='ramp_wood',kr_y='ramp_wood',kr_r='ramp_wood',papier='ramp_wood',lineal='ramp_wood')
_h=open('/home/claude/studio/hallen_s.py').read(); exec(_h[_h.index('def lochrand'):_h.index('# ---------- Außenhaut')])
_m=open('/home/claude/raum/module_r.py').read(); _w=open('/home/claude/schloss/werk_k.py').read()
def holf(q,*N):
    Z=q.split('\n'); out=[]
    for n in N:
        i=next(k for k,z in enumerate(Z) if z.startswith('def '+n+'(')); out.append(Z[i]); i+=1
        while i<len(Z) and (Z[i].startswith(' ') or Z[i]==''): out.append(Z[i]); i+=1
    return '\n'.join(out)
exec(holf(_m,'kiste','kante').replace("'steel'","'eisen'"))
SPOT=[]; exec(holf(_h,'ell')); exec(holf(_w,'nische').replace("'diele'","'papier'"));
_wl=wandl; MOD='werk_z.py raum_z.py boden_z.py bett_z.py puppen_z.py tisch_z.py regal_z.py schrank_z.py maus_z.py krakel_z.py bahn_z.py deko_z.py inhalt_z.py'.split()
for f_ in MOD:
    if os.path.exists(f_) and f_ not in globals().get('OHNE',()): exec(compile(open(f_).read(),f_,'exec'))
if 'SPOT' not in globals(): SPOT=[]
if 'game' not in globals(): game={}
if __name__=='__main__':
    ZD=dict(Boden=.80,Bett=.9,Puppen=1.,Maus=.85,Krakel=.85,Tisch=.95,Regal=.9,Schrank=.8,Raum=.8)
    for p in L.p: p['dens']*=ZD[p['zone']]*1.6*(1.4,1.5,1.45)[p['grp']]
    _m=open('/home/claude/studio/studio_build.py').read(); _m=_m[_m.index("    for g in(0,1,2):\n        F=1."):]; import textwrap; exec(textwrap.dedent(_m))
