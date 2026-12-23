import sys; sys.path[:0]=['/home/claude/mall/audio','/home/claude/work/music','/home/claude/work']
src=open('/home/claude/mall/audio/sfxm.py').read().split('\n'); k=next(i for i,l in enumerate(src) if l.startswith('for k in(1,2,3):   # Schaufenster'))
exec('\n'.join(src[:k]).replace('/assets/mall/audio/','/assets/hafen/audio/'))
def clk(d,rate,sd,g=1.):
    r=np.random.default_rng(sd); y=np.zeros(int((d+.3)*SR))
    for i in range(int(d*rate)): x=met(int(r.integers(1,8)),dur=.12,pitch=r.uniform(1.5,2.5)); a=int((i/rate+r.uniform(0,.03))*SR); m=min(len(x),len(y)-a); y[a:a+m]+=x[:m]*r.uniform(.15,1.)*g
    return y[:int(d*SR)]
def blub(f,d,up=1.6): t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+(up-1)*(t/d)**1.5))/SR)*np.exp(-t*(5/d))*np.minimum(t/.004,1)
def put(y,a,x,g=1.): i=int(a*SR); m=min(len(x),len(y)-i); m>0 and y.__setitem__(slice(i,i+m),y[i:i+m]+x[:m]*g)
for k in(1,2,3):   # Platscher: Aufschlag, Fontäne, Blasen
    r=np.random.default_rng(40+k); d=1.9; t=T(d); y=bp(r.normal(0,1,len(t)),250,2600)*np.exp(-t*9)*1.0+bp(r.normal(0,1,len(t)),1800,9000)*np.exp(-((t-.16)/.17)**2)*.55+bp(r.normal(0,1,len(t)),900,6000)*np.exp(-t*3.2)*.22; put(y,0,thump(62+6*k,.4),1.1)
    for _ in range(34): put(y,r.uniform(.12,1.5),blub(r.uniform(280,1100),r.uniform(.04,.12)),r.uniform(.05,.3))
    save(f'platsch_{k}',room(y,.7,.14),-12)
def horn(fs,d,at=.12): t=T(d); e=np.minimum(t/at,1)*np.minimum((d-t)/.22,1); x=sum(S.sawtooth(2*np.pi*np.cumsum(f*(1-.03*np.exp(-t*9))*(1+.0015*np.sin(2*np.pi*5*t+f)))/SR)*g for f,g in fs); x=lp(np.tanh(x*1.2),1500)+bp(nz(d),200,1400)*.05; return x*e
save('tute',room(np.concatenate([mix(1.75,(0,horn([(92,1),(116,.6),(184,.25)],1.7),1.)),np.zeros(int(.2*SR))]),2.4,.5),-12)
for k in(1,2): save(f'rumms_{k}',room(mix(1.6,(0,thump(44+4*k,.7),1.3),(0,met(2+k,dur=1.1,pitch=.42+.06*k),1.),(.02,met(5+k,dur=.8,pitch=.63),.7),(.05,clk(.7,22,30+k)*np.exp(-T(.7)*6),.5)),1.8,.32),-11)
def bell(f,d,sd): r=np.random.default_rng(sd); t=T(d); return sum(a*np.sin(2*np.pi*f*q*t+r.uniform(0,6))*np.exp(-t*k) for q,a,k in((.5,.5,1.1),(1,1,1.6),(1.19,.6,2.2),(1.5,.35,2.8),(2,.6,3.4),(2.52,.3,5),(3.01,.25,7),(4.1,.15,11),(5.4,.1,17)))+bp(r.normal(0,1,len(t)),2500,9000)*np.exp(-t*120)*.5
for k in(1,2): save(f'glocke_{k}',room(mix(2.4,(0,bell(640+14*k,2.3,k),1.),(.34 if k==2 else .0,bell(640+14*k,2.,k+5),.7 if k==2 else 0)),1.2,.2),-14)
for k in(1,2,3): save(f'klonk_{k}',room(mix(.9,(0,met(2+k,dur=.7,pitch=.62+.09*k),1.),(0,thump(105+10*k,.16),.8),(.03,met(4+k,dur=.4,pitch=1.05),.35)),1.0,.2),-13)
def ruf(f,l,sd):   # Möwenschrei: Tonhöhe steigt schnell, fällt lang, schnarrt
    r=np.random.default_rng(sd); t=T(l); u=t/l; p=f*(1+.42*np.exp(-((u-.18)/.16)**2)-.22*u); ph=2*np.pi*np.cumsum(p*(1+.012*np.sin(2*np.pi*41*t)))/SR; x=np.sin(ph)+.65*np.sin(2*ph+.4)+.42*np.sin(3*ph)+.2*np.sin(4*ph)+.12*np.sin(5*ph); x=x*(1+.35*np.sin(2*np.pi*37*t+r.uniform(0,6)))+bp(r.normal(0,1,len(t)),1800,5200)*.16; return x*np.minimum(t/.02,1)*np.minimum((l-t)/.07,1)*np.sin(np.pi*np.clip(u*.85+.12,0,1))**.6
