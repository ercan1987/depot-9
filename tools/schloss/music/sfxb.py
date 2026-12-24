src=open('/home/claude/raum/audio/sfxr.py').read(); exec(src[:src.index('# Einzelgeräusche')].replace("/assets/raum/audio/'","/assets/schloss/audio/'",1).replace("for k in('motiv','kran','windmaschine')","for k in('lunte','knarren','donner_1','donner_2','feuer','motiv')"))
print(O); note=lambda m:440*2**((m-69)/12)
def pfeife(m,d):   # Orgelpfeife
    t=T(d); f=note(m); return sum(sin(f*k,t,k)*a for k,a in((.5,.25),(1,.6),(2,.45),(3,.25),(4,.25),(6,.1)) if f*k<9000)*np.minimum(t/.03,1)*np.clip((d-t)/.12,0,1)+bp(nz(d),800,3000)*np.exp(-t*30)*.15
def bim(m,d,v=1.): t=T(d); f=note(m); return v*sum(sin(f*k,t,i)*np.exp(-t*q)*a for i,(k,a,q) in enumerate(((.5,.8,.45),(1,.9,.7),(1.19,.6,1.),(1.5,.4,1.3),(2,.5,1.7),(2.66,.3,2.6),(3.98,.2,4.),(5.4,.12,6.))))
# Einzelgeräusche
for k in(1,2,3):   # Wiehern: absinkendes Trillern mit Atem
    d=1.55; t=T(d); r=np.random.default_rng(k); f=np.interp(t,[0,.12,.35,d],[700,1500+120*k,1250,420])*(1+.09*np.sin(2*np.pi*(11+k)*t)*np.minimum(t/.2,1)); p=np.cumsum(f)/SR; y=(saw(p)*.5+saw(p*2.01)*.25)*(.55+.45*np.sin(2*np.pi*(11+k)*t+1)); y=bp(y,500,4200)+bp(nz(d),900,5000)*.28*(.5+.5*np.sin(2*np.pi*(11+k)*t)); save(f'wiehern_{k}',room(y*np.minimum(t/.05,1)*np.minimum((d-t)/.4,1),2.,.4),-15)
