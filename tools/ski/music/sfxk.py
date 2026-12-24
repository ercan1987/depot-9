src=open('/home/claude/studio/audio/sfxs.py').read(); exec(src[:src.index("V='/home/claude/depot-9/assets/flug/audio/'")].replace("replace('/assets/flug/audio/','/assets/studio/audio/')","replace('/assets/flug/audio/','/assets/ski/audio/')").replace("'/assets/studio/audio/'","'/assets/ski/audio/'"))
O='/home/claude/depot-9/assets/ski/audio/'; os.makedirs(O,exist_ok=True); print(O)
V='/home/claude/depot-9/assets/studio/audio/'
for k in('kette','brake','shutter','rumms_1','rumms_2','wind','gong','hupe','anlasser','lunte'): shutil.copy(V+k+'.wav',O+k+'.wav')
_s=save
def save(n,y,db): _s(n,y,db)
def v8(f,d,jit=.03,sd=1,rauh=1.):   # Achtzylinder: ungleiche Zündfolge
    r=np.random.default_rng(sd); y=np.zeros(int((d+.2)*SR)); a=0.; i=0; pat=(1.,.72,.9,.62,1.,.8,.7,.88)
    while a<d: ff=f(a) if callable(f) else f; n=int(.06*SR); t=np.arange(n)/SR; x=np.sin(2*np.pi*(66+r.uniform(-3,3))*t)*np.exp(-t*52)*1.2+S.sosfilt(MB,r.normal(0,1,n))*np.exp(-t*85)*.8*rauh; put(y,a,x,pat[i%8]*r.uniform(.85,1.)); a+=1/ff*(1+r.normal(0,jit)+(.09 if i%2 else -.09)); i+=1
    return np.tanh(y[:int(d*SR)]*1.3)
RGN=np.random.default_rng
def knirsch(d,dichte,f0,f1,sd):   # Schneekristalle: viele kurze Körner
    r=RGN(sd); y=np.zeros(int(d*SR)); m=[bp(r.normal(0,1,int(.012*SR)),f0,f1)*np.exp(-T(.012)*r.uniform(200,600)) for _ in range(12)]
    for a in r.uniform(0,d-.02,int(dichte*d)): put(y,a,m[r.integers(12)],r.uniform(.2,1.)**2)
    return y
# Einzelgeräusche
for k in(1,2,3): d=.55; t=T(d); y=knirsch(d,900,700,7000,k)*np.exp(-t*7)*1.5+bp(nz(d),250,2400)*np.exp(-t*11)*.9; put(y,0,thump(95+12*k,.12),.7); save(f'schnee_{k}',room(y,.5,.1),-14)
for k in(1,2): d=.9; t=T(d); y=knirsch(d,1500,400,5200,30+k)*np.exp(-t*6)*1.6+bp(nz(d),120,1200)*np.exp(-t*8); put(y,0,thump(58,.35),1.5); put(y,.06,bp(nz(.4),900,5000)*np.exp(-T(.4)*9),.5); save(f'platt_{k}',room(y,.6,.12),-11)
for k in(1,2,3): d=1.1; y=np.zeros(int(d*SR)); r=RGN(40+k); [put(y,a,sin(f:=r.uniform(1400,5200),T(.35))*np.exp(-T(.35)*r.uniform(14,40)),r.uniform(.15,.6)) for a in np.sort(r.uniform(0,.45,26))**1.5]; put(y,0,bp(nz(.3),900,8000)*np.exp(-T(.3)*18),1.2); put(y,0,thump(80,.25),1.2); save(f'eisbruch_{k}',room(y,1.8,.3),-11)
d=1.6; y=np.zeros(int(d*SR)); r=RGN(8); [put(y,a,bp(nz(.05),1200,7000)*np.exp(-T(.05)*130)+sin(r.uniform(700,1900),T(.05))*np.exp(-T(.05)*90)*.6,r.uniform(.4,1.)) for a in(0,.07,.11,.34,.38,.62,.8,.83,.86)]; save('knacks',room(y,2.2,.4),-15)
def glocke(f,d,sd=0):   # große Bronzeglocke: Teiltöne mit Schwebung
    t=T(d); return sum(a*(np.sin(2*np.pi*f*q*t)+.6*np.sin(2*np.pi*f*q*1.0035*t+1))*np.exp(-t*w) for q,a,w in((.5,.9,.55),(1.,1.,.8),(1.19,.75,1.),(1.5,.5,1.3),(2.,.8,1.5),(2.66,.4,2.4),(3.01,.3,2.9),(4.1,.22,4.),(5.4,.14,6.)))
