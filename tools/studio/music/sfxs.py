src=open('/home/claude/flug/audio/sfxf.py').read(); exec(src[:src.index('# Einzelgeräusche')].replace("replace('/assets/hafen/audio/','/assets/flug/audio/')","replace('/assets/hafen/audio/','/assets/studio/audio/')").replace("'/assets/flug/audio/'","'/assets/studio/audio/'"))
import os,shutil; os.makedirs(O,exist_ok=True); print(O)
V='/home/claude/depot-9/assets/flug/audio/'
for k in('bahn','kette','brake','shutter','rumms_1','rumms_2','wind','gong','ring','hupe'): shutil.copy(V+k+'.wav',O+k+'.wav')
def v8(f,d,jit=.03,sd=1,rauh=1.):   # Achtzylinder: ungleiche Zündfolge
    r=np.random.default_rng(sd); y=np.zeros(int((d+.2)*SR)); a=0.; i=0; pat=(1.,.72,.9,.62,1.,.8,.7,.88)
    while a<d: ff=f(a) if callable(f) else f; n=int(.06*SR); t=np.arange(n)/SR; x=np.sin(2*np.pi*(66+r.uniform(-3,3))*t)*np.exp(-t*52)*1.2+S.sosfilt(MB,r.normal(0,1,n))*np.exp(-t*85)*.8*rauh; put(y,a,x,pat[i%8]*r.uniform(.85,1.)); a+=1/ff*(1+r.normal(0,jit)+(.09 if i%2 else -.09)); i+=1
    return np.tanh(y[:int(d*SR)]*1.3)
# Einzelgeräusche
d=2.1; t=T(d); st=S.square(2*np.pi*8.5*t)*.5+.5; y=(bp(nz(d),400,2600)*st*.35+saw(np.cumsum(95+22*st)/SR)*st*.14)*(t<.62); put(y,.55,v8(lambda a:30+70*np.exp(-((a-.35)/.3)**2),1.5,.05,3),1.15); save('anlasser',room(y*np.minimum((d-t)/.3,1),.8,.12),-13)
for k in(1,2): d=1.1; t=T(d); f=np.cumsum(980+90*k+60*sin(23,t)-160*t)/SR; y=(sin(1,f)+.5*sin(1,2.02*f)+.35*bp(nz(d),700,2600))*np.minimum(t/.03,1)*np.exp(-t*2.6); save(f'reifen_{k}',room(y,.7,.12),-17)
y=mix(.6,(0,thump(150,.10),.9),(0,bp(nz(.10),900,6500)*np.exp(-T(.10)*70),1.4),(.004,bp(nz(.05),2500,9000)*np.exp(-T(.05)*120),1.)); save('klappe',room(y,.9,.22),-13)
def bumm(d,f,sd): t=T(d); y=bp(nz(d),35,300)*np.exp(-t*2.3)*1.5+bp(nz(d),300,3600)*np.exp(-t*4.5)*.9+clk(d,30,sd)[:len(t)]*np.exp(-t*2.8)*.8; put(y,0,thump(f,d*.7),1.6); return y
for k in(1,2): save(f'bumm_{k}',room(np.tanh(bumm(2.6,46-6*k,k)*1.6),2.2,.35),-9)
d=1.9; t=T(d); y=bp(nz(d),3000,9000)*(.6+.4*np.random.default_rng(3).random(len(t)))*np.minimum(t/.05,1)*np.minimum((d-t)/.05,1)+clk(d,40,9)*.5; save('lunte',room(y,.6,.08),-21)
d=5.2; t=T(d); e=np.minimum(t/.25,1)*np.exp(-np.maximum(t-1.4,0)*.75); y=(bp(nz(d),40,420)*1.5+bp(nz(d),420,3400)*.75+clk(d,55,4)*.55)*e; put(y,0,bumm(1.8,50,5),.7); save('raketenstart',room(np.tanh(y*1.4),2.,.3),-10)
y=np.zeros(int(1.2*SR)); [put(y,i*0,0*T(.01)) for i in()]; t=T(.12); b=sin(1046,t)*np.minimum(t/.004,1)*np.minimum((.12-t)/.01,1); put(y,0,b); save('countdown',room(y[:int(.4*SR)],.6,.15),-18)
def quak(d,f0,sd): 
    t=T(d); r=np.random.default_rng(sd); fz=np.cumsum(f0*(1+.18*np.sin(np.pi*t/d))+3*r.normal(0,1,len(t)))/SR; p=np.maximum(np.sin(2*np.pi*fz),0)**6; x=S.sosfilt(MB,p*r.normal(1,.35,len(t))); v=saw(fz*2.01)*.5+saw(fz)*.5; fo=np.interp(t,[0,.25*d,.6*d,d],[300,760,620,280]); y=bp(v,180,520)*1.2+bp(v,520,1150)*.9+x*.6+bp(nz(d),200,1400)*p*.8; return y*np.minimum(t/.05,1)*np.minimum((d-t)/.25,1)
