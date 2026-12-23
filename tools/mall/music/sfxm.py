from synth import *
src=open('/home/claude/work/sfx3.py').read(); i=src.index('# ---- Rollen'); src=src[:i]; j=src.index('for f in glob.glob(O+'); exec(src[src.index('import glob'):j])
import shutil; O='/home/claude/depot-9/assets/mall/audio/'; os.makedirs(O,exist_ok=True); T=lambda d:np.arange(int(d*SR))/SR
def seam(name,x,rms): y=loop(np.asarray(x,float),.35); y=hp(y,35); y=y/np.sqrt((y**2).mean())*10**(rms/20); y=np.tanh(y*1.1)/1.1; W.write(O+name+'.wav',SR,(np.clip(y,-.97,.97)*32767).astype(np.int16))
def chirp(d,f0,f1,p=1.): t=T(d)/d; return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*t**p)/SR)
def ting(f,d,sd): r=np.random.default_rng(sd); t=T(d); return sum(a*np.sin(2*np.pi*f*q*t+r.uniform(0,6))*np.exp(-t*k) for q,a,k in((1,1,14),(1.52,.7,20),(2.31,.5,30),(3.17,.35,44),(4.4,.2,60)))
for k in(1,2,3):   # Schaufenster: Schlag, Bruch, Splitterregen
    r=np.random.default_rng(k); d=1.7; y=np.zeros(int(d*SR)); t=T(d); y+=bp(r.normal(0,1,len(t)),1800,11000)*np.exp(-t*16)*.9; y[:int(.3*SR)]+=thump(90,.3)[:int(.3*SR)]*.7
    for _ in range(95): a=min(1.35,abs(r.normal(.0,.42))+.004); x=ting(r.uniform(2300,7800),r.uniform(.05,.26),int(r.integers(1e6)))*r.uniform(.05,.42)*np.exp(-a*1.3); i=int(a*SR); m=min(len(x),len(y)-i); y[i:i+m]+=x[:m]
    save(f'glas_{k}',room(y,.8,.18),-13)
for k in(1,2,3): save(f'kegel_{k}',room(mix(.6,(0,wood(2+k,dur=.3,pitch=1.55+.12*k),1.),(.035+.01*k,wood(5+k,dur=.25,pitch=1.9),.6),(.09,wood(3+k,dur=.2,pitch=2.2),.3)),.9,.16),-15)
for k,(a,b) in enumerate(((900,260),(1100,320)),1): d=.75; t=T(d); q=S.square(2*np.pi*np.cumsum(a+(b-a)*(t/d)**.6+90*np.sin(2*np.pi*22*t))/SR,.3)*np.exp(-t*3.2); save(f'robot_{k}',room(mix(1.,(0,bodyh(3+k,dur=.3),.8),(0,met(3+k,dur=.4,pitch=.9),.7),(.03,lp(hp(q,300),4200),.30),(.45,ting(1800,.3,3),.12)),.5,.12),-14)
rat=lambda d,rate,sd:clk(d,rate,sd)
def clk(d,rate,sd,g=1.):
    r=np.random.default_rng(sd); y=np.zeros(int((d+.3)*SR))
    for i in range(int(d*rate)): x=met(int(r.integers(1,8)),dur=.12,pitch=r.uniform(1.5,2.5)); a=int((i/rate+r.uniform(0,.03))*SR); m=min(len(x),len(y)-a); y[a:a+m]+=x[:m]*r.uniform(.15,1.)*g
    return y[:int(d*SR)]
