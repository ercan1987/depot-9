from burg import *
# „Knarzende Dielen“ – Grusel-Surfpunk: Bariton-Twang, Orgel im Off-Beat, e-Moll, 172 BPM
s=Song(172,80); q=s.bar/16; g=rr_(s,q); Em,Am,B7,C_,D_,G_,Fd=(40,(55,59,64)),(45,(57,60,64)),(47,(57,63,66)),(36,(55,60,64)),(38,(57,62,66)),(43,(55,59,62)),(42,(57,60,66))
V=[Em,Em,C_,B7,Em,Em,Fd,B7]; C=[Am,Em,B7,Em,Am,G_,C_,B7]
SU={'k':'x.....x.x.....x.','s':'....x..x....x...','O':'x...x...x...x...','T':'..............x.'}; PC={'k':'x...x.x.x...x.x.','s':'....x.......x...','O':'x...x...x...x...'}; TH={'k':'x.x.x.x.x.x.x.x.','s':'..x...x...x...x.','h':'x.x.x.x.x.x.x.x.'}; F1={'s':'x.x.xxx.xxxxxxxx','k':'x...x...x...x...'}
M=[[(0,64,3),(3,67,3),(6,71,2),(8,70,4),(12,71,4)],[(0,76,6),(6,74,2),(8,71,8)],[(0,72,3),(3,71,3),(6,67,2),(8,64,8)],[(0,66,4),(4,69,4),(8,63,8)],[(0,64,3),(3,67,3),(6,71,2),(8,70,4),(12,71,4)],[(0,79,6),(6,78,2),(8,76,8)],[(0,75,4),(4,72,4),(8,69,4),(12,66,4)],[(0,71,8),(8,63,8)]]
T=[[(0,81,4),(4,84,4),(8,88,8)],[(0,83,6),(6,79,2),(8,76,8)],[(0,78,4),(4,81,4),(8,87,8)],[(0,88,14)],[(0,84,4),(4,81,4),(8,76,8)],[(0,79,6),(6,83,2),(8,86,8)],[(0,84,8),(8,79,8)],[(0,83,6),(6,87,10)]]
bas=lambda b,r:[s.bs(s.t(b,i*2),(r-12 if r>=42 else r)+(0,0,7,0,12,0,7,5)[i],q*1.8,1.,rr=b+i) for i in range(8)]; off=lambda b,c,v=1.:[s.add('or',s.t(b,i),orgel(c[1],q*1.1,v)) for i in(2,6,10,14)]
for b in range(4): lm(s,b,M[b],twang,'tw',q,1.); b>=2 and beat(s,b,{'k':'x...x...x...x...','h':'x.x.x.x.x.x.x.x.'} if b<3 else F1,.8); s.add('gk',s.t(b),glocke(40,3.,.7)) if b%2==0 else None
for b in range(4,20): c=V[(b-4)%8]; bas(b,c[0]); off(b,c); beat(s,b,F1 if b in(11,19) else SU); lm(s,b,M[(b-4)%8],twang,'tw',q,1.); b>=12 and g(b,c[0],'x..x..x.x..x..x.'); (b-4)%8==0 and hit(s,s.t(b),'c',1.)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.xxx.xxx.xxx.xx'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else PC); lm(s,b,T[i%8],lead,'ld',q,1.); s.add('or',s.t(b),orgel([c[1][0]-12,*c[1]],s.bar*.95,.9)); lm(s,b,T[i%8],lambda m,l,v:chor([m-24,m-12],l,v),'chor',q,.7); i%2==0 and hit(s,s.t(b),'c',1.)
cho(20,16)
for b in range(36,44): c=V[b%8]; s.add('th',s.t(b),theremin([[(0,76,8),(8,75,8)],[(0,76,4),(4,79,4),(8,83,8)],[(0,84,8),(8,83,8)],[(0,78,8),(8,75,8)]][b%4],q,1.)); [s.add('ce',s.t(b,i),cemb(c[1][(i//2)%3]+12+(12 if i%8==6 else 0),q*2,1.)) for i in range(0,16,2)]; b%2==0 and s.add('gk',s.t(b),glocke(40,3.4,.8)); b>=40 and (bas(b,c[0]),beat(s,b,{'k':'x...x...x...x...','h':'x.x.x.x.x.x.x.x.'} if b<43 else F1,.8))
for b in range(44,60): c=V[(b-44)%8]; g(b,c[0],'o.oxo.oxo.oxo.ox'); bas(b,c[0]); beat(s,b,F1 if b in(51,59) else TH); lm(s,b,M[(b-44)%8],twang,'tw',q,1.); b>=52 and lm(s,b,M[(b-44)%8],lead,'ld',q,.8,12); (b-44)%8==0 and hit(s,s.t(b),'c',1.)
cho(60,16)
for b in range(76,80): c=Em; b==76 and (hit(s,s.t(b),'c',1.),s.add('or',s.t(b),orgel([40,52,59,64,67],s.bar*2.6,1.4)),s.add('gk',s.t(b),glocke(40,5.,1.)),s.bs(s.t(b),28,s.bar*2,1.,rr=1))
h=ir(2.6,5200,.03,4); d=drums(s,.5); b=bass(s,2.8); G=guitars(s,'gl','gr',24,.28); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.9+G+delay(rev(w(N('tw',120),.012)*.30,h,.30),q*3,.30,3,.2)+rev(w(N('or',150),.016)*.20,h,.4)+delay(rev(w(N('ld',220),.014)*.22,h,.28),q*3,.3,3,.2)+rev(w(N('chor',110),.021)*.15,h,.35)+rev(w(N('th'),.018)*.17,h,.5)+rev(w(N('ce',300),.013)*.13,h,.4)+rev(w(N('gk'),.02)*.15,h,.5),'schloss_1.ogg',78*s.bar)
