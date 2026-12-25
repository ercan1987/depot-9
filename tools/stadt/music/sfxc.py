src=open('/home/claude/raum/audio/sfxr.py').read(); exec(src[:src.index('# Einzelgeräusche')].replace("/assets/raum/audio/'","/assets/stadt/audio/'",1).replace("for k in('motiv','kran','windmaschine')","for k in()"))
import os; os.makedirs(O,exist_ok=True); A='/home/claude/depot-9/assets/'
for z,q in dict(motor='studio/motor',wind='studio/wind',gong='flug/gong',rumms_1='studio/rumms_1',rumms_2='studio/rumms_2',foto='flug/shutter',ding='kinder/ring',amb_wasser='hafen/wellen',platsch_1='hafen/platsch_1',platsch_2='hafen/platsch_2',platsch_3='hafen/platsch_3',zugfahrt='studio/bahn').items(): shutil.copy(A+q.replace('/','/audio/')+'.wav',O+z+'.wav')
W0=lambda d,a=.005,r=.05:(lambda t:np.minimum(t/a,1)*np.clip((d-t)/r,0,1))(T(d)); gl=lambda F,d:np.cumsum(np.interp(T(d),np.linspace(0,d,len(F)),F))/SR
h=lambda d,fs=((415,.6),(523,.5)):sum(saw(np.cumsum(np.full(int(d*SR),float(f)))/SR)*g for f,g in fs)*W0(d,.01,.02)
y=np.zeros(int(.7*SR)); put(y,0,h(.34)); save('hupe_1',room(bp(y,350,3800),.6,.12),-16); y=np.zeros(int(.7*SR)); put(y,0,h(.11,((370,.6),(466,.5)))); put(y,.17,h(.3,((370,.6),(466,.5)))); save('hupe_2',room(bp(y,350,3800),.6,.12),-16)
save('tuer_1',room(mix(.5,(0,bp(nz(.02),900,6000)*np.exp(-T(.02)*160),.6),(.05,thump(92,.16),1.5),(.05,bp(nz(.12),120,1900)*np.exp(-T(.12)*34),1.2)),.4,.1),-13); save('tuer_2',room(mix(.5,(0,bp(nz(.03),900,6000)*np.exp(-T(.03)*130),.7),(.06,thump(78,.18),1.5),(.06,bp(nz(.14),120,1500)*np.exp(-T(.14)*30),1.2)),.4,.1),-13)
for k in(1,2,3): y=mix(.4,(0,sin(410+60*k,T(.25))*np.exp(-T(.25)*18),.6),(0,sin(1130+140*k,T(.2))*np.exp(-T(.2)*26),.45),(0,bp(nz(.03),900,7000)*np.exp(-T(.03)*130),.6)); save(f'leiter_{k}',room(y,.6,.14),-18)
y=np.zeros(int(1.2*SR)); [put(y,a,sum(sin(f*k,T(.7))*np.exp(-T(.7)*q)*g for k,q,g in((1,6,1.),(2.76,10,.4),(5.4,16,.2))),v) for a,f,v in((0,1318,.8),(.09,1760,1.))]; put(y,0,bp(nz(.05),2000,9000)*np.exp(-T(.05)*70),.8); [put(y,.18+i*.03,bp(nz(.03),3000,11000)*np.exp(-T(.03)*90),.3) for i in range(6)]; save('kasse',room(y,.7,.14),-15)
save('blip',room(sin(1,gl((620,760,700),.07))*W0(.07,.005,.03),.2,.05),-20); save('nein',room(mix(.45,(0,bp(saw(gl((220,215),.13)),150,2200)*W0(.13),.8),(.17,bp(saw(gl((165,158),.24)),150,2200)*W0(.24),.8)),.5,.1),-17)
for k in(1,2): y=np.zeros(int(.9*SR)); r=np.random.default_rng(k); [put(y,a,bp(nz(.07),700,5200)*np.hanning(int(.07*SR)),r.uniform(.6,1.)) for a in(0,.14,.3,.44,.62)]; save(f'kauen_{k}',room(y,.3,.06),-18)
d=.45; save('whoosh',room(bp(nz(d),500,4200)*np.hanning(int(d*SR))**1.5,.4,.1),-18)
save('korb',room(mix(.8,(0,bp(nz(.3),1800,9000)*np.hanning(int(.3*SR))**.6*(1+.6*sin(46,T(.3))),1.),(.02,sin(880,T(.3))*np.exp(-T(.3)*12),.25),(.3,thump(110,.12),.6)),.6,.14),-14)
for k,(a,b,c) in enumerate(((330,470,300),(250,380,230),(430,560,380)),1):   # „Hey!“ aus Stimmbandton und zwei Formanten
    d=.30; t=T(d); p=gl((a*.5,b*.5,c*.5),d); g=np.tanh(3*saw(p))*.6+nz(d)*.06; f1=np.interp(t,[0,d*.5,d],[560,480,320]); y=sum(bp(g,lo,hi)*np.interp(t,[0,d*.55,d],e) for lo,hi,e in((420,820,(1.,.7,.3)),(1500,2100,(.7,.8,.5)),(2100,2900,(.2,.6,.9)),(2600,3500,(.2,.3,.3)))); y=y*np.minimum(t/.03,1)*np.clip((d-t)/.09,0,1); put(y,0,bp(nz(.05),900,5000)*np.hanning(int(.05*SR)),.4); save(f'hey_{k}',room(y,.6,.14),-16)
