import numpy as np, scipy.signal as S, scipy.io.wavfile as W
SR=32000; O='/home/claude/depot-9/assets/audio/'; R=np.random.default_rng(7)
n=lambda d:int(d*SR); T=lambda d:np.arange(n(d))/SR
def nz(d): return R.normal(0,1,n(d))
def bp(x,a,b,o=2): return S.sosfilt(S.butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2): return S.sosfilt(S.butter(o,a,'low',fs=SR,output='sos'),x)
def hp(x,a,o=2): return S.sosfilt(S.butter(o,a,'high',fs=SR,output='sos'),x)
def ex(d,k): return np.exp(-T(d)*k)
def modes(d,fs,ks,am): t=T(d); return sum(a*np.sin(2*np.pi*f*t+R.random()*6)*np.exp(-t*k) for f,k,a in zip(fs,ks,am))
def rev(x,d=.5,mix=.16):  # Hallenklang
    ir=nz(d)*np.exp(-T(d)*9); ir=lp(ir,3800); ir[:n(.012)]=0; ir/=np.sqrt((ir**2).sum()); y=np.concatenate([x,np.zeros(len(ir))]); return y+mix*S.fftconvolve(y,ir)[:len(y)]
def save(name,x,pk=.85): x=np.asarray(x); x=x/np.abs(x).max()*pk; W.write(O+name+'.wav',SR,(x*32767).astype(np.int16))
def loop(x,f=.12):  # nahtlos
    k=n(f); a=np.linspace(0,1,k); y=x[:-k].copy(); y[:k]=x[:k]*np.sqrt(a)+x[-k:]*np.sqrt(1-a); return y
def pad(d,*ev):
    y=np.zeros(n(d))
    for t,x in ev: i=n(t); m=min(len(x),len(y)-i); y[i:i+m]+=x[:m]
    return y
# Rollen: Urethan auf rauem Boden – Rauschen + Körnung + Trucks
def roll(lo,hi,grit,rumble,d=1.6):
    x=bp(nz(d),lo,hi)*.7+lp(nz(d),220)*rumble; c=np.zeros(n(d)); idx=R.integers(0,n(d),int(grit*d)); c[idx]=R.normal(0,1,len(idx))*5; x+=bp(c,900,5200)*1.2; am=1+.22*lp(nz(d),14)/lp(nz(d),14).std()*.5; return loop(x*am)
save('roll_concrete',roll(380,2600,420,2.2),.6); save('roll_wood',roll(160,1100,160,4.5),.62); save('roll_asphalt',roll(700,5200,1500,2.0),.6); save('roll_metal',roll(500,3800,700,2.6),.6)
# Grind auf Stahl
def grind(fs,d=1.4):
    x=bp(nz(d),1400,7500)*.8; e=nz(d)*np.clip(lp(nz(d),60)/lp(nz(d),60).std(),0,3)
    for f,q in fs: b,a=S.iirpeak(f,q,fs=SR); x+=S.lfilter(b,a,e)*2.6
    return loop(x*(1+.35*np.clip(lp(nz(d),25)/lp(nz(d),25).std(),-1.5,1.5)*.5))
