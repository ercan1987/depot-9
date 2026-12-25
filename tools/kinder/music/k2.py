from spiel import *
# „Aufziehpunk“ – mechanischer Ska-Punk: Uhrwerk-Schlagzeug, Melodica, a-Moll, 168 BPM
s=Song(168,80); q=s.bar/16; g=rr_(s,q); Am,Dm,E7,G_,C_,F_,Bd=(45,(57,60,64)),(38,(57,62,65)),(40,(56,59,64)),(43,(55,59,62)),(36,(55,60,64)),(41,(57,60,65)),(47,(56,59,62))
V=[Am,Am,Dm,E7,Am,G_,F_,E7]; C=[C_,G_,Am,F_,C_,G_,E7,Am]
SK={'k':'x.......x.......','s':'....x.......x...','h':'..x...x...x...x.'}; PC={'k':'x...x.x.x...x.x.','s':'....x.......x...','O':'x...x...x...x...'}; TH={'k':'x.x.x.x.x.x.x.x.','s':'..x...x...x...x.','h':'x.x.x.x.x.x.x.x.'}; F1={'s':'x.x.xxx.xxxxxxxx','k':'x...x...x...x...'}
M=[[(0,69,2),(3,72,1),(4,76,3),(8,74,2),(10,72,2),(12,71,4)],[(0,72,2),(3,71,1),(4,69,8)],[(0,74,2),(3,77,1),(4,81,3),(8,79,2),(10,77,2),(12,76,4)],[(0,76,2),(3,74,1),(4,71,3),(8,68,8)],[(0,69,2),(3,72,1),(4,76,3),(8,81,4),(12,76,4)],[(0,79,2),(3,77,1),(4,74,3),(8,71,8)],[(0,72,2),(3,74,1),(4,77,3),(8,81,2),(10,77,2),(12,72,4)],[(0,71,2),(3,74,1),(4,80,3),(8,76,8)]]
T=[[(0,79,4),(4,76,4),(8,84,8)],[(0,83,6),(6,81,2),(8,79,8)],[(0,81,4),(4,84,4),(8,88,8)],[(0,86,4),(4,84,4),(8,81,8)],[(0,79,4),(4,84,4),(8,88,8)],[(0,86,6),(6,83,2),(8,79,8)],[(0,80,4),(4,83,4),(8,86,4),(12,88,4)],[(0,81,14)]]
def tick(b,v=1.): r=np.random.default_rng(b); [s.add('ti',s.t(b,i),(lambda t:np.sin(2*np.pi*(3300 if i%4 else 2500)*t)*np.exp(-t*260)+r.normal(0,1,len(t))*np.exp(-t*600)*.7)(np.arange(int(.05*SR))/SR)*v*(.9 if i%4==0 else .55)) for i in range(0,16,2)]
def auf_(b): [s.add('ra',s.t(b,i*.5),(lambda t:np.random.default_rng(i).normal(0,1,len(t))*np.exp(-t*300)*(.4+.02*i))(np.arange(int(.03*SR))/SR)) for i in range(26)]   # aufziehen
bas=lambda b,r:[s.bs(s.t(b,i*2),(r-12 if r>=43 else r)+(0,7,12,7,0,7,10,7)[i],q*1.7,1.,rr=b+i) for i in range(8)]
off=lambda b,c,v=1.:[s.add('me',s.t(b,i),sum(melod(m,q*.9,v*.7) for m in c[1])) for i in(2,6,10,14)]
auf_(0); auf_(1); [tick(b) for b in range(2,8)]; [lm(s,b,M[b-4],tklav,'tk',q,1.) for b in range(4,8)]; [bas(b,V[b-4][0]) for b in range(6,8)]; beat(s,7,F1,.8)
def vers(b0,n,L):
    for i in range(n): b=b0+i; c=V[i%8]; bas(b,c[0]); off(b,c); tick(b,.8); beat(s,b,F1 if i==n-1 else SK); lm(s,b,M[i%8],L,'mm',q,1.); i%8==0 and hit(s,s.t(b),'c',.9); i>=8 and g(b,c[0],'..x...x...x...x.')
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.xxx.xxx.xxx.xx'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else (PC if i<8 else TH)); lm(s,b,T[i%8],lead,'ld',q,1.); lm(s,b,T[i%8],gspiel,'gs',q,.9); lm(s,b,T[i%8],lambda m,l,v:chor([m-24,m-12],l,v),'chor',q,.8); i%4==0 and hit(s,s.t(b),'c',1.)
vers(8,16,melod); cho(24,16); auf_(40)
for i in range(8): b=40+i; tick(b,1.2); lm(s,b,M[i],xylo,'xy',q,1.); i>=4 and (bas(b,V[i][0]),beat(s,b,{'k':'x...x...x...x...'} if i<7 else F1,.8)); i%2==1 and [s.add('qu',s.t(b,k),quietsch_i(m,.2)) for k,m in((8,76),(11,72))]
vers(48,8,kazoo); cho(56,16)
for b in range(72,76): v=1-.2*(b-72); tick(b,v); lm(s,b,[(p*1.,m,l) for p,m,l in M[b-72]],tklav,'tk',q,v); b==72 and (hit(s,s.t(b),'c',1.),s.bs(s.t(b),33,s.bar*1.5,1.,rr=1))
h=ir(1.1,6200,.02,4); d=drums(s,.5); b=bass(s,2.6); G=guitars(s,'gl','gr',22,.26); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.95+G+rev(w(N('me',200),.016)*.20,h,.2)+rev(w(N('mm',200),.012)*.26,h,.22)+rev(w(N('tk',200),.018)*.24,h,.25)+rev(w(N('gs',300),.014)*.18,h,.25)+rev(w(N('ld',220),.014)*.19,h,.25)+rev(w(N('chor',110),.021)*.15,h,.3)+rev(w(N('xy',150),.014)*.26,h,.3)+rev(w(N('ti',900),.02)*.07,h,.15)+rev(w(N('ra',600),.02)*.10,h,.15)+rev(w(N('qu',200),.01)*.13,h,.25),'kinder_2.ogg',75.5*s.bar)