y=mix(.7,(0,bp(nz(.18),600,7000)*np.linspace(0,1,int(.18*SR))**3,.6),(.18,bp(nz(.05),1500,12000)*np.exp(-T(.05)*110),2.),(.18,thump(210,.04),.7)); save('peitsche',room(y,.9,.2),-13)
y=np.zeros(int(2.4*SR)); [put(y,i*.055,ting(note(m),1.3,i),.6) for i,m in enumerate((76,79,83,86,88,91,95,98,100,103))]; put(y,0,bp(nz(1.4),2000,9000)*np.hanning(int(1.4*SR)),.25); save('zauber',room(y,2.2,.45),-15)
y=np.zeros(int(1.6*SR)); r=np.random.default_rng(3); [put(y,a,ting(r.uniform(2300,5200),.5,i),r.uniform(.2,.7)) for i,a in enumerate(r.uniform(0,.8,22))]; put(y,0,thump(120,.12),.8); put(y,.02,bp(nz(.4),300,2000)*np.exp(-T(.4)*9),.3); save('leuchter',room(y,1.6,.35),-15)
d=2.8; y=mix(d,(0,thump(38,1.3),2.6),(0,bp(nz(.05),500,9000)*np.exp(-T(.05)*60),1.6),(0,bp(nz(2.2),40,2400)*np.exp(-T(2.2)*3.2),1.7),(.18,bp(nz(2.),60,500)*np.exp(-T(2.)*2.),.8)); save('kanone',room(np.tanh(y*1.8),2.8,.4),-7)
y=mix(1.1,(0,thump(95,.12),1.),(0,bp(nz(.06),300,2400)*np.exp(-T(.06)*70),1.),(.06,sin(note(62),T(.9))*np.exp(-T(.9)*4.),.35),(.06,sin(note(69),T(.9))*np.exp(-T(.9)*4.),.30),(.16,sin(note(74),T(.8))*np.exp(-T(.8)*4.),.30)); save('rune',room(y,1.6,.4),-14)
d=2.2; t=T(d); y=bp(nz(d),60,900)*(.6+.4*np.random.default_rng(1).random(len(t)))*np.minimum(t/.15,1)*np.minimum((d-t)/.3,1)+clk(d,26,4)*.6; put(y,0,thump(60,.3),1.); put(y,1.8,thump(52,.35),1.4); save('steintor',room(y,1.8,.3),-12)
y=np.zeros(int(5.*SR))   # Orgelfanfare in d-Moll (eigene Tonfolge)
for a,ms,l in((0,(50,62,65,69),.45),(.5,(50,62,67,70),.45),(1.,(49,61,64,69,73),.9),(2.,(46,58,65,70,74),.45),(2.5,(45,57,64,69,73),.45),(3.,(38,50,57,62,65,69,74),1.7)): [put(y,a,pfeife(m,l),1./len(ms)**.5) for m in ms]
save('orgel',room(np.tanh(y*.9),3.4,.5),-11)
save('glocke',room(np.r_[bim(43,5.5)+0,np.zeros(1000)]+0,3.4,.4),-10)
d=2.6; t=T(d); r=np.random.default_rng(8); en=np.zeros(len(t)); [en.__setitem__(slice(int(a*SR),int((a+l)*SR)),1.) for a,l in zip(np.cumsum(r.uniform(.03,.16,24)),r.uniform(.02,.11,24)) if a+l<d]; b=S.square(2*np.pi*100*t)*.5+S.square(2*np.pi*150*t)*.2; y=(bp(nz(d),1500,11000)*1.1+bp(b,80,3000)*.8)*np.convolve(en,np.ones(200)/200,'same'); put(y,0,bp(nz(.1),500,12000)*np.exp(-T(.1)*40),2.); save('strom',room(np.tanh(y*1.4),1.4,.25),-12)
for k in(1,2,3): r=np.random.default_rng(40+k); y=np.zeros(int(1.*SR)); [put(y,a,mix(.12,(0,sin(r.uniform(700,1900),T(.1))*np.exp(-T(.1)*60),1.),(0,bp(nz(.02),1500,7000)*np.exp(-T(.02)*200),.8)),r.uniform(.4,1.)) for a in np.sort(r.uniform(0,.6,13))]; save(f'knochen_{k}',room(y,.8,.2),-13)
y=np.zeros(int(8.*SR)); [put(y,i*.29,ting(note(m),1.6,i),.7) for i,m in enumerate((86,82,79,82,86,87,86,None,84,81,78,81,84,86,84,None,82,79,86,91,90,87,84,81,78,79)) if m]; save('spieluhr',room(y,2.8,.5),-17)
for k in(1,2,3): r=np.random.default_rng(60+k); y=np.zeros(int(1.5*SR)); [put(y,a,sum(sin(f*r.uniform(.98,1.02),T(.5),i)*np.exp(-T(.5)*q)*g for i,(f,q,g) in enumerate(((420,9,.6),(910,12,.5),(1630,15,.45),(2740,20,.35),(4100,26,.2)))),v) for a,v in((0,1.),(.07,.5),(.21,.6),(.33,.35),(.52,.4),(.70,.2))]; put(y,0,bp(nz(.06),800,8000)*np.exp(-T(.06)*60),1.2); put(y,0,thump(110,.1),.7); save(f'blech_{k}',room(np.tanh(y*1.2),1.2,.25),-12)
def stimme(d,F,fo,rauch=.25,vib=5.):   # gesungener Geisterlaut: Formanten über Sägezahn
    t=T(d); f=np.interp(t,np.linspace(0,d,len(F)),F)*(1+.03*np.sin(2*np.pi*vib*t)); x=saw(np.cumsum(f)/SR); y=sum(bp(x,a*.88,a*1.12)*g for a,g in fo)+bp(nz(d),400,2600)*rauch; return y*np.minimum(t/.08,1)*np.minimum((d-t)/.35,1)