save('grind_metal',grind([(1180,28),(2470,34),(3910,40),(5600,44)]),.6); save('grind_ledge',grind([(620,9),(1500,12),(2900,14)])+.0,.6); save('grind_wood',loop(bp(nz(1.4),180,1500)*(1+.4*np.sin(2*np.pi*31*T(1.4))))[:],.6)
wood=lambda d,f,k:modes(d,[f,f*1.83,f*2.71,f*4.2],[k,k*1.4,k*2,k*3],[1,.6,.4,.25])
click=lambda d,a,b,k:bp(nz(d),a,b)*ex(d,k)
save('ollie',rev(pad(.3,(0,click(.12,900,7000,70)*1.0),(0,wood(.18,410,38)*1.1),(.004,click(.06,2500,9000,120)*.8))))
save('land',rev(pad(.42,(0,wood(.25,190,24)*1.3),(0,click(.2,300,3200,34)*.9),(.028,wood(.2,240,30)*.8),(.03,click(.12,900,6000,60)*.6),(.0,modes(.2,[72],[20],[1.4])))))
save('catch',pad(.14,(0,click(.07,1400,7000,80)),(0,wood(.12,520,60)*.6)))
save('flip',pad(.2,(0,bp(nz(.2),1200,5200)*np.sin(np.pi*T(.2)/.2)**2*.5),(0,click(.05,2000,8000,110)*.7)))
save('grab',pad(.12,(0,click(.1,500,3000,50))))
save('push',pad(.3,(0,bp(nz(.28),350,3000)*np.sin(np.pi*np.clip(T(.28)/.28,0,1)**.6)**2*.7),(0,click(.05,200,1200,60)*.6)))
save('tick',pad(.1,(0,wood(.09,700,70)),(0,click(.05,1500,6000,100)*.5)))
save('bump',rev(pad(.3,(0,wood(.22,150,22)*1.2),(0,click(.14,250,2400,40)))))
save('grind_hit',rev(pad(.55,(0,modes(.5,[890,1740,2630,3870,5210],[11,14,18,24,30],[1,.8,.7,.5,.35])),(0,click(.12,1500,8000,50)*1.6),(0,wood(.14,300,40)*.8)),.5,.22))
save('revert',pad(.42,(0,bp(nz(.4),700,4200)*np.sin(np.pi*np.clip(T(.4)/.4,0,1)**.5)**1.5)))
b=pad(1.5,(0,modes(.3,[58,92],[14,18],[2.2,1.4])),(0,click(.25,120,1500,20)*1.5),(.10,wood(.25,230,20)*.9),(.24,modes(.25,[66],[18],[1.4])),(.25,click(.2,150,1800,26)),(.42,wood(.2,420,30)*.7),(.55,wood(.2,390,34)*.55),(.66,wood(.2,440,38)*.4),(.36,bp(nz(.7),250,1700)*ex(.7,4.5)*.5)); save('bail',rev(b,.6,.22))
c=pad(.9,(0,click(.3,300,5000,16)*1.4),*[(R.random()*.22,wood(.25,R.uniform(180,620),R.uniform(16,34))*R.uniform(.5,1)) for _ in range(12)],*[(.2+R.random()*.4,wood(.15,R.uniform(300,800),36)*.35) for _ in range(8)]); save('crate',rev(c))
bell=lambda f,d,k:modes(d,[f,f*2.01,f*3.0,f*4.2],[k,k*1.5,k*2.2,k*3],[1,.5,.28,.14])
save('cash',pad(.5,(0,bell(1319,.35,13)),(.07,bell(1976,.42,11))),.55); save('letter',pad(.8,(0,bell(784,.5,8)),(.08,bell(988,.5,8)),(.16,bell(1175,.6,7))),.55); save('tape',pad(1.2,(0,bell(523,.6,6)),(.1,bell(659,.6,6)),(.2,bell(784,.6,6)),(.32,bell(1047,.85,4.5))),.6)
save('special',pad(.9,(0,bp(nz(.6),400,6000)*np.linspace(0,1,n(.6))**2*.5),(.05,sum(S.sawtooth(2*np.pi*f*T(.8))*ex(.8,4) for f in(220,277.2,329.6))*.35)),.5)
save('goal',pad(1.3,*[(i*.11,bell(f,.8,5)) for i,f in enumerate((659,784,988,1319))]),.55); save('gap',pad(.45,(0,bell(1568,.3,12)),(.06,bell(2093,.35,11))),.5)
t=T(3.4); g=lp(np.sign(np.sin(2*np.pi*(46+3*np.sin(t*2))*t)),420)*.5+bp(nz(3.4),200,1800)*.22*(1+np.sign(np.sin(2*np.pi*9*t))*.5); 
for i in range(26): k=n(.12+i*.12); q=click(.09,900,5000,50)*1.1; g[k:k+len(q)]+=q
g*=np.clip(t*6,0,1)*np.clip((3.3-t)*5,0,1); save('gate',rev(g,.7,.25),.6)
save('beep',pad(.16,(0,np.sin(2*np.pi*880*T(.14))*ex(.14,12))),.4); save('horn',pad(1.5,(0,sum(np.tanh(2.5*np.sin(2*np.pi*f*T(1.3)))for f in(174.6,220,261.6))*np.clip(T(1.3)*30,0,1)*np.clip((1.3-T(1.3))*8,0,1))),.5); save('ui',pad(.08,(0,click(.06,1500,6000,70)),(0,np.sin(2*np.pi*620*T(.07))*ex(.07,50))),.4)
d=6.0; a=lp(nz(d),160)*1.6+bp(nz(d),200,900)*.25*(1+.5*np.sin(2*np.pi*T(d)/3)); save('ambience',loop(a,.6),.35)