save('wagen_an',room(mix(.9,(0,met(4,dur=.5,pitch=1.2),.9),(.02,clk(.5,26,4)*np.exp(-T(.5)*5),.8),(0,thump(110,.15),.6),(.05,bodyh(6,dur=.2),.5)),.4,.1),-14)
for k in(1,2): save(f'wagen_rums_{k}',room(mix(1.1,(0,met(5+k,dur=.7,pitch=.85+.1*k),1.),(0,thump(75,.3),1.),(.01,clk(.8,34,9+k)*np.exp(-T(.8)*5.5),1.)),.6,.14),-12)
d=.9; t=T(d); save('wagen_drift',room(bp(nz(d),900,3600)*np.sin(np.pi*t/d)**.7*(1+.4*np.sin(2*np.pi*38*t))*.6+sum(np.sin(2*np.pi*np.cumsum(f+60*np.sin(2*np.pi*6*t))/SR)*a for f,a in((1240,.3),(1870,.18)))*np.sin(np.pi*t/d)**2+clk(d,30,3)*.4,.4,.1),-16)
save('tor',room(mix(.6,(0,glock(84,.5),.7),(.06,glock(91,.5),.7)),.5,.15),-17)
for k in(1,2): shutil.copy(f'/home/claude/depot-9/assets/park/audio/boing_{k}.wav',O)
# ---- Schleifen
D=3.35; t=T(D); roll=bp(nz(D),90,520)*.8+bp(nz(D),1400,5200)*.22*(1+.5*np.sin(2*np.pi*15*t)); seam('wagen',roll/roll.std()*.2+clk(D,24,5)*.75,-17)
D=4.35; t=T(D); mo=sum(np.sin(2*np.pi*f*t+.3*np.sin(2*np.pi*2.3*t))*a for f,a in((50,1),(100,.7),(150,.35),(200,.4),(301,.12))); st_=clk(D,3.75,7)*.35; seam('rolltreppe',lp(mo,700)*.3+bp(nz(D),200,1500)*.10+st_,-21)
D=16.35; y=np.zeros(int(D*SR)); r=np.random.default_rng(5)
def pt(t0,ms,l,k,g,kind):
    for i,m in enumerate(ms):
        if m: n=int(l*SR); x=(S.square(2*np.pi*440*2**((m-69)/12)*np.arange(n)/SR,k)*np.linspace(1,.2,n)); a=int((t0+i*l)*SR); q=min(n,len(y)-a); q>0 and y.__setitem__(slice(a,a+q),y[a:a+q]+x[:q]*g)
