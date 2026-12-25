# Level 9: Spukschloss Knarzenstein – Burg mit Sälen, Bibliothek, Gruft, trockenem Graben als Halfpipe, Friedhof, Kapellenruine, Wehrgang, Uhrturm und Spiegelsaal
_s=open('/home/claude/studio/studio_build.py').read(); _s=_s[:_s.index("for f_ in(")]
_s=_s.replace("GRP=dict(Mond=0,Monster=0,Keller=1,Feld=1,West=2,Bahn=2,Dach=2,Turm=2,Fern=2)","GRP=dict(Saal=0,Bib=0,Nord=0,Turm=0,Gruft=1,Spiegel=1,Stuhl=1,Graben=1,Hof=2,Wehr=2,Dach=2,Kapelle=2,Fern=2)").replace("default_rng(66)","default_rng(99)"); exec(_s)
_K='mauer bruch quader putz gruftw gruftb kopf pflast erde2 gras schiefer schach glatt glattm knochen kuerbis'.split(); _M='eisen gold stahl schwarz'.split(); _W='diele parkett eiche taefer torholz buch teppich samt'.split()
geo.TILE.update(mauer=4.6,bruch=4.2,quader=4.0,putz=5.,gruftw=4.6,gruftb=4.2,kopf=4.4,pflast=4.4,erde2=5.,gras=5.,schiefer=4.4,schach=4.,glatt=5.,glattm=5.,knochen=3.2,kuerbis=3.,eisen=2.,gold=2.,diele=3.4,parkett=4.,eiche=2.6,taefer=3.2,torholz=3.4,buch=3.5,teppich=3.,samt=3.)
geo.SURF.update({k:'concrete' for k in _K},**{k:'metal' for k in _M},**{k:'wood' for k in _W}); geo.SURF.update(erde2='asphalt',gras='asphalt',glatt='ramp_concrete',glattm='ramp_concrete',teppich='wood')
_h=open('/home/claude/studio/hallen_s.py').read(); exec(_h[_h.index('def lochrand'):_h.index('# ---------- Außenhaut')])
_m=open('/home/claude/raum/module_r.py').read()
def holf(q,*N):   # einzelne Funktionen aus einem Baukasten übernehmen
    Z=q.split('\n'); out=[]
    for n in N:
        i=next(k for k,z in enumerate(Z) if z.startswith('def '+n+'(')); out.append(Z[i]); i+=1
        while i<len(Z) and (Z[i].startswith(' ') or Z[i]==''): out.append(Z[i]); i+=1
    return '\n'.join(out)
exec(holf(_m,'kiste','kante').replace("'steel'","'eisen'"))
_wl=wandl; _gl=glas
def glas(a,b,c,d,art=0):
    _gl(a,b,c,d,art); q=[np.array(p,float) for p in(a,b,c,d)]; L.col.append(('glass',np.array([[q[0],q[1],q[2]],[q[0],q[2],q[3]],[q[0],q[2],q[1]],[q[0],q[3],q[2]]])))
MOD='werk_k.py burg_k.py bib_k.py nord_k.py dach_k.py turm_k.py graben_k.py hof_k.py wehr_k.py kapelle_k.py gruft_k.py spiegel_k.py fern_k.py einbau_k.py deko_k.py inhalt_k.py'.split()
for f_ in MOD:
    if os.path.exists(f_) and f_ not in globals().get('OHNE',()): exec(compile(open(f_).read(),f_,'exec'))
if 'SPOT' not in globals(): SPOT=[]
if 'game' not in globals(): game={}
if __name__=='__main__':
    ZD=dict(Saal=1.,Bib=.95,Nord=.95,Turm=.85,Gruft=.85,Spiegel=.95,Stuhl=.85,Graben=.95,Hof=.8,Wehr=.75,Dach=.8,Kapelle=.95,Fern=.25)
    for p in L.p: p['dens']*=ZD[p['zone']]*1.6*(1.5,1.4,1.5)[p['grp']]
    _m=open('/home/claude/studio/studio_build.py').read(); _m=_m[_m.index("    for g in(0,1,2):\n        F=1."):]; import textwrap; exec(textwrap.dedent(_m))