y=mix(5.,(0,glocke(392,4.9),1.),(0,bp(nz(.05),900,7000)*np.exp(-T(.05)*80),.9)); save('glocke',room(y,2.6,.3),-12)
def grr(d,f0,sd,offen=(260,620,380)):   # Yeti: Kehlkopf als Pulse, wandernde Formanten
    t=T(d); r=RGN(sd); f=np.cumsum(f0*(1+.35*np.sin(np.pi*np.minimum(t/d*1.2,1)))+4*S.sosfilt(MB,r.normal(0,1,len(t))))/SR; p=np.maximum(np.sin(2*np.pi*f),0)**4; x=saw(f)*.6+saw(f*.501)*.7+p*r.normal(0,1,len(t))*.9; g=np.interp(t,[0,.3*d,.65*d,d],[offen[0],offen[1],offen[1]*.9,offen[2]]); a=bp(x,170,480)*1.1+bp(x,500,1100)*1.+bp(x,1500,2800)*.35; return a*(.7+.3*np.sin(2*np.pi*17*t))*np.minimum(t/.08,1)*np.minimum((d-t)/.35,1)
y=mix(3.6,(0,grr(2.6,52,3),1.5),(.1,grr(2.3,78,4),.8),(0,bp(nz(2.8),40,160)*np.hanning(int(2.8*SR)),.8)); save('yeti',room(np.tanh(y*1.8),2.8,.4),-9)
y=mix(2.,(0,grr(.8,70,5),.8),(.75,grr(1.1,58,6),1.)); save('yeti_wach',room(np.tanh(y*1.3),2.2,.35),-13)
d=3.6; t=T(d); ein=bp(nz(1.7),180,900)*np.hanning(int(1.7*SR))*(.4+.6*np.maximum(np.sin(2*np.pi*27*T(1.7)),0)**2); aus=bp(nz(1.6),300,1700)*np.hanning(int(1.6*SR))**1.5*.45; y=np.zeros(int(d*SR)); put(y,0,ein,1.4); put(y,1.85,aus); put(y,2.0,sin(1,np.cumsum(620-180*T(1.2))/SR)*np.hanning(int(1.2*SR))*.12); save('schnarch',room(y,2.4,.35),-17)
d=3.4; t=T(d); y=bp(nz(d),30,260)*np.minimum(t/1.2,1)*np.minimum((d-t)/.6,1)*1.6+bp(nz(d),260,2200)*np.minimum(t/2.,1)*np.minimum((d-t)/.6,1)*.5; put(y,0,bp(nz(.12),500,6000)*np.exp(-T(.12)*50),2.); put(y,.02,thump(44,1.),2.2); put(y,.5,clk(2.,30,3)*np.hanning(int(2*SR)),.5); save('lawine_los',room(np.tanh(y*1.3),2.6,.35),-9)
for k in(1,2): d=1.15; t=T(d); f=np.cumsum(700+2100*(t/d)**.7+40*np.sin(2*np.pi*9*t)*k)/SR; y=(sin(1,f)*.55+bp(nz(d),1500,7000)*.6)*np.minimum(t/.05,1)*np.minimum((d-t)/.12,1); save(f'rakete_auf_{k}',room(y,1.2,.25),-20)
for k in(1,2,3): d=2.4; y=np.zeros(int(d*SR)); r=RGN(60+k); put(y,0,thump(52+5*k,.6),2.); put(y,0,bp(nz(.9),60,2400)*np.exp(-T(.9)*6),1.5); [put(y,a,bp(nz(.02),2500,9000)*np.exp(-T(.02)*300),r.uniform(.1,.5)) for a in .25+r.uniform(0,1.3,90*(k!=2)+6)]; save(f'rakete_knall_{k}',room(y,2.8,.45),-12)
def ding(f,d=.9): t=T(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*9)+.12*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*16))*np.exp(-t*4.5)
y=np.zeros(int(4.4*SR)); q=.17   # eigene kleine Glöckchenmelodie
for i,(n,l) in enumerate(((79,1),(83,1),(86,2),(84,1),(81,1),(84,2),(83,1),(79,1),(83,1),(88,1),(86,3),(91,1),(90,1),(91,4))): put(y,sum(z for _,z in ((79,1),(83,1),(86,2),(84,1),(81,1),(84,2),(83,1),(79,1),(83,1),(88,1),(86,3),(91,1),(90,1),(91,4))[:i])*q,ding(440*2**((n-69)/12)),.8)
[put(y,a,bp(RGN(int(a*99)).normal(0,1,int(.06*SR)),5000,12000)*np.exp(-T(.06)*70),.35) for a in np.arange(0,3.6,q)]; save('jingle',room(y,2.2,.3),-13)
y=mix(.45,(0,ding(1318,.4),.9),(.055,ding(1760,.4),.8),(0,bp(nz(.03),2000,8000)*np.exp(-T(.03)*160),.6)); save('tor',room(y,.7,.15),-14)
for k in(1,2): y=mix(.5,(0,bp(nz(.05),800,5000)*np.exp(-T(.05)*90),1.4),(0,sin(330+40*k,T(.4))*np.exp(-T(.4)*16)*(1+.5*np.sin(2*np.pi*23*T(.4))),.7),(.05,bp(nz(.2),1500,6000)*np.exp(-T(.2)*25),.3)); save(f'stange_{k}',room(y,.4,.08),-15)
y=mix(.3,(0,bp(nz(.02),1500,8000)*np.exp(-T(.02)*250),1.5),(.03,thump(160,.08),1.),(.05,bp(nz(.03),900,4000)*np.exp(-T(.03)*150),.8)); save('klick',room(y,.4,.1),-14)
for k in(1,2): d=1.2; t=T(d); y=bp(nz(d),400,5200)*np.exp(-t*5)*1.2+knirsch(d,260,900,3800,70+k)*np.exp(-t*3.2); put(y,0,thump(75,.25),1.3); r=RGN(80+k); [put(y,a,sin(1,np.cumsum(np.linspace(f,f*1.9,int(.06*SR)))/SR)*np.hanning(int(.06*SR)),.35) for a,f in zip(r.uniform(.15,.9,9),r.uniform(380,900,9))]; save(f'platsch_{k}',room(y,.8,.15),-11)
d=1.1; t=T(d); y=bp(nz(d),300,2600)*np.sin(np.pi*np.minimum(t/d,1))**.6*np.exp(-t*1.5)+sin(1,np.cumsum(180+900*(t/d)**1.6)/SR)*np.hanning(len(t))*.5; save('turbo',room(y,.8,.18),-13)
y=mix(.7,(0,thump(110,.12),1.),(0,bp(nz(.12),300,2400)*np.exp(-T(.12)*30),1.),(.18,bp(nz(.4),500,3800)*np.hanning(int(.4*SR)),.6)); save('hopp',room(y,.5,.1),-13)
# Schleifen
D=5.35; t=T(D); r=RGN(1); br=1+.18*sin(3/D,t)+.12*sin(7/D,t,1); seam('roll_schnee',bp(nz(D),500,3600)*.55*br+bp(nz(D),90,420)*.35+knirsch(D,1500,900,6500,9)*1.1,-19)
D=4.35; t=T(D); seam('roll_eis',bp(nz(D),1800,8500)*.55*(1+.2*sin(5/D,t))+bp(nz(D),180,700)*.30+knirsch(D,240,2500,9000,10)*.8+sin(np.round(2350*D)/D,t)*.02,-20)
def zwei(f,d,sd):   # Zweitakter
    r=RGN(sd); y=np.zeros(int((d+.1)*SR)); a=0.; i=0
    while a<d: t=T(.022); put(y,a,np.sin(2*np.pi*(150+r.uniform(-6,6))*t)*np.exp(-t*140)*1.1+bp(r.normal(0,1,len(t)),500,4200)*np.exp(-t*190)*.8,(1.,.8)[i%2]*r.uniform(.85,1.)); a+=1/f*(1+r.normal(0,.008)); i+=1
    return np.tanh(y[:int(d*SR)]*1.4)
