# Alle Geräusche neu: echte CC0-Aufnahmen geschichtet, verdichtet und auf einheitliche Lautheit gebracht
import sys; sys.path.insert(0,'/home/claude/work/music')
from daw import *
import glob, scipy.io.wavfile as W
O='/home/claude/depot-9/assets/audio/'; Q='/home/claude/dl/sfx/'; R=np.random.default_rng(21)
@functools.lru_cache(None)
def F(p): g=[f for f in glob.glob(Q+p,recursive=True) if os.path.isfile(f)]; assert g,p; return sorted(g)[0]
def C(p,dur=.4,pre=.003,pitch=1.,thr=.12,fade=.35):   # Aufnahme ab Anschlag ausschneiden, tonhöhenverschoben
    x=rd(F(p)).astype(float); e=np.abs(x); a=max(0,int(np.argmax(e>thr*e.max())-pre*SR)); x=x[a:]; n=int(dur*SR); y=np.interp(np.arange(n)*pitch,np.arange(len(x)),x,right=0.); k=int(n*fade); y[-k:]*=np.linspace(1,0,k)**2; return y/(np.abs(y).max()+1e-9)
wood=lambda i,**k:C(f'35-wooden*/**/impactwood{i:02d}.*',**k); crack=lambda i,**k:C(f'35-wooden*/**/crack{i:02d}.*',**k); met=lambda i,**k:C(f'27-metal*/**/dull_metal_collision_{i:02d}*',**k); wm=lambda n,**k:C(f'wood-and-metal*/**/{n}.aif',**k); bodyh=lambda i,**k:C(f'37-hits*/**/hit{i:02d}.*',**k); towel=lambda i,**k:C(f'40-wet*/**/wet_towel_on_body-{i:02d}.flac',**k); sw=lambda i,**k:C(f'swishes*/**/swish-{i}.wav',**k); step=lambda i,**k:C(f'footsteps-0/{i:02d}-footstep*',**k); hiss=lambda i,**k:C(f'hiss{i}.wav',**k)
def mix(d,*ev):
    y=np.zeros(int(d*SR))
    for t,x,g in ev: i=int(t*SR); m=min(len(x),len(y)-i); y[i:i+m]+=x[:m]*g if m>0 else 0
    return y
def thump(f,d,g=1.,drop=1.6): n=int(d*SR); t=np.arange(n)/SR; ph=2*np.pi*np.cumsum(f*(1+drop*np.exp(-t*45)))/SR; return np.sin(ph)*np.exp(-t*5/d)*g
def nz(d): return R.normal(0,1,int(d*SR))
def bp(x,a,b,o=2): return S.sosfilt(sos(o,[a,b],'band'),x)
def room(x,d=.45,mixx=.12,br=4200): h=ir(d,br,.006,int(d*100))[:,0]; x=np.concatenate([x,np.zeros(int(d*SR*.8))]); return x+S.fftconvolve(x,h)[:len(x)]*mixx
def save(name,x,rms=-14.,pk=.93,drive=1.5):
    """kräftig: sanft sättigen, dann auf Zielpegel (lauteste 60 ms) bringen"""
    x=np.asarray(x,float); x=hp(x,38,2); x=x/np.abs(x).max(); x=np.tanh(x*drive)/np.tanh(drive); k=int(.06*SR); p=np.convolve(x**2,np.ones(k)/k,'same').max(); g=10**(rms/20)/np.sqrt(p); y=x*g
    if np.abs(y).max()>pk: y=np.tanh(y/pk*1.0)*pk/np.tanh(max(1.,np.abs(y).max()/pk)) if np.abs(y).max()>pk*1.6 else y*pk/np.abs(y).max()
    q=int(.004*SR); y[-q:]*=np.linspace(1,0,q); W.write(O+name+'.wav',SR,(np.clip(y,-1,1)*32767).astype(np.int16)); return y
def loop(x,f=.18): k=int(f*SR); a=np.linspace(0,1,k); y=x[:-k].copy(); y[:k]=x[:k]*np.sqrt(a)+x[-k:]*np.sqrt(1-a); return y
for f in glob.glob(O+'*.wav'):   # alte Einzelstücke, die jetzt Varianten haben
    if os.path.basename(f)[:-4] in('ollie','land','push','grind_hit','flip','catch','grab','bump','revert','crate','bail'): os.remove(f); os.path.exists(f+'.import') and os.remove(f+'.import')
