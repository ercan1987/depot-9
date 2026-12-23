import sys; sys.path[:0]=['/home/claude/hafen/audio','/home/claude/mall/audio','/home/claude/work/music','/home/claude/work']
src=open('/home/claude/hafen/audio/sfxh.py').read(); exec(src[:src.index('for k in(1,2,3):   # Platscher')].replace("replace('/assets/mall/audio/','/assets/hafen/audio/')","replace('/assets/mall/audio/','/assets/flug/audio/')"))
sin=lambda f,t,p=0:np.sin(2*np.pi*f*t+p); saw=lambda p:S.sawtooth(2*np.pi*p)
def motor(f,d,jit=.02,sd=1):   # Sternmotor: Zündungen mit unregelmäßigen Schlägen
    r=np.random.default_rng(sd); y=np.zeros(int((d+.2)*SR)); a=0.; i=0
    while a<d:
        ff=f(a) if callable(f) else f; n=int(.07*SR); t=np.arange(n)/SR; x=np.sin(2*np.pi*(78+r.uniform(-4,4))*t)*np.exp(-t*60)*1.1+S.sosfilt(MB,r.normal(0,1,n))*np.exp(-t*95)*.9; put(y,a,x,r.uniform(.75,1.)*(1.15 if i%7==0 else 1.)); a+=1/ff*(1+r.normal(0,jit)); i+=1
    return y[:int(d*SR)]