D=2.35; t=T(D); seam('mobil',zwei(96.,D,4)*.9+bp(nz(D),900,3600)*.12+sum(sin(np.round(q*D)/D,t)*a for q,a in((96,.3),(192,.2),(1540,.03))),-16)
D=3.35; t=T(D); m=v8(46.,D,.008,9,1.); seam('raupe',m*.9+bp(nz(D),70,420)*.35+clk(D,13,6)*.35+sum(sin(np.round(q*D)/D,t)*a for q,a in((23,.4),(46,.4),(620,.04))),-15)
D=4.35; t=T(D); ra=np.zeros(len(t)); r=RGN(12); [put(ra,a,bp(nz(.05),500,4200)*np.exp(-T(.05)*150)+thump(r.uniform(90,140),.05)*.5,r.uniform(.3,1.)) for a in np.arange(0,D-.05,.045)+r.uniform(0,.02,len(np.arange(0,D-.05,.045)))]; seam('bob',bp(nz(D),1400,7000)*.5+bp(nz(D),60,380)*.7+ra*.8,-16)
D=5.35; t=T(D); seam('seilbahn',sum(sin(np.round(q*D)/D,t+.0007*sin(np.round(3*D)/D,t))*a for q,a in((58,.6),(116,.4),(174,.2),(464,.07)))*.6+bp(nz(D),150,900)*.18+clk(D,2,5)*.4,-22)
D=8.35; t=T(D); r=RGN(14); gr=np.zeros(len(t)); [put(gr,a,bp(nz(.9),30,300)*np.hanning(int(.9*SR)),r.uniform(.4,1.4)) for a in r.uniform(0,D-1,26)]; seam('lawine',np.tanh(gr*1.4+bp(nz(D),25,140)*1.4)+bp(nz(D),300,3000)*.35*(1+.4*sin(4/D,t)),-12)
D=24.35; t=T(D); wi=bp(nz(D),160,750)*(1+.5*sin(2/D,t)+.3*sin(5/D,t,1)); mu=np.zeros(len(t)); r=RGN(21)   # ferne Marktorgel, eigene Melodie
for i,(n,l) in enumerate(((67,2),(72,2),(76,2),(74,1),(72,1),(74,2),(67,4),(69,2),(72,2),(77,2),(76,1),(74,1),(72,4),(71,2),(67,2))*2):
    a=.3+i*.72; n_=T(.62*min(l,2)); put(mu,a,sum(np.sin(2*np.pi*440*2**((n+o-69)/12)*(1+.004*np.sin(2*np.pi*5.5*n_))*n_)*g for o,g in((0,1.),(12,.5),(19,.25),(-12,.4)))*np.minimum(n_/.03,1)*np.minimum((n_[-1]-n_)/.08,1),.5)