def moew(sd,n,f=None): r=np.random.default_rng(sd); y=np.zeros(int((n*.42+.7)*SR)); f=f or r.uniform(780,980); a=0; [(put(y,(a:=a+(0 if i==0 else r.uniform(.24,.36))),ruf(f*(1-.03*i)*r.uniform(.98,1.03),(.52 if i==0 else .26)*r.uniform(.9,1.1),sd*9+i),1. if i==0 else .75)) for i in range(n)]; return y
for k,n in((1,1),(2,3),(3,4)): save(f'moewe_{k}',room(moew(k+3,n),1.1,.16),-15)
for k in(1,2): shutil.copy(f'/home/claude/depot-9/assets/park/audio/boing_{k}.wav',O)
# ---- Schleifen
def wave(D,n,lo,hi,sd):   # Dünung: jede Welle rollt an und bricht
    r=np.random.default_rng(sd); t=T(D); y=np.zeros(len(t)); w=bp(nz(D),lo,hi); w2=bp(nz(D),hi*.7,hi*2.6)
    for i in range(n): c=(i+r.uniform(.2,.8))*D/n; q=t-c; e=np.where(q<0,np.exp(-(q/.75)**2),np.exp(-q/1.15)); y+=w*e*r.uniform(.6,1.)+w2*np.where(q<.1,np.exp(-((q-.1)/.28)**2),np.exp(-(q-.1)/.8))*.35*r.uniform(.5,1.)
    return y
D=16.35; y=wave(D,5,140,900,3)+bp(nz(D),120,600)*.12; r=np.random.default_rng(9)
for _ in range(46): put(y,r.uniform(0,16),blub(r.uniform(240,700),r.uniform(.05,.16)),r.uniform(.03,.16))
seam('wellen',y,-21)
D=6.35; t=T(D); f=11.; ph=(t*f)%1; knock=np.exp(-ph*9)*np.sin(2*np.pi*62*t)*1.1+np.exp(-ph*16)*bp(nz(D),300,1700)*.55; ex=S.sawtooth(2*np.pi*f*2*t+.6*np.sin(2*np.pi*f*t)); seam('schlepper',lp(knock+lp(ex,240)*.5,2400)*(1+.12*np.sin(2*np.pi*f/4*t))+bp(nz(D),200,1200)*.12,-17)
D=5.35; t=T(D); hum=sum(np.sin(2*np.pi*q*t+.25*np.sin(2*np.pi*3*t))*a for q,a in((98,1),(147,.4),(196,.7),(392,.28),(588,.16),(1176,.06))); seam('kran',hum*.35+S.sawtooth(2*np.pi*430*t+.5*np.sin(2*np.pi*7*t))*.03+clk(D,8,12)*.35+bp(nz(D),1500,4000)*.05,-19)
D=21.35; y=np.zeros(int(D*SR)); r=np.random.default_rng(21)
for i in range(9): x=moew(50+i,int(r.integers(1,5)),r.uniform(720,1050)); put(y,r.uniform(0,18.5),lp(x,r.uniform(2200,6000)),r.uniform(.15,.75))
seam('moewen',room(y,1.8,.5)[:len(y)],-25)
D=24.35; t=T(D); wind=bp(nz(D),110,520)*(1+.45*np.sin(2*np.pi*t*2/24)+.25*np.sin(2*np.pi*t*5/24+1)); see_=wave(D,6,100,520,8)*.55; far=np.zeros(len(t)); r=np.random.default_rng(12)
for a in(3.,3.9,14.2): put(far,a,lp(met(int(r.integers(1,8)),dur=1.,pitch=.5),1400),.5)
put(far,8.5,lp(horn([(74,1),(111,.5)],2.6,.4),420),.55); x=np.zeros(len(t))
for i in range(5): put(x,r.uniform(0,21),lp(moew(80+i,int(r.integers(2,5)),r.uniform(700,950)),1900),r.uniform(.12,.35))
rig=np.zeros(len(t)); [put(rig,q+r.uniform(-.05,.05),ting(r.choice([1480,1720]),.12,int(i)),r.uniform(.02,.09)) for i,q in enumerate(np.arange(.3,23.6,.62)) if r.random()<.6]
seam('amb_hafen',wind/wind.std()*.10+see_*.45+room(far+x,3.4,.8)[:len(t)]*.42+rig*.8,-26)
import glob
for f in sorted(glob.glob(O+'*.wav')): sr,x=W.read(f); x=x/32768; x=x if x.ndim==1 else x.mean(1); X=np.abs(np.fft.rfft(x))**2; fr=np.fft.rfftfreq(len(x),1/sr); print(os.path.basename(f),'%.2fs rms %.1f peak %.2f Schwerpunkt %d Hz'%(len(x)/sr,20*np.log10(np.sqrt((x**2).mean())+1e-9),np.abs(x).max(),(X*fr).sum()/X.sum()))