MB=S.butter(2,[180,2200],'band',fs=SR,output='sos')
# Einzelgeräusche
d=2.0; t=T(d); st=S.square(2*np.pi*np.cumsum(9+2*np.minimum(t,.8))/SR)*.5+.5; an=bp(nz(d),500,3200)*st*(t<.85)*.35+saw(np.cumsum(140+30*st)/SR)*st*(t<.85)*.10; m=motor(lambda a:10+38*np.clip((a-.0)/.9,0,1),1.2,.08,3); y=an; put(y,.72,m,1.2); put(y,.70,thump(70,.25),1.); save('anlasser',room(y*np.minimum((d-t)/.25,1),.8,.12),-13)
y=np.zeros(int(1.3*SR)); [put(y,a,ting(f,.9,i),g) for i,(a,f,g) in enumerate(((0,1319,.8),(.05,1760,.8),(.10,2637,.7)))]; put(y,0,bp(nz(.35),1500,7000)*np.exp(-((T(.35)-.10)/.07)**2),.35); save('ring',room(y,1.1,.2),-15)
d=1.1; t=T(d); y=bp(nz(d),120,1400)*np.exp(-((t-.16)/.07)**2)*1.4+bp(nz(d),900,6000)*np.exp(-((t-.10)/.08)**2)*.5; put(y,.17,thump(58,.35),1.2); fl=bp(nz(d),400,3500)*(.5+.5*np.sign(sin(23,t)))*np.exp(-np.maximum(t-.2,0)*5)*(t>.2)*.35; save('schirm',room(y+fl,.9,.12),-13)
for k in(1,2): d=.55; t=T(d); f=np.cumsum(760-160*t/d+60*k+30*sin(31,t))/SR; y=(saw(f)*.4+sin(1,f)*.6)*np.exp(-t*7)*np.minimum(t/.01,1)+bp(nz(d),900,4200)*np.exp(-t*9)*.7; put(y,0,thump(80,.12),.7); save(f'quietsch_{k}',room(y,.7,.12),-15)
y=mix(2.6,(0,thump(40,.9),1.5),(0,bp(nz(1.6),80,5000)*np.exp(-T(1.6)*4.5),1.2),(.02,met(3,dur=1.2,pitch=.5),1.),(.09,met(6,dur=1.,pitch=.8),.8),(.22,met(2,dur=.9,pitch=1.1),.6),(.4,clk(1.6,14,5)*np.exp(-T(1.6)*2.2),1.),(1.1,met(5,dur=.7,pitch=1.6),.35)); save('krach',room(y,1.8,.3),-10)
d=.42; t=T(d); h=lambda d:sum(saw(np.cumsum(np.full(int(d*SR),f))/SR)*g for f,g in((415,.6),(523,.5)))*np.minimum(T(d)/.01,1)*np.minimum((d-T(d))/.02,1); y=np.zeros(int(.6*SR)); put(y,0,h(.13)); put(y,.19,h(.26)); save('hupe',room(bp(y,350,3800),.6,.1),-15)
for k in(1,2,3): y=mix(.7,(0,thump(110+14*k,.18),1.2),(0,bp(nz(.14),250,1600)*np.exp(-T(.14)*34),1.),(.05,met(3+k,dur=.18,pitch=2.4),.35),(.10,met(4+k,dur=.14,pitch=2.9),.30)); save(f'koffer_{k}',room(y,.5,.1),-14)
for k in(1,2): t=T(.35); f=np.cumsum(330+60*k-120*np.minimum(t/.05,1))/SR; y=sin(1,f)*np.exp(-t*24)+bp(nz(.35),400,2600)*np.exp(-t*55)*.9; z=np.zeros(int(.8*SR)); put(z,0,y); put(z,.17,y,.45); put(z,.29,y,.25); save(f'pylone_{k}',room(z,.5,.1),-14)
y=np.zeros(int(.75*SR)); t=T(.14); b=S.square(2*np.pi*1980*t)*np.minimum(t/.004,1)*np.minimum((.14-t)/.01,1); [put(y,a,lp(b,5200)) for a in(0,.21,.42)]; save('piep',room(y,.8,.18),-19)
def gl(f,d): t=T(d); return sum(a*np.sin(2*np.pi*f*q*t)*np.exp(-t*k) for q,a,k in((1,1,1.9),(2,.35,3.2),(3.01,.16,5),(4.2,.07,9)))*np.minimum(t/.004,1)
y=np.zeros(int(3.6*SR)); [put(y,a,gl(f,2.4),.8) for a,f in((0,659.3),(.42,523.3),(.84,587.3),(1.26,392.))]; save('gong',room(lp(y,3800),2.8,.45),-17)
# Schleifen
D=4.35; m=motor(46.,D,.012,7); t=T(D); ph=np.round(46*2/3*D)/D; pr=.72+.28*np.maximum(sin(np.round(30.6*D)/D,t),0)**2; w=bp(nz(D),200,1400)*pr*.5; tn=sum(sin(np.round(q*D)/D,t,q)*a for q,a in((61,.5),(92,.35),(184,.22),(276,.12))); seam('propeller',(m*.9+w+tn*.55)*pr,-16)
D=4.35; t=T(D); hum=sum(sin(np.round(q*D)/D,t+.0004*sin(6,t))*a for q,a in((120,.5),(240,.5),(480,.22),(724,.18),(1448,.10),(2172,.05))); seam('zug',hum*.5+bp(nz(D),150,900)*.32+clk(D,11,3)*.30+bp(nz(D),2500,6000)*.04,-19)
D=7.35; t=T(D); wh=sum(sin(np.round(q*D)/D,t+.0002*sin(np.round(1.1*D)/D,t))*a for q,a in((1840,.12),(2760,.08),(3680,.05),(460,.15))); seam('triebwerk',bp(nz(D),60,420)*1.0+bp(nz(D),400,2600)*.55*(1+.12*sin(np.round(2*D)/D,t))+bp(nz(D),2500,8000)*.18+wh,-17)
D=5.35; t=T(D); rl=np.zeros(len(t)); r=np.random.default_rng(3); [put(rl,a,bp(nz(.05),300,1800)*np.exp(-T(.05)*70),r.uniform(.4,1)) for a in np.arange(0,D-.06,.107)]; seam('band',rl*.7+bp(nz(D),90,500)*.35+sin(np.round(98*D)/D,t)*.25+sin(np.round(196*D)/D,t)*.12+bp(nz(D),2000,5000)*.05,-20)
D=9.35; t=T(D); seam('jet',bp(nz(D),45,260)*1.3*(1+.3*sin(2/D,t))+bp(nz(D),250,1200)*.55*(1+.25*sin(5/D,t))+bp(nz(D),1200,3600)*.12+sin(np.round(1210*D)/D,t)*.02,-17)
D=8.35; t=T(D); seam('wind',bp(nz(D),260,1100)*(1+.45*sin(3/D,t)+.25*sin(7/D,t,1))+bp(nz(D),1100,4200)*.35*(1+.5*sin(4/D,t,2)),-19)
D=24.35; t=T(D); r=np.random.default_rng(8); far=np.zeros(len(t)); put(far,2.,bp(nz(9.),60,520)*np.sin(np.pi*T(9.)/9.)**2,1.1); put(far,14.,bp(nz(8.),70,380)*np.sin(np.pi*T(8.)/8.)**2,.8); la=np.zeros(len(t))
for i in range(9):   # Feldlerche
    a=r.uniform(0,22.5); n=int(r.integers(6,16)); [put(la,a+k*.062,sin(1,np.cumsum(np.linspace(r.uniform(3200,4300),r.uniform(3200,5200),int(.05*SR)))/SR)*np.hanning(int(.05*SR)),r.uniform(.3,1.)) for k in range(n)]