le=np.zeros(len(t))
for i in range(26): a=r.uniform(0,D-1.2); d_=r.uniform(.4,1.); n=T(d_); put(le,a,bp(saw(np.cumsum(r.uniform(110,240)*(1+.10*sin(r.uniform(2,4),n)))/SR),350,1900)*(.5+.5*np.sign(sin(r.uniform(3,5),n)+.2))*np.hanning(len(n))**.4,r.uniform(.2,.6))
sg=np.zeros(len(t)); [put(sg,a,ding(f,1.2),g) for a,f,g in((5.,2093,.3),(5.4,2349,.3),(5.8,2093,.25),(16.2,2093,.3),(16.6,2349,.25))]
seam('amb_dorf',wi/wi.std()*.07+room(lp(mu,1500),2.4,.8)[:len(t)]*.055+room(lp(le,1400),2.,.8)[:len(t)]*.10+room(sg,2.,.6)[:len(t)]*.05,-28)
wi=bp(nz(D),90,520)*(1+.55*sin(2/D,t)+.35*sin(3/D,t,1)); pf=bp(nz(D),620,980)*np.maximum(sin(2/D,t)*.6+sin(5/D,t,2)*.4,0)**2; seam('amb_berg',wi/wi.std()*.20+pf*.9+bp(nz(D),2000,6000)*.05*(1+.6*sin(3/D,t)),-24)
tr=np.zeros(len(t)); r=RGN(31); [put(tr,a,sin(1,np.cumsum(np.linspace(f,f*1.7,int(.07*SR)))/SR)*np.hanning(int(.07*SR)),r.uniform(.2,.9)) for a,f in zip(r.uniform(0,D-.2,22),r.uniform(700,1500,22))]; ka=np.zeros(len(t)); [put(ka,a,bp(nz(.05),1500,7000)*np.exp(-T(.05)*120)+sin(r.uniform(400,900),T(.05))*np.exp(-T(.05)*60),r.uniform(.2,.6)) for a in r.uniform(0,D-.2,7)]
dr=sum(sin(np.round(q*D)/D,t,q)*a*(1+.6*sin(k/D,t,q)) for q,a,k in((65.4,.5,2),(98,.3,3),(196,.10,5),(523,.02,4))); seam('amb_hoehle',dr*.35+bp(nz(D),60,260)*.12+room(tr,3.4,1.)[:len(t)]*.20+room(ka,3.,.9)[:len(t)]*.12,-25)
import glob
for f in sorted(glob.glob(O+'*.wav')): sr,x=W.read(f); x=x/32768; x=x if x.ndim==1 else x.mean(1); X=np.abs(np.fft.rfft(x))**2; fr=np.fft.rfftfreq(len(x),1/sr); print(os.path.basename(f),'%.2fs rms %.1f peak %.2f Schwerpunkt %d Hz'%(len(x)/sr,20*np.log10(np.sqrt((x**2).mean())+1e-9),np.abs(x).max(),(X*fr).sum()/X.sum()))