# ---- Rollen: Anregung aus Körnern, geformt von echten Holz-, Metall- und Trittaufnahmen
def grains(d,rate,sp=1.): x=np.zeros(int(d*SR)); i=R.integers(0,len(x),int(rate*d)); x[i]=R.normal(0,1,len(i))*np.exp(R.normal(0,sp,len(i))*.7); return x
def body(ex,irx,n): y=S.fftconvolve(ex,irx)[:n]; return y/np.abs(y).std()
D_=3.2; N_=int(D_*SR)
hum=lambda a,b,g:bp(nz(D_),a,b)/bp(nz(D_),a,b).std()*g
truck=body(grains(D_,46,1.2),wm('metal6',dur=.12),N_)*.16   # klappernde Achsen
def rollmix(*p): x=sum(p); am=1+.16*lp(nz(D_),9)/lp(nz(D_),9).std()*.6; return loop(x*am,.3)
save('roll_concrete',rollmix(body(grains(D_,5200),step(3,dur=.09),N_)*.85,hum(55,170,.75),hum(900,4200,.40),truck),-17)
save('roll_wood',rollmix(body(grains(D_,1500),wood(14,dur=.16),N_)*1.0,hum(60,210,1.0),hum(500,2200,.22),truck*.8),-17)
save('roll_asphalt',rollmix(body(grains(D_,9000),step(1,dur=.05),N_)*.9,hum(50,140,.6),hum(1400,6800,.75),truck*1.2),-17)
save('roll_metal',rollmix(body(grains(D_,2200),met(8,dur=.25),N_)*.9,hum(70,240,.6),hum(1200,5200,.35),truck*1.3),-17)
def grind(irs,ex,lo,hi,rate,d=2.6):
    n=int(d*SR); e=grains(d,rate,1.)+nz(d)*.10*np.clip(1+lp(nz(d),30)/lp(nz(d),30).std()*.6,0,3); x=sum(body(e,i,n)*g for i,g in irs)+bp(nz(d),lo,hi)/bp(nz(d),lo,hi).std()*ex; am=np.clip(1+.35*lp(nz(d),17)/lp(nz(d),17).std(),.35,2.2); return loop(x*am,.3)
