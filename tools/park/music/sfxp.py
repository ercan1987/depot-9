from organ import *
src=open('/home/claude/work/sfx3.py').read(); i=src.index('# ---- Rollen'); src=src[:i]; j=src.index('for f in glob.glob(O+'); exec(src[src.index('import glob'):j])
O='/home/claude/depot-9/assets/park/audio/'; os.makedirs(O,exist_ok=True); T=lambda d:np.arange(int(d*SR))/SR
def seam(name,x,rms): y=loop(np.asarray(x,float),.35); y=hp(y,35); y=y/np.sqrt((y**2).mean())*10**(rms/20); y=np.tanh(y*1.1)/1.1; W.write(O+name+'.wav',SR,(np.clip(y,-.97,.97)*32767).astype(np.int16))
def chirp(d,f0,f1,p=1.): t=T(d)/d; return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*t**p)/SR)
# Trampolin: Federn und Plane
for k,(f,s) in enumerate(((150,1.),(178,1.12)),1):
    d=1.1; t=T(d); sp=np.sin(2*np.pi*np.cumsum(f*(1+.55*np.exp(-t*7)*np.cos(2*np.pi*13*t)))/SR)*np.exp(-t*5.5); sp2=np.sin(2*np.pi*np.cumsum(f*2.03*(1+.5*np.exp(-t*7)*np.cos(2*np.pi*13*t+.4)))/SR)*np.exp(-t*7)*.45; save(f'boing_{k}',room(mix(d,(0,thump(62,.35),1.0),(0,sp+sp2,.8),(0,towel(3+k,dur=.3),.6),(.01,met(4+k,dur=.6,pitch=1.6*s),.22),(.05,sw(3,dur=.45),.4)),.4,.12),-13.5)
# Hau den Lukas: Schlag, Läufer hoch, Glocke
g=lambda f,d:sum(a*np.sin(2*np.pi*f*r*T(d))*np.exp(-T(d)*q) for r,a,q in((1,1,2.2),(2.0,.6,3),(2.74,.5,4),(3.76,.35,5),(5.4,.3,8),(8.1,.12,14)))
save('lukas',room(mix(2.3,(0,thump(55,.4),1.1),(0,wood(3,dur=.4),.8),(.05,chirp(.38,420,1500,1.6)*np.linspace(.3,.7,int(.38*SR)),.22),(.42,g(1180,1.8),.75),(.42,met(3,dur=.3,pitch=2.),.3)),.7,.16),-13)
# Gespenster: gleitende Stimme mit Hauch
def geist(f,d,seed,up):
    t=T(d); r=np.random.default_rng(seed); c=f*(1+up*np.sin(np.pi*t/d)**1.4)*(1+.035*np.sin(2*np.pi*(5+seed*.4)*t)); ph=2*np.pi*np.cumsum(c)/SR; x=S.sawtooth(ph,.3); y=0
    for a,b,gg in((420,620,1.),(780,980,.7),(2300,2900,.18)): y=y+bp(x,a,b)*gg
    y=y/np.abs(y).max()+bp(r.normal(0,1,len(t)),500,2600)*.10; return y*np.sin(np.pi*np.clip(t/d,0,1))**.7
for k,(f,d,u) in enumerate(((290,1.0,.5),(350,.9,.75),(240,1.25,.35)),1): save(f'spuk_{k}',room(geist(f,d,k,u),1.6,.45,3800),-17)
for k in(1,2): d=.75; t=T(d); save(f'spuk_weg_{k}',room(mix(d,(0,geist(480+60*k,.6,k+5,1.4),.9),(0,sw(2+k,dur=.5),.7),(.02,chirp(.3,900,2600+300*k)*np.exp(-T(.3)*8),.25)),1.0,.3),-15)
# Autoscooter-Hupe, Kamera, Bremse
t=T(.42); h=sum(S.square(2*np.pi*f*t,.4) for f in(392,494)); h=lp(hp(h,300),3200)*np.minimum(t/.01,1)*np.minimum((.42-t)/.04,1); save('horn_car',room(mix(.6,(0,bodyh(5,dur=.3),.9),(0,thump(80,.2),.8),(.05,h/np.abs(h).max(),.55)),.35,.1),-14)
save('shutter',mix(.5,(0,wood(5,dur=.06,pitch=2.6),.8),(.05,met(5,dur=.08,pitch=3.4),.4),(.11,wood(7,dur=.07,pitch=2.2),.7),(.15,bp(nz(.28),2500,8000)*np.linspace(.2,.5,int(.28*SR)),.10)),-15)
d=1.9; t=T(d); sq=sum(np.sin(2*np.pi*np.cumsum(f*(1-.10*t/d)+R.normal(0,22,len(t)))/SR)*a for f,a in((2150,.5),(3240,.3),(1420,.4))); hiss=bp(nz(d),1500,7500); save('brake',room(sq*np.sin(np.pi*np.clip(t/1.25,0,1))**.6*.45+hiss*(np.exp(-((t-1.35)/.18)**2)*.5+np.where(t>1.35,np.exp(-(t-1.35)*5),0)*.45)+bp(nz(d),60,400)*np.linspace(1,0,len(t))*.5,.6,.15),-17)
# ---- Schleifen
def clicks(d,rate,mk,jit=.004):
    y=np.zeros(int(d*SR)+SR); n=int(d*rate)
    for i in range(n): x=mk(i); a=int((i/rate+R.uniform(0,jit))*SR); y[a:a+len(x)]+=x*R.uniform(.75,1.05)
    y[:SR]+=y[int(d*SR):int(d*SR)+SR]; return y[:int(d*SR)]