for k in(1,2,3): save(f'buh_{k}',room(stimme(1.3,((220,330,300,170),(260,410,330,200),(190,260,330,140))[k-1],((330,1.),(700,.7),(2300,.12))),2.6,.5),-14)
y=np.zeros(int(2.2*SR)); put(y,0,stimme(1.0,(62,96,84),((420,1.),(900,.8),(2200,.2)),.5,9.)); put(y,.9,stimme(1.1,(88,112,70),((620,1.),(1100,.8),(2500,.2)),.5,11.),.9); save('fritz',room(np.tanh(y*2.),1.6,.3),-11)
y=mix(.5,(0,bp(nz(.05),700,6000)*np.exp(-T(.05)*90),1.6),(.012,bp(nz(.05),900,7000)*np.exp(-T(.05)*80),1.2),(0,thump(180,.05),.7)); save('klatsch',room(y,1.1,.3),-11)
d=1.6; t=T(d); y=sum(sin(1,np.cumsum(q*(1+.35*np.exp(-t*3))*(1+.006*np.sin(2*np.pi*6*t+q)))/SR)*a for q,a in((523,.4),(784,.3),(1175,.25),(1568,.15)))*np.exp(-t*2.2)*np.minimum(t/.01,1)+bp(nz(d),1500,8000)*np.exp(-t*5)*.35; save('spiegel',room(y,2.4,.5),-14)
y=np.zeros(int(3.*SR)); [put(y,a,(lambda n:sin(1,np.cumsum(np.interp(n,[0,l],[f,f*.93]))/SR)*np.hanning(len(n)))(T(l)),v) for a,l,f,v in((.1,.35,395,.6),(.9,.16,410,.4),(1.12,.16,410,.4),(1.34,.75,402,.9))]; save('eule',room(bp(y,250,1400),2.8,.5),-18)
# Schleifen
hl=lambda D,L:sum(sin(np.round(q*D)/D,T(D),p)*a for p,(q,a) in enumerate(L))
def tropf(D,L,f): y=np.zeros(int(D*SR)); [put(y,a,f(i),g) for i,(a,g) in enumerate(L)]; return y
huf=lambda i:mix(.16,(0,thump(150+20*(i%3),.05),1.),(0,bp(nz(.04),500,3200)*np.exp(-T(.04)*95),.9))
D=2.35; seam('kutsche',tropf(D,[(b*.5+o,g) for b in range(5) for o,g in((.0,1.),(.11,.7),(.22,.85),(.30,.5))],huf)+bp(nz(D),70,600)*.45+clk(D,16,3)*.35,-14)
D=4.35; t=T(D); seam('teppich',bp(nz(D),250,2600)*(1+.5*sin(np.round(2.3*D)/D,t))*.5+hl(D,((330,.05),(495,.04),(660,.03)))*(1+.6*sin(np.round(1*D)/D,t)),-19)
D=4.35; tk=lambda i:mix(.3,(0,sin((760,610)[i%2],T(.12))*np.exp(-T(.12)*45),.8),(0,bp(nz(.03),1200,7000)*np.exp(-T(.03)*150),1.),(0,thump(95,.08),.8)); seam('uhrwerk',tropf(D,[(.05+i*.5,1.) for i in range(9)],tk)+tropf(D,[(.05+i*.125,.22) for i in range(35)],tk)+bp(nz(D),90,500)*.10,-19)
D=12.35; y=np.zeros(int(D*SR)); AKK=((62,65,69,74),(60,64,69,72),(58,62,65,70),(57,61,64,69),(55,58,62,67),(58,62,65,70),(52,58,62,67),(57,61,64,73),(62,65,69,74))   # Orgelspiel in 12 s, Läufe über acht Akkorde
for b,c in enumerate(AKK):
    [put(y,b*1.5,pfeife(m-12,1.4),.22) for m in(c[0],c[2])]
    for i in range(12): put(y,b*1.5+i*.125,pfeife(c[(0,1,2,3,2,1,0,2,1,3,2,1)[i]]+12,.12),.42)