y=np.zeros(int(3.4*SR)); put(y,0,quak(1.0,31,2)); put(y,.95,quak(2.2,24,4),1.3); put(y,0,bp(nz(3.2),30,120)*np.hanning(int(3.2*SR)),.8); save('quakor',room(np.tanh(y*1.8),2.6,.4),-10)
y=np.zeros(int(1.0*SR)); put(y,0,quak(.55,44,7)); put(y,.32,bp(nz(.3),300,2000)*np.exp(-T(.3)*9),.6); put(y,.30,thump(75,.25),1.); save('maul',room(np.tanh(y*1.5),1.4,.25),-12)
d=1.7; t=T(d); kn=sum(sin(1,np.cumsum(q*(1+.25*t/d+.02*sin(11,t)))/SR)*a for q,a in((210,.5),(335,.35),(530,.2)))*(np.random.default_rng(2).random(len(t))>.45)*np.minimum(t/.3,1)*np.minimum((d-t)/.1,1); save('knarren',room(bp(kn,150,2500)+clk(d,9,2)*.4,.9,.2),-18)
y=mix(2.2,(0,thump(48,.8),1.6),(0,bp(nz(1.2),60,3800)*np.exp(-T(1.2)*5.5),1.4),(.03,clk(1.4,22,6)*np.exp(-T(1.4)*3),1.2),(.09,bp(nz(.9),200,1800)*np.exp(-T(.9)*6),.8),(.25,bp(nz(1.6),500,5000)*np.exp(-T(1.6)*3),.18)); save('fassade',room(y,1.8,.3),-10)
for k in(1,2): d=4.6; t=T(d); r=np.random.default_rng(20+k); y=np.zeros(len(t)); [put(y,a,bp(nz(1.6),40,320+500*(a<.3))*np.exp(-T(1.6)*r.uniform(1.8,4)),r.uniform(.5,1.4)) for a in r.uniform(.0,1.8,9)]; save(f'donner_{k}',room(np.tanh(y*1.5)*np.minimum((d-t)/1.,1),3.,.5),-13)
for k in(1,2,3): y=mix(.5,(0,bp(nz(.06),250,1700)*np.exp(-T(.06)*60),1.4),(0,thump(120+20*k,.09),.8),(.05,bp(nz(.18),600,3800)*np.exp(-T(.18)*22),.5)); save(f'pappe_{k}',room(y,.5,.1),-14)
y=mix(1.6,(0,bp(nz(.22),500,7000)*np.exp(-T(.22)*16),1.1),(.02,bp(nz(1.3),120,900)*np.exp(-T(1.3)*3.2),1.),(0,thump(60,.3),.8)); save('feuerring',room(y,1.1,.2),-12)
y=np.zeros(int(.5*SR)); [put(y,a,ting(f,.4,i),g) for i,(a,f,g) in enumerate(((0,2093,.8),(.06,3136,.8)))]; put(y,0,bp(nz(.05),1500,8000)*np.exp(-T(.05)*90),1.); save('motiv',room(y,1.,.2),-14)
# Schleifen
D=3.35; m=v8(88.,D,.006,7,.8); t=T(D); seam('motor',m*.9+bp(nz(D),160,900)*.18,-15)
D=4.35; t=T(D); hum=sum(sin(np.round(q*D)/D,t+.0005*sin(np.round(5*D)/D,t))*a for q,a in((92,.6),(184,.4),(368,.24),(552,.16),(1104,.08))); seam('kran',hum*.55+bp(nz(D),200,1200)*.22+clk(D,7,3)*.22,-19)
D=5.35; t=T(D); r=np.random.default_rng(4); ru=np.zeros(len(t)); [put(ru,a,thump(r.uniform(38,62),.28)*1.+bp(nz(.28),90,700)*np.exp(-T(.28)*14)*.8,r.uniform(.5,1.2)) for a in np.arange(0,D-.3,.115)]; seam('fels',np.tanh(ru*.8)+bp(nz(D),35,220)*.8,-14)
D=9.35; t=T(D); tr=np.zeros(len(t)); r=np.random.default_rng(6); [put(tr,a,bp(nz(.012),1800,9000)*np.hanning(int(.012*SR)),r.uniform(.2,1.4)) for a in r.uniform(0,D-.02,900)]; seam('regen',bp(nz(D),900,9000)*.55+bp(nz(D),180,900)*.35+tr*.9,-19)
D=6.35; t=T(D); seam('feuer',bp(nz(D),60,500)*(1+.5*sin(4/D,t)+.3*sin(11/D,t,1))+bp(nz(D),500,2400)*.35*(1+.6*sin(7/D,t,2))+clk(D,9,5)*.5,-20)
D=6.35; t=T(D); pr=.75+.25*np.maximum(sin(np.round(13*D)/D,t),0); seam('windmaschine',(bp(nz(D),90,900)*1.+bp(nz(D),900,3600)*.4)*pr+sum(sin(np.round(q*D)/D,t)*a for q,a in((65,.35),(130,.25),(195,.12))),-18)
D=24.35; t=T(D); r=np.random.default_rng(8); gr=np.zeros(len(t))
for i in range(70): a=r.uniform(0,D-.7); f=r.choice([3900,4250,4600]); n=T(.5); put(gr,a,sin(f,n)*np.maximum(sin(27,n),0)**2*np.hanning(len(n))**.5,r.uniform(.1,.6))   # Grillen
far=np.zeros(len(t)); put(far,3.,bp(nz(8.),50,420)*np.sin(np.pi*T(8.)/8.)**2,.9); put(far,14.5,bp(nz(7.),60,380)*np.sin(np.pi*T(7.)/7.)**2,.7); ha=np.zeros(len(t)); [put(ha,a,mix(.3,(0,thump(190,.05),.8),(0,bp(nz(.05),700,4000)*np.exp(-T(.05)*80),1.)),g) for b in(5.,17.) for a,g in((b,.8),(b+.42,.9),(b+.83,1.),(b+1.9,.5))]; me=np.zeros(len(t)); put(me,10.2,lp(bp(saw(np.cumsum(np.full(int(1.6*SR),160)*(1+.1*sin(2.6,T(1.6))))/SR),500,1700)*(.5+.5*np.sign(sin(3.2,T(1.6)))),2200)*np.hanning(int(1.6*SR))**.3,.5)
wi=bp(nz(D),140,650)*(1+.4*sin(2/D,t)+.25*sin(5/D,t,1)); seam('amb_hof',wi/wi.std()*.09+far*.40+gr*.055+room(ha,1.6,.5)[:len(t)]*.10+room(me,2.2,.7)[:len(t)]*.16,-27)
D=24.35; t=T(D); y=sum(sin(np.round(q*D)/D,t,q)*a*(1+.5*sin(k/D,t,q)) for q,a,k in((55,.5,2),(82.4,.35,3),(110,.25,5),(164.8,.12,4),(220,.06,7))); pi=np.zeros(len(t)); [put(pi,a,sin(f,T(.10))*np.hanning(int(.10*SR)),g) for a,f,g in((4.,1244,.5),(4.16,1244,.5),(12.5,988,.5),(12.66,1244,.5),(19.4,1244,.5))]; ra=np.zeros(len(t))
for b in(6.,14.6,20.6): d_=r.uniform(1.2,2.); n=T(d_); put(ra,b,bp(saw(np.cumsum(r.uniform(100,150)*(1+.12*sin(2.9,n)))/SR)*(.5+.5*np.sign(sin(3.4,n)+.2))+nz(d_)*.5,600,2400)*np.minimum(n/.02,1),.35)
seam('amb_mond',y*.55+bp(nz(D),60,300)*.12+room(pi,3.,.8)[:len(t)]*.18+room(ra,1.6,.4)[:len(t)]*.07,-25)
D=24.35; t=T(D); at=bp(nz(D),50,360)*np.maximum(sin(np.round(.21*D)/D,t),0)**1.5; tp=np.zeros(len(t)); [put(tp,a,sin(1,np.cumsum(np.linspace(900,1700,int(.05*SR)))/SR)*np.hanning(int(.05*SR)),r.uniform(.2,.7)) for a in r.uniform(0,D-.1,16)]; si=np.zeros(len(t)); n=T(5.); put(si,8.,sin(1,np.cumsum(620+190*sin(.45,n))/SR)*np.hanning(len(n)),.5); kn_=np.zeros(len(t)); [put(kn_,a,bp(sin(1,np.cumsum(200*(1+.2*T(.9)))/SR)*(r.random(int(.9*SR))>.5),150,1500)*np.hanning(int(.9*SR)),.5) for a in(2.,11.,18.5)]
seam('amb_monster',at*1.2+bp(nz(D),70,300)*.18+room(tp,2.6,.8)[:len(t)]*.10+room(lp(si,900),3.,1.)[:len(t)]*.05+room(kn_,2.,.6)[:len(t)]*.14,-25)
import glob
for f in sorted(glob.glob(O+'*.wav')): sr,x=W.read(f); x=x/32768; x=x if x.ndim==1 else x.mean(1); X=np.abs(np.fft.rfft(x))**2; fr=np.fft.rfftfreq(len(x),1/sr); print(os.path.basename(f),'%.2fs rms %.1f peak %.2f Schwerpunkt %d Hz'%(len(x)/sr,20*np.log10(np.sqrt((x**2).mean())+1e-9),np.abs(x).max(),(X*fr).sum()/X.sum()))