D=4.35; n=int(D*SR); t=T(D); rum=bp(nz(D),32,150)*1.0+bp(nz(D),150,700)*.35*(1+.4*np.sin(2*np.pi*7*t)); jo=clicks(D,5.52,lambda i:np.concatenate([thump(70,.09),np.zeros(1200)])*.9+C('27-metal*/**/dull_metal_collision_02*',dur=.09+1200/SR,pitch=.8)[:int(.09*SR)+1200]*.5)[:n]; wh=bp(nz(D),700,3800)*.12*(1+.3*np.sin(2*np.pi*.9*t)); seam('bahn',rum/rum.std()*.5+jo*.9+wh/wh.std()*.10,-15)
D=3.35; ck=clicks(D,7.0,lambda i:mix(.13,(0,C('metal-impact-sounds/clink2.wav',dur=.12,pitch=.75+.03*(i%3)),.7),(0,wood(4+i%3,dur=.08,pitch=1.5),.7),(.0,thump(110,.07),.5))); mo=rd(F('motor-sound-effect/motor_looping_0.mp3')).astype(float); mo=np.resize(mo,int(D*SR)); seam('kette',ck+mo/np.abs(mo).max()*.25,-17)
D=5.35; t=T(D); mo=sum(np.sin(2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*w*t+p)))/SR)*a for f,a,w,p in((98,1,.4,0),(147,.6,.4,1),(196,.5,.6,2),(392,.22,.6,3),(119,.7,.3,4))); zz=bp(nz(D),2500,8000)*(R.random(len(t))<.004).astype(float); zz=S.fftconvolve(zz,np.exp(-np.arange(900)/160))[:len(t)]; seam('scooter',lp(mo,900)+zz/np.abs(zz).max()*.6+bp(nz(D),200,900)*.12,-18)
D=16.35; t=T(D); wi=bp(nz(D),150,900); wi*=(.55+.45*np.sin(2*np.pi*2*t/16+1)); bi=np.zeros(len(t))
for k in range(17):
    a=R.uniform(0,15.2); f=R.uniform(2600,4600); q=int(R.integers(2,6)); 
    for j in range(q):
        d=R.uniform(.05,.12); x=chirp(d,f*R.uniform(.9,1.15),f*R.uniform(.85,1.25))*np.sin(np.pi*T(d)/d)**1.5; i=int((a+j*.16)*SR); m=min(len(x),len(bi)-i); bi[i:i+m]+=x[:m]*R.uniform(.02,.07)