for i in range(4): pt(i*4.,[60,67,72,76,79,76,72,67]*4,.125,.25,.22,0); pt(i*4.+.5,[0,84,0,86,88,0,84,0,79,0,81,0,84,0,0,0],.18,.5,.14,0)
for i in range(16): a=r.uniform(0,15.5); f0=r.uniform(300,1800); x=np.sign(chirp(.28,f0,f0*r.choice([.35,2.6]),.7))*np.linspace(1,0,int(.28*SR)); k=int(a*SR); y[k:k+len(x)]+=x[:len(y)-k]*.13
for i in range(6): a=r.uniform(0,15); x=bp(nz(.35),200,3000)*np.exp(-T(.35)*9); k=int(a*SR); y[k:k+len(x)]+=x[:len(y)-k]*.4
seam('arcade',room(lp(hp(y,250),4300),1.0,.35)[:len(y)],-20)
D=12.35; t=T(D); su=sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*w*t))*a for f,a,w in((41,1,.08),(55,.8,.13),(82,.4,.2))); wal=np.zeros(len(t))
for a,f0,f1,l in((.8,180,320,2.6),(4.6,300,140,3.2),(8.7,160,380,2.4)): x=np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*np.sin(np.pi*T(l)/l*.8)**2+6*np.sin(2*np.pi*4*T(l)))/SR)*np.sin(np.pi*T(l)/l)**1.2; i=int(a*SR); wal[i:i+len(x)]+=x[:len(wal)-i]
pr=clk(D,24,2)*.08; seam('kino',su*.25+room(wal,2.6,.8)[:len(t)]*.55+pr+bp(nz(D),300,1200)*.02,-22)
D=16.35; t=T(D); hu=sum(np.sin(2*np.pi*f*t+q)*a for f,a,q in((50,.7,0),(100,1,.4),(200,.4,1),(300,.22,2),(400,.12,3))); air=bp(nz(D),120,900)*(1+.25*np.sin(2*np.pi*t*2/16)); dr_=np.zeros(len(t)); r=np.random.default_rng(8)
for i in range(13): x=np.sin(2*np.pi*np.cumsum(r.uniform(900,1700)*(1+.6*np.exp(-T(.16)*60)))/SR)*np.exp(-T(.16)*34); k=int(r.uniform(0,15.8)*SR); dr_[k:k+len(x)]+=x[:len(dr_)-k]*r.uniform(.3,1)
bz=S.sawtooth(2*np.pi*100*t)*(np.interp(t,np.arange(0,17,.25),(r.random(68)>.80).astype(float))); seam('amb_mall',hu*.02+air/air.std()*.10+room(dr_,2.6,.9)[:len(t)]*.16+hp(bz,1500)*.05,-28)
# ---- Fahrstuhlmusik: Bossa in F, billiger Deckenlautsprecher
bpm=118; b=60/bpm; NB=16; L=np.zeros(int((NB*4*b+2)*SR)); add=lambda t0,x,g:L.__setitem__(slice(int(t0*SR),int(t0*SR)+len(x)),L[int(t0*SR):int(t0*SR)+len(x)]+x*g)
CH=[(41,(64,67,69,72)),(38,(65,69,72,76)),(43,(65,69,70,74)),(36,(64,67,70,74)),(41,(64,67,69,72)),(38,(66,69,72,76)),(43,(65,69,71,74)),(36,(64,67,70,74))]*2
ML=[[(0,81,1.5),(1.5,79,.5),(2,76,2)],[(0,77,1),(1,76,.5),(1.5,74,2.)],[(.5,74,.5),(1,77,1),(2,81,1),(3,79,1)],[(0,76,3)],[(0,81,1.5),(1.5,84,.5),(2,81,1),(3,79,1)],[(0,78,1),(1,81,2)],[(.5,79,.5),(1,77,1),(2,74,1),(3,71,1)],[(0,72,3)]]*2
for i in range(NB):
    r0,ch=CH[i]; t0=i*4*b
    for k,m,l in((0,0,1.4),(1.5,7,.5),(2,7,1.4),(3.5,0,.5)): add(t0+k*b,osc(r0+m,l*b,'tri')*adsr(int(l*b*SR),.006,.2,.6,.04),.7)
    for k in(0,.75,1.5,2.5,3.25): [add(t0+k*b,pluck(m,b*.4,.5,'tri'),.45) for m in ch]
    for k,m,l in ML[i]: add(t0+k*b,osc(m,l*b,'tri',0,.008)*adsr(int(l*b*SR),.03,.3,.8,.06),.55); add(t0+k*b,osc(m-3 if (m-3)%12 not in(1,6,8) else m-4,l*b,'tri',0,.008)*adsr(int(l*b*SR),.03,.3,.8,.06),.25)
    for k in np.arange(0,4,.5): add(t0+k*b,bp(nz(.05),5000,11000)*np.exp(-T(.05)*70),.13 if k%1 else .22)
    for k in(0,1.5,3): add(t0+k*b,wood(4,dur=.08,pitch=2.4),.16)
n=int(NB*4*b*SR); y=L[:n].copy(); y[:len(L)-n]+=L[n:]; y=lp(hp(y,320),3600); y=y+room(y,.7,.2)[:n]*.4; y=np.tanh(y/np.sqrt((y**2).mean())*.18*1.4)/1.4; W.write(O+'muzak.wav',22050,(np.clip(S.resample_poly(y,1,2),-1,1)*32767).astype(np.int16))
for f in sorted(glob.glob(O+'*.wav')): sr,x=W.read(f); x=x/32768; print(os.path.basename(f),'%.2fs rms %.1f peak %.2f'%(len(x)/sr,20*np.log10(np.sqrt((x**2).mean())+1e-9),np.abs(x).max()))