# Schleifen
hl=lambda D,L:sum(sin(np.round(q*D)/D,T(D),p)*a for p,(q,a) in enumerate(L))
D=3.35; t=T(D); sl=np.maximum(0,sin(np.round(11.4*D)/D,t))**6; seam('rotor',bp(nz(D),50,900)*(.15+1.5*sl)+hl(D,((62,.35),(124,.2),(930,.05),(1410,.035)))*(1+.4*sl)+bp(nz(D),900,4200)*.10*(1+2*sl),-14)
D=3.35; t=T(D); pu=.6+.4*np.maximum(0,sin(np.round(23*D)/D,t))**2; seam('bootmotor',(hl(D,((46,.6),(92,.5),(138,.35),(230,.2),(368,.1)))+bp(nz(D),90,1100)*.5)*pu+bp(nz(D),500,5200)*.22*(1+.4*sin(np.round(2.2*D)/D,t)),-15)
D=2.35; t=T(D); seam('quietsch_reifen',bp(nz(D),900,2600)*.5+sum(sin(np.round(f*D)/D,t+.0006*sin(np.round(9*D)/D,t))*a for f,a in((1040,.35),(1310,.25),(1560,.18)))*(1+.4*sin(np.round(13*D)/D,t)),-18)
D=4.35; seam('vorbei',bp(nz(D),90,900)*.8+bp(nz(D),900,3600)*.35+hl(D,((58,.3),(87,.25),(116,.18),(174,.1))),-20); D=2.35; seam('spruehen',bp(nz(D),2600,11000)*(1+.15*sin(np.round(17*D)/D,T(D))),-20)
D=24.35; t=T(D); r=np.random.default_rng(6); au=np.zeros(len(t))
for a in r.uniform(.5,D-5,11): d=r.uniform(2.8,4.6); n=T(d); e=np.exp(-((n-d/2)/(d*.17))**2); put(au,a,(bp(nz(d),110,1100)*.8+bp(nz(d),1100,3600)*.25+sin(1,gl((r.uniform(88,120),r.uniform(74,86)),d))*.25)*e,r.uniform(.4,1.))
fern=np.zeros(len(t)); [put(fern,a,bp(h(r.uniform(.12,.4),((r.uniform(330,440),.6),(r.uniform(450,560),.5))),300,2600),r.uniform(.10,.3)) for a in r.uniform(1,D-2,7)]; n=T(6.); si=sin(1,np.cumsum(760+240*sin(.42,n))/SR)*np.hanning(len(n)); put(fern,12.,si,.10)
seam('amb_strasse',bp(nz(D),50,420)*.34*(1+.25*sin(2/D,t))+bp(nz(D),420,2400)*.07+au*.5+room(fern,3.2,.7)[:len(t)]*.5,-25)
vo=np.zeros(len(t))
for a in r.uniform(0,D-1.5,26):
    f=r.uniform(2400,4300); k=int(r.integers(2,6)); [put(vo,a+j*r.uniform(.10,.16),sin(1,gl((f,f*r.uniform(1.05,1.35),f*r.uniform(.85,1.)),.09))*np.hanning(int(.09*SR)),r.uniform(.15,.6)) for j in range(k)]
seam('amb_stadtpark',bp(nz(D),250,2600)*.10*(1+.5*sin(3/D,t))+bp(nz(D),50,300)*.08+room(vo,1.8,.4)[:len(t)]*.30,-29)
tr=np.zeros(len(t)); [put(tr,a,mix(.6,(0,sin(r.uniform(900,1700),T(.05))*np.exp(-T(.05)*60),1.)),r.uniform(.2,.7)) for a in r.uniform(1,D-1,9)]; su=np.zeros(len(t)); n=T(8.); put(su,8.,bp(nz(8.),40,600)*np.hanning(len(n)),1.)
seam('amb_ubahn',hl(D,((50,.30),(100,.24),(150,.10),(300,.05)))*.5+bp(nz(D),60,500)*.35+room(tr,2.8,.7)[:len(t)]*.35+su*.6,-27)