save('grind_metal',grind([(met(11,dur=.32),1.),(met(4,dur=.2),.7),(C('metal-impact*/bing1.wav',dur=.3),.45)],.55,2200,9000,900),-15,drive=2.2)
save('grind_ledge',grind([(wood(12,dur=.12),.8),(met(6,dur=.12),.6),(step(1,dur=.06),.6)],.95,900,6000,1600),-15,drive=2.2)
save('grind_wood',grind([(wood(8,dur=.25),1.),(crack(8,dur=.2),.5)],.45,300,2600,800),-15,drive=2.)
# ---- Board
for i,(a,b,c,p) in enumerate(((2,14,'wood4',1.),(9,12,'wood5',1.06),(24,14,'wood7',.95),(3,12,'wood11',1.02)),1): save(f'ollie_{i}',room(mix(.34,(0,wood(a,dur=.30,pitch=1.25*p),.9),(0,wm(c,dur=.12,pitch=.92*p),.9),(.002,bp(nz(.05),1800,9000)*np.exp(-np.arange(int(.05*SR))/SR*90),.30),(0,thump(118*p,.13),.9)),.35,.10),-10.5,drive=2.4)
for i,(a,b,c,p) in enumerate(((5,24,'metal6',1.),(4,25,'metal5',.95),(18,23,'metal7',1.05),(17,7,'metal6',.98)),1): save(f'land_{i}',room(mix(.48,(0,wood(a,dur=.42,pitch=1.05*p),1.),(.012,wood(b,dur=.30,pitch=1.2*p),.7),(0,thump(66*p,.24),1.25),(.02,wm(c,dur=.10,pitch=.8),.28),(.045,wm(c,dur=.10,pitch=.95),.16),(0,step(3,dur=.12),.5)),.5,.13),-9.5,drive=2.6)
for i,(a,p) in enumerate((('wood5',.9),('wood10',.85),('wood13',.95)),1): save(f'catch_{i}',mix(.18,(0,wm(a,dur=.12,pitch=p),1.),(0,thump(190,.07),.5),(.012,step(4,dur=.09),.5)),-14)
for i,(a,b) in enumerate(((3,9),(8,4),(9,7)),1): save(f'flip_{i}',mix(.30,(0,wm('wood%d'%(5+i),dur=.07,pitch=1.2),.55),(.005,hp(sw(a,dur=.17,pitch=1.4),260),1.),(.05,bp(nz(.20),900,5200)*np.sin(np.pi*np.arange(int(.2*SR))/(.2*SR))**2,.32),(.13,hp(sw(b,dur=.15,pitch=1.6),320),.6)),-14)
for i,a in enumerate((16,8),1): save(f'grab_{i}',mix(.2,(0,towel(a,dur=.14,pitch=1.3),.7),(.01,wm('wood16',dur=.09,pitch=1.1),.6)),-15)
for i,a in enumerate((3,4,5),1): save(f'push_{i}',mix(.36,(0,step(a,dur=.2),1.),(.015,bp(nz(.24),500,4200)*np.sin(np.pi*np.linspace(0,1,int(.24*SR))**.55)**2,.30),(0,thump(85,.1),.5)),-15); save(f'step_{i}',mix(.28,(0,step(a,dur=.22,pitch=.95),1.),(0,thump(95,.09),.55),(.05,step(2,dur=.1),.25)),-13)
save('tick',mix(.12,(0,wm('wood14',dur=.1),1.),(0,wm('metal9',dur=.05),.25)),-15)
for i,(a,b) in enumerate(((24,7),(9,22)),1): save(f'bump_{i}',room(mix(.36,(0,wood(a,dur=.3,pitch=.9),1.),(0,bodyh(b,dur=.2),.6),(0,thump(72,.16),.9)),.4,.12),-12)
for i,(a,b,p) in enumerate(((10,'metal3',1.),(8,'metal1',1.06),(11,'metal7',.95)),1): save(f'grind_hit_{i}',room(mix(.62,(0,met(a,dur=.5,pitch=p),1.),(0,wm(b,dur=.28,pitch=.85*p),.6),(0,wood(24,dur=.2),.6),(0,thump(92,.16),1.),(.01,C('27-metal*/**/metal_grit_02*',dur=.45,pitch=1.1),.5)),.6,.16),-10.5,drive=2.4)
for i in(1,2): save(f'revert_{i}',mix(.52,(0,bp(nz(.46),700,5200)*np.sin(np.pi*np.linspace(0,1,int(.46*SR))**.42)**1.4,.55),(0,body(grains(.46,2600),step(1,dur=.05),int(.46*SR))*np.sin(np.pi*np.linspace(0,1,int(.46*SR))**.5),.22),(0,wood(23,dur=.12,pitch=1.2),.5)),-12)
for i,(a,b,c) in enumerate(((20,5,34),(21,2,22),(35,37,33),(8,34,29)),1): save(f'thud_{i}',room(mix(.42,(0,bodyh(a,dur=.34,pitch=.92),1.),(0,towel(b,dur=.26,pitch=.8),.55),(0,bodyh(c,dur=.3,pitch=.8),.7),(0,thump(58,.2),1.1)),.4,.10),-9.5,drive=2.4)
for i,(a,b,c) in enumerate(((3,6,2),(9,1,12),(12,4,8)),1): save(f'board_{i}',room(mix(.42,(0,wm('wood%d'%a,dur=.2,pitch=.9),1.),(.0,wm('metal%d'%min(9,b),dur=.12,pitch=.85),.4),(.06+.01*i,wm('wood%d'%c,dur=.18),.55),(.13,wm('metal6',dur=.1),.25),(0,thump(130,.09),.5)),.4,.14),-12.5)
save('bail_1',room(mix(.7,(0,wood(17,dur=.35),.8),(0,thump(60,.22),.9),(.05,hp(sw(9,dur=.2,pitch=.9),200),.8),(.10,wm('wood8',dur=.2),.6),(.22,wm('metal4',dur=.2),.4),(.30,wm('wood12',dur=.2),.5)),.5,.16),-11); save('bail_2',room(mix(.7,(0,wood(5,dur=.35),.8),(0,thump(56,.22),.9),(.04,hp(sw(3,dur=.2,pitch=.8),200),.8),(.14,wm('wood1',dur=.2),.6),(.27,wm('metal8',dur=.2),.4)),.5,.16),-11)
for i,o in enumerate(((1,2,3,5),(4,6,3,2)),1): save(f'crate_{i}',room(mix(1.1,*[(R.random()*.05+.05*k,crack(c,dur=.4,pitch=R.uniform(.85,1.1)),1.) for k,c in enumerate(o)],(0,wood(5,dur=.5,pitch=.8),1.1),(0,thump(60,.25),1.2),*[(.18+R.random()*.5,wm('wood%d'%R.integers(1,17),dur=.16,pitch=R.uniform(.8,1.3)),R.uniform(.2,.5)) for _ in range(9)]),.6,.18),-9,drive=2.6)
# ---- Technik
ed=C('elevatordoor/*',dur=2.2); oe=C('old-elev*/*',dur=1.8); gen=rd(F('steam-boiler*/*')).astype(float); gen/=np.abs(gen).max(); fan=rd(F('defect*/*')).astype(float); fan/=np.abs(fan).max()
save('lift_go',room(mix(1.7,(0,ed,1.),(.15,met(13,dur=.6,pitch=.7),.7),(.3,gen[:int(1.3*SR)]*np.linspace(0,1,int(1.3*SR)),1.0)),.6,.16),-13); save('lift_stop',room(mix(1.4,(0,met(12,dur=.8,pitch=.75),1.),(0,thump(50,.3),1.),(.08,oe,.5),(.42,C('metal-impact*/bong1.wav',dur=.9,pitch=1.9),.30)),.6,.2),-12)
save('lift',loop(gen[SR:SR*5]*.9+np.resize(fan,SR*4)*.35+bp(nz(4.),60,300)*.12,.4),-18)
wh=C('air-whoosh/*',dur=1.5,thr=.3); save('vent',room(mix(1.9,(0,wh,1.),(0,hiss(1,dur=1.5,pitch=.55),1.2),(0,bp(nz(1.4),180,1800)*np.exp(-np.arange(int(1.4*SR))/SR*2.4),.55),(0,thump(48,.4,drop=2.5),1.5)),.7,.2),-9.5,drive=2.2)
gt=mix(3.4,(0,oe,.8),(.1,met(12,dur=.9,pitch=.6),.8),(.3,np.resize(fan,int(2.7*SR)),.55),(.3,gen[:int(2.7*SR)],.8),*[(.35+k*.13,wm('metal%d'%R.integers(1,10),dur=.12,pitch=R.uniform(.7,.9)),.35) for k in range(19)],(2.95,met(10,dur=.45,pitch=.6),1.)); save('gate',room(gt,.8,.24),-12)
# ---- Belohnungen: Gitarre, Glocken, Becken
bell=lambda f,d,k,g=1.:sum(a*np.sin(2*np.pi*f*r*np.arange(int(d*SR))/SR)*np.exp(-np.arange(int(d*SR))/SR*k*q) for r,a,q in((1,1,1),(2.01,.5,1.5),(3.0,.28,2.2),(4.2,.14,3)))*g
def gtr(ns,d,rr=0,gain=26,pm=False):
    x=np.zeros(int((d+.1)*SR))
    for i,m in enumerate(ns): y=note(GN,m,d,rr+i); j=int(i*.005*SR); q=min(len(y),len(x)-j); x[j:j+q]+=y[:q]
    x/=np.abs(x).max(); return amp(x,gain)/np.abs(amp(x,gain)).max()