seam('orgelspiel',room(y,2.4,.35)[:int(D*SR)],-15)
D=24.35; t=T(D); r=np.random.default_rng(5); wi=bp(nz(D),140,900)*(1+.7*sin(2/D,t))*(1+.4*sin(5/D,t))*.5; pf=sum(bp(nz(D),f*.97,f*1.03)*(np.maximum(sin(k/D,t,p),0)**2) for f,k,p in((420,3,0.),(560,2,1.),(735,4,2.)))*2.2; gr=tropf(D,[(a,r.uniform(.4,1.)) for a in np.arange(.3,D-.4,.41)],lambda i:sin(4100+90*(i%4),T(.05))*np.hanning(int(.05*SR))*.5); eu=tropf(D,[(6.2,.6),(17.4,.5)],lambda i:mix(1.6,(0,sin(1,np.cumsum(np.linspace(400,380,int(.3*SR)))/SR)*np.hanning(int(.3*SR)),.6),(.6,sin(1,np.cumsum(np.linspace(405,372,int(.8*SR)))/SR)*np.hanning(int(.8*SR)),1.)))
seam('amb_burghof',wi+pf*.35+gr*.05+room(eu,2.6,.6)[:len(t)]*.10,-26)
D=24.35; t=T(D); kn=tropf(D,[(3.1,.7),(9.4,.5),(15.8,.8),(21.2,.5)],lambda i:(lambda n:bp(sum(sin(1,np.cumsum(q*(1+.3*n/1.2+.02*np.sin(2*np.pi*13*n)))/SR)*a for q,a in((190,.5),(310,.35),(505,.2)))*(np.random.default_rng(i).random(len(n))>.5),150,2200)*np.hanning(len(n)))(T(1.2))); seam('amb_schloss',bp(nz(D),70,420)*.34*(1+.3*sin(3/D,t))+hl(D,((55,.18),(82,.10),(110,.06)))*.5+room(kn,2.2,.5)[:len(t)]*.16+tropf(D,[(i*1.0+.2,.5) for i in range(24)],lambda i:mix(.1,(0,sin(1200 if i%2 else 980,T(.05))*np.exp(-T(.05)*80),.6),(0,bp(nz(.02),1500,6000)*np.exp(-T(.02)*200),.5)))*.045,-27)
D=24.35; t=T(D); tr=tropf(D,[(a,r.uniform(.3,1.)) for a in r.uniform(.2,D-1.,26)],lambda i:(lambda n:sin(1,np.cumsum(np.linspace(900+160*(i%5),1700+160*(i%5),len(n)))/SR)*np.exp(-n*42))(T(.12))); st=np.zeros(len(t)); [put(st,a,stimme(2.6,F,((380,1.),(820,.5)),.5,4.),.5) for a,F in((4.,(105,130,110)),(15.,(140,118,98)))]; seam('amb_gruft',hl(D,((41,.4),(61.5,.3),(82,.2)))*(1+.4*sin(2/D,t))*.6+bp(nz(D),60,320)*.35+room(tr,3.2,.7)[:len(t)]*.16+room(st,3.,.7)[:len(t)]*.10,-25)
D=24.35; t=T(D); sp=tropf(D,[(i*.76+.1,r.uniform(.4,.9)) for i in range(30)],lambda i:ting(note((86,81,77,74,79,84,88,83)[i*3%8]),1.4,i)[::-1]*.8); seam('amb_spiegel',room(sp,3.,.7)[:len(t)]*.10+sum(sin(np.round(q*D)/D,t,q)*a*(1+.7*sin(k/D,t,q)) for q,a,k in((146.8,.20,1),(220,.16,2),(293.7,.12,3),(349.2,.09,2),(440,.05,4)))+bp(nz(D),1500,6000)*.03,-26)
src=open('/home/claude/studio/audio/sfxs.py').read(); src2=src[src.index('import glob\nfor f in sorted'):]; exec(src2)
