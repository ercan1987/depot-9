from film import *
from synth import *
# „Mondsüchtig“ – Synthwave in der Schwerelosigkeit, fis-Moll, 124 BPM
s=Song(124,56); q=s.bar/16; Fm,D_,A_,E_,Bm,Cs=(42,(66,69,73)),(38,(66,69,74)),(45,(64,69,73)),(40,(64,68,71)),(47,(66,71,74)),(37,(65,68,73)); V=[Fm,Fm,D_,D_,A_,A_,E_,E_]; C=[D_,A_,E_,Fm,D_,A_,Bm,Cs]; kt=[]
def dru(b,k='x...x...x...x...',sn='....x.......x...',h='..x...x...x...x.',v=1.,fill=False):
    for i,c in enumerate(k):
        if c=='x': s.add('kk',s.t(b,i),kick8(v)); kt.append(s.t(b,i))
    beat(s,b,{'s':sn if not fill else 'x..x..x.x.xxxxxx','h':'x.x.x.x.x.x.x.x.','O':h},.75*v); [s.add('cl',s.t(b,i),clap(.8*v)) for i,c in enumerate(sn) if c=='x']; fill and [s.add('tom',s.t(b,i),etom(m,.9)) for i,m in((8,55),(10,52),(12,48),(14,43))]
ba=lambda b,c,br=1.:[s.add('sb',s.t(b,i),bassy((c[0]-12 if c[0]>=42 else c[0])+(12 if i%4==2 else 0),q*.9,.95 if i%4==0 else .75,br)) for i in range(16)]
arp=lambda b,c,o=12,v=.8:[s.add('arp',s.t(b,i),pluck((list(c[1])+[c[1][0]+12])[p]+o,q*1.6,v*(1 if i%4==0 else .7))) for i,p in enumerate((0,1,2,3,2,1,2,3,0,2,1,3,2,3,1,2))]
ld=lambda b,L,v=1.,o=0,k='saw':[s.add('ld',s.t(b,i),lead(m+o,l*q*.95,v,k)) for i,m,l in L]
M=[[(0,78,6),(6,81,6),(12,85,4)],[(0,83,10),(12,81,4)],[(0,81,6),(6,78,6),(12,74,4)],[(0,76,12)],[(0,76,6),(6,81,6),(12,83,4)],[(0,85,10),(12,83,4)],[(0,83,6),(6,80,6),(12,76,4)],[(0,80,12)]]
T=[[(0,90,8),(8,85,8)],[(0,88,6),(6,85,2),(8,81,8)],[(0,83,6),(6,85,2),(8,88,8)],[(0,85,12),(12,81,4)],[(0,86,8),(8,90,8)],[(0,93,6),(6,90,2),(8,88,8)],[(0,86,8),(8,83,8)],[(0,85,8),(8,92,8)]]
for b in range(8): c=V[b]; arp(b,c,12,.5+.06*b); s.add('pd',s.t(b),pad(c[1],s.bar,.9,700+260*b),1.,True); s.add('th',s.t(b),theremin(M[b],q,.8)); b>=4 and ba(b,c,.4+.1*b); b==7 and dru(b,'x...x...x...x...',fill=True,v=.8)
for b in range(8,24): c=V[b%8]; dru(b,fill=b in(15,23)); ba(b,c); arp(b,c,0 if b<16 else 12,.6); s.add('pd',s.t(b),pad(c[1],s.bar,.6,1800),1.,True); b>=16 and ld(b,M[b%8],.9); b%8==0 and hit(s,s.t(b),'c',.9)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; dru(b,fill=i==n-1,h='..x...x...x...xx'); ba(b,c,1.4); arp(b,c,12,.5); s.add('pd',s.t(b),pad(c[1],s.bar,1.,3600),1.,True); ld(b,T[i%8],1.); ld(b,T[i%8],.5,-12,'sq'); i%4==0 and hit(s,s.t(b),'c',1.)
cho(24,8)
for b in range(32,40):   # Schweben: halbe Trommeln, Theremin
    c=V[b%8]; s.add('pd',s.t(b),pad(c[1],s.bar,1.,900+150*(b-32)),1.,True); s.add('th',s.t(b),theremin([(i,m+(12 if m<78 else 0),l) for i,m,l in M[b%8]],q,1.)); arp(b,c,12,.55); s.add('bel',s.t(b),bell(c[1][2]+12,2.4,.9)); s.add('sub',s.t(b),sub(c[0]-(0 if c[0]<40 else 12),s.bar*.95)); b>=36 and dru(b,'x.......x.......','............x...','................',.9,b==39)
cho(40,16)
h=ir(2.4,7000,.02,5); D=duckr(s,kt,.55,.17); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k]); d=drums(s,.4)
master(d*.75+w(N('kk'))*.62+rev(w(N('cl'),.009)*.16,h,.2)+rev(w(N('tom'))*.26,h,.25)+np.tanh(w(N('sb'),.0)*1.6)*.30*D+delay(rev(w(N('arp',250),.012)*.17,h,.25),q*3,.45,5,.38)*D+z['pd']/np.abs(z['pd']).max()*.24*D+delay(rev(w(N('ld',220),.013)*.23,h,.28),q*3,.4,4,.3)+delay(rev(w(N('th'),.018)*.20,h,.5),q*6,.4,4,.3)+rev(w(N('bel'))*.10,h,.5)+w(N('sub'),0.)*.16,'studio_2.ogg',56*s.bar)