cr=np.zeros(len(t)); 
for k in range(5): x=met(2+k,dur=1.2,pitch=.55+.1*k); i=int((1.2+3*k)*SR); cr[i:i+len(x)]+=x[:len(cr)-i]*.05
fl=bp(nz(D),900,2600)*(.5+.5*np.sin(2*np.pi*3.4*t))**4*.05; seam('amb_park',wi/wi.std()*.10+room(bi,1.2,.35)[:len(t)]+room(cr,1.5,.4)[:len(t)]+fl,-27)
D=12.35; t=T(D); dr_=sum(np.sin(2*np.pi*f*t+2*np.sin(2*np.pi*w*t))*a for f,a,w in((55,1,.08),(58.3,.8,.16),(82.4,.5,.08),(116.5,.25,.24))); hu=bp(nz(D),300,520)*(.5+.5*np.sin(2*np.pi*t/6))**3; dp=np.zeros(len(t))
for a,mm in((1.,76),(3.,75),(5.5,76),(7.,72),(9.,71),(10.6,75)): x=glock(mm+12,1.6); i=int(a*SR); m=min(len(x),len(dp)-i); dp[i:i+m]+=x[:m]*.12
seam('amb_geist',dr_*.32+hu/hu.std()*.10+room(dp,2.4,.7)[:len(t)],-23)
# ---- Karussellorgel: eigener Walzer, 16 Takte
b=60/168; bar=3*b; NB=32; L=np.zeros(int((NB*bar+3)*SR)); add=lambda t0,x,g:L.__setitem__(slice(int(t0*SR),int(t0*SR)+len(x)),L[int(t0*SR):int(t0*SR)+len(x)]+x*g)
ch={'C':(48,(64,67,72)),'G7':(43,(62,65,71)),'F':(41,(65,69,72)),'Am':(45,(64,69,72)),'D7':(50,(66,69,72)),'G':(43,(62,67,71)),'E7':(40,(64,68,74))}
P1='C C G7 G7 G7 G7 C C C C F F D7 G7 C C'.split(); P2='Am E7 Am Am D7 D7 G G C E7 Am F C G7 C G7'.split()
M1=[[(0,79,1),(1,76,1),(2,79,1)],[(0,84,2),(2,83,1)],[(0,81,1),(1,77,1),(2,81,1)],[(0,86,2),(2,84,1)],[(0,83,1),(1,79,1),(2,83,1)],[(0,86,1),(1,89,1),(2,86,1)],[(0,88,1),(.5,86,.5),(1,84,1),(2,79,1)],[(0,76,2)],[(0,79,1),(1,76,1),(2,79,1)],[(0,88,2),(2,86,1)],[(0,84,1),(1,81,1),(2,84,1)],[(0,89,2),(2,88,1)],[(0,86,1),(1,81,1),(2,86,1)],[(0,83,1),(1,86,1),(2,89,1)],[(0,88,1),(1,84,1),(2,86,1)],[(0,84,2)]]
M2=[[(0,81,1.5),(1.5,83,.5),(2,84,1)],[(0,83,2),(2,80,1)],[(0,81,1),(1,76,1),(2,72,1)],[(0,76,2.5)],[(0,78,1.5),(1.5,79,.5),(2,81,1)],[(0,84,2),(2,81,1)],[(0,83,1),(1,79,1),(2,74,1)],[(0,79,2.5)],[(0,88,1),(1,86,.5),(1.5,84,.5),(2,79,1)],[(0,88,1),(1,86,1),(2,80,1)],[(0,84,2),(2,81,1)],[(0,81,1),(1,84,1),(2,89,1)],[(0,88,1.5),(1.5,86,.5),(2,84,1)],[(0,83,1),(1,81,1),(2,83,1)],[(0,84,1),(1,79,1),(2,76,1)],[(0,79,.5),(.5,81,.5),(1,83,.5),(1.5,86,.5),(2,89,.5),(2.5,83,.5)]]
for i in range(NB):
    c=(P1+P2)[i]; r,tr=ch[c]; mel=(M1+M2)[i]; t0=i*bar; add(t0,org(r,b*.8,'r'),.5); add(t0,org(r+12,b*.8,'p'),.45)
    for k in(1,2):
        for m in tr: add(t0+k*b,org(m,b*.42,'f'),.30)
    for s,m,l in mel: add(t0+s*b,org(m,l*b*.9,'p'),.55); add(t0+s*b,org(m+12,l*b*.9,'f'),.22); add(t0+s*b,glock(m+12,.8),.10); (i>=16) and add(t0+s*b,org(m-9 if m%12 in(4,9,11) else m-8,l*b*.9,'f'),.2)
    add(t0,thump(70,.25),.5); [add(t0+k*b,bp(nz(.06),3000,9000)*np.exp(-T(.06)*60),.10) for k in(1,2)]
n=int(NB*bar*SR); y=L[:n].copy(); y[:len(L)-n]+=L[n:]; y=np.interp(np.arange(n),np.arange(n),y); y*=1+.05*np.sin(2*np.pi*4*np.arange(n)/n*8); y=peak(hp(y,120),1400,3,.8); y=y+np.concatenate([y[-3000:],y[:-3000]])*.25; y=np.tanh(y/np.sqrt((y**2).mean())*.17*1.4)/1.4; W.write(O+'orgel.wav',22050,(np.clip(S.resample_poly(y,1,2),-1,1)*32767).astype(np.int16)); print('Orgel %.1fs'%(n/SR))