rg=np.zeros(len(t)); [put(rg,a+r.uniform(-.1,.1),ting(r.choice([980,1310]),.2,int(i)),r.uniform(.05,.25)) for i,a in enumerate(np.arange(.4,23.4,1.15)) if r.random()<.55]; b2=np.zeros(len(t)); [put(b2,9.+i*.62,lp(sin(1180,T(.28)),2600),.6) for i in range(6)]
wi=bp(nz(D),140,700)*(1+.4*sin(2/D,t)+.25*sin(5/D,t,1)); seam('amb_flug',wi/wi.std()*.11+far*.45+room(la,1.2,.3)[:len(t)]*.10+rg*.35+room(lp(b2,1800),1.6,.6)[:len(t)]*.06,-26)
D=24.35; t=T(D); mu=np.zeros(len(t))
for i in range(120):   # Stimmengewirr
    f=r.uniform(95,230); n=int(r.uniform(.12,.32)*SR); u=np.arange(n)/SR; x=saw(np.cumsum(f*(1+.08*np.sin(2*np.pi*r.uniform(2,4)*u+r.uniform(0,6))))/SR); fo=r.uniform(380,820); x=bp(x,fo*.75,fo*1.3)+.4*bp(x,fo*2.2,fo*3.2); put(mu,r.uniform(0,D-.4),x*np.hanning(n),r.uniform(.2,1.))
ro=np.zeros(len(t)); 
for a in(3.,11.5,18.): put(ro,a,clk(3.2,17,int(a))*np.sin(np.pi*T(3.2)/3.2)**1.2,.6)
gg=np.zeros(len(t)); [put(gg,7.4+a,gl(f,2.2),.5) for a,f in((0,659.3),(.42,523.3))]; put(gg,8.6,lp(sum(bp(saw(np.cumsum(np.full(int(2.4*SR),q))/SR),500,1700) for q in(181,)),1700)*(.5+.5*np.sign(sin(3.7,T(2.4))))*np.hanning(int(2.4*SR))**.3,.5)
seam('amb_halle',room(mu*.9+ro*.5+lp(gg,2400)*.45,3.6,1.)[:len(t)]*.6+bp(nz(D),70,340)*.22+sin(np.round(100*D)/D,t)*.03,-25)
import glob
for f in sorted(glob.glob(O+'*.wav')): sr,x=W.read(f); x=x/32768; x=x if x.ndim==1 else x.mean(1); X=np.abs(np.fft.rfft(x))**2; fr=np.fft.rfftfreq(len(x),1/sr); print(os.path.basename(f),'%.2fs rms %.1f peak %.2f Schwerpunkt %d Hz'%(len(x)/sr,20*np.log10(np.sqrt((x**2).mean())+1e-9),np.abs(x).max(),(X*fr).sum()/X.sum()))