def cln(ns,d,rr=0,strum=.012):
    x=np.zeros(int((d+.15)*SR))
    for i,m in enumerate(ns): y=note(GN,m,d,rr+i); j=int(i*strum*SR); q=min(len(y),len(x)-j); x[j:j+q]+=y[:q]
    y=cleanamp(x/np.abs(x).max()); return y/np.abs(y).max()
crash=lambda v=16,d=1.8:C2('crash_17/cr/oh',d); 
def C2(p,d): f=dr(p,'*vl%d_rr1*'%(max(int(os.path.basename(q).split('vl')[1].split('_')[0]) for q in dr(p,'*vl*'))))[0]; x=rd(f).astype(float)[:int(d*SR)].copy(); x[-int(d*SR*.5):]*=np.linspace(1,0,int(d*SR*.5))**2; return x/np.abs(x).max()
sn=lambda:C2('snare_14/rimshot/top',.35); kd=lambda:C2('kick_24/kick/kick',.4)
save('trick',room(mix(.36,(0,cln([64],.3),1.),(0,bell(1318.5,.2,18),.22),(0,wm('wood15',dur=.05,pitch=1.4),.25)),.3,.12),-15)
save('clean',room(mix(.55,(0,wood(20,dur=.4,pitch=1.1),1.),(0,sn(),.55),(0,thump(60,.26),1.3),(.03,bell(1568,.4,10),.20),(.07,bell(2349,.4,11),.14)),.5,.16),-9.5,drive=2.4)
save('bank_1',room(mix(.9,(0,cln([64,68,71,76],.7),1.),(0,sn(),.35)),.5,.18),-12.5)
save('bank_2',room(mix(1.4,(0,gtr([52,59,64],.18),.9),(.13,gtr([57,64,69],.18,1),.9),(.26,gtr([59,66,71],.85,2),1.),(0,kd(),.9),(.13,sn(),.6),(.26,kd(),1.),(.26,crash(d=1.1),.5)),.6,.18),-10.5,drive=2.)
save('bank_3',room(mix(2.9,(0,gtr([40,47,52],.16),1.),(.12,gtr([40,47,52],.16,1),1.),(.24,gtr([43,50,55],.22,2),1.),(.42,gtr([45,52,57],.22,1),1.),(.60,gtr([52,59,64,68],2.0,0),1.1),(.60,gtr([40,47,52],2.0,1),.9),*[(t,kd(),1.) for t in(0,.24,.42,.60)],(.12,sn(),.8),(.33,sn(),.6),(.51,sn(),.9),(.60,crash(d=2.2),.8),(.60,thump(48,.6),1.2)),.9,.2),-8.5,drive=2.2)
save('special',room(mix(1.5,(0,C2('china_18/cn/oh',1.2)[::-1][-int(.45*SR):],.7),(.42,gtr([45,52,57,61],.9,1,34),1.),(.42,kd(),1.1),(.42,crash(d=1.),.6),(.42,thump(50,.4),1.)),.7,.2),-9)
save('goal',room(mix(2.0,*[(i*.11,cln([m],.5,i),.9) for i,m in enumerate((64,68,71,76))],(.44,gtr([52,59,64,68],1.2),.8),(.44,crash(d=1.3),.5),(.44,kd(),.8)),.7,.2),-10.5)
save('gap',room(mix(.9,(0,gtr([64,76],.12),.8),(.10,gtr([71,83],.6,1),.9),(0,sn(),.4),(.10,bell(1976,.4,9),.2)),.5,.18),-11.5)
co=lambda i,**k:C(f'coin-sounds-1/**/Coin{i}.mp3',**k)
save('cash',mix(.6,(0,co(0,dur=.4),.9),(.05,co(4,dur=.4),.7),(0,bell(1319,.35,13),.25),(.06,bell(1976,.42,11),.25)),-14)
save('letter',room(mix(1.1,(0,cln([64,71,76],.35),.9),(.13,cln([69,73,81],.8,1),1.),(0,bell(784,.6,8),.2),(.13,bell(1175,.7,7),.25)),.5,.2),-11.5)
save('tape',room(mix(1.7,(0,wm('wood3',dur=.1,pitch=.9),.9),(.07,wm('wood15',dur=.1),.7),(.16,cln([57,64,69],.3),.8),(.34,cln([60,67,72],.3,1),.8),(.52,cln([64,71,76,79],1.1,2),1.)),.7,.22),-11.5)
save('wheel',room(mix(2.0,*[(i*.085,bell(f,.9,4.5),.45) for i,f in enumerate((659,831,988,1319,1661,1976))],(.5,gtr([52,59,64,68,71],1.1,1),.6),(.5,crash(d=1.2),.4)),.8,.25),-11)
save('can',mix(.75,*[(t,wm('metal%d'%m,dur=.07,pitch=1.25),.8) for t,m in((0,1),(.075,4),(.15,1),(.225,4))],(.30,hp(hiss(3,dur=.42,pitch=.8),1500),1.),(.30,bp(nz(.40),2500,9500)*np.linspace(1,0,int(.40*SR)),.25)),-14)
save('clock',mix(.8,(0,wm('metal2',dur=.05),.8),(.10,wm('metal2',dur=.05,pitch=1.1),.8),*[(.20+k*.045,bell(2093 if k%2 else 1760,.12,22),.5) for k in range(10)]),-14)
save('power',room(mix(1.5,(0,C('power-up*/power_up_sound_v2_0.ogg',dur=1.3),.8),(.18,gtr([57,64,69],.8,2),.8),(.18,kd(),.8),(0,thump(70,.3,drop=3),.7)),.6,.18),-10.5)
save('secret',room(mix(2.6,*[(i*.16,cln([m],.9,i),.9) for i,m in enumerate((64,67,71,73,76))],(.8,cln([52,59,64,68,71],1.6,1,.03),1.)),1.2,.35),-12.5)
save('beep',mix(.2,(0,bell(988,.18,14),1.),(0,wm('wood15',dur=.05),.4)),-15); save('ui',mix(.1,(0,wm('wood14',dur=.08,pitch=1.3),1.),(0,bell(880,.08,40),.2)),-17)
t_=np.arange(int(1.5*SR))/SR; save('horn',room(sum(np.tanh(2.8*np.sin(2*np.pi*f*t_)) for f in(174.6,220,261.6))*np.clip(t_*30,0,1)*np.clip((1.5-t_)*7,0,1),.9,.25),-14)
# ---- Publikum lauter, Umgebungen je Ebene
for n_ in('crowd_1','crowd_2','crowd_3','ooh'): x=W.read(O+n_+'.wav'); y=x[1]/32768.; y=S.resample_poly(y,441,320) if x[0]==32000 else y; save(n_,y,{'crowd_1':-15,'crowd_2':-13,'crowd_3':-11.5,'ooh':-13}[n_],drive=1.3)
d=9.; b_=lambda a,b,g:bp(nz(d),a,b)/bp(nz(d),a,b).std()*g; tt=np.arange(int(d*SR))/SR
save('ambience',loop(b_(40,150,1.)+b_(200,900,.25)*(1+.5*np.sin(2*np.pi*tt/3))+np.resize(fan,int(d*SR))*.10,.8),-24)
drip=lambda f:np.sin(2*np.pi*np.cumsum(f*(1+.9*np.linspace(0,1,int(.05*SR))**2))/SR)*np.exp(-np.arange(int(.05*SR))/SR*70)
cel=b_(35,110,1.)+np.resize(lp(gen,320),int(d*SR))*.8; dr_=mix(d,*[(R.uniform(0,d-1),drip(R.uniform(900,1900)),R.uniform(.5,1.)) for _ in range(9)]); dr_=S.fftconvolve(dr_,ir(2.2,3800,.02,31)[:,0])[:len(dr_)]*2.2+dr_*.6; save('amb_cellar',loop(cel*.55+dr_*2.4,.8),-23)
gust=np.clip(.6+.4*lp(nz(d),.6)/lp(nz(d),.6).std(),.15,2.); wind=(b_(90,420,1.)+b_(420,1300,.32)*gust)*gust; bird=np.zeros(int(d*SR))
for _ in range(7):
    t0=R.uniform(0,d-1.2); f0=R.uniform(2600,4300)
    for k in range(int(R.integers(3,8))): m=int(.07*SR); q=np.linspace(0,1,m); y=np.sin(2*np.pi*np.cumsum(f0*(1+.22*np.sin(np.pi*q)*R.choice([-1,1])))/SR)*np.sin(np.pi*q)**2; i=int((t0+k*.11)*SR); bird[i:i+m]+=y*.8
save('amb_roof',loop(wind+S.fftconvolve(bird,ir(1.2,6000,.03,41)[:,0])[:len(bird)]*.5+bird*.9,.8),-23)
tot=0
for f in sorted(glob.glob(O+'*.wav')): tot+=os.path.getsize(f)
print(len(glob.glob(O+'*.wav')),'Dateien, %.1f MB'%(tot/1e6))
