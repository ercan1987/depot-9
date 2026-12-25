from burg import *
# „Fledermaustango“ – Tango trifft Ska-Punk: Cembalo, Theremin, gestopfte Bläser, g-Moll, 140 BPM
s=Song(140,72); q=s.bar/16; g=rr_(s,q); Gm,Cm,D7,Es,Bb,F_,Ad=(43,(62,67,70)),(36,(60,63,67)),(38,(60,66,69)),(39,(58,63,67)),(46,(58,62,65)),(41,(57,60,65)),(45,(60,63,69))
V=[Gm,Gm,Cm,D7,Gm,Es,Ad,D7]; C=[Es,Bb,F_,Gm,Es,Bb,Ad,D7]
TA={'k':'x.....x.x...x...','s':'......x.......x.','h':'x.x.x.x.x.x.x.x.'}; SK={'k':'x...x...x...x...','s':'....x.......x...','h':'..x...x...x...x.'}; PC={'k':'x...x.x.x...x.x.','s':'....x.......x...','O':'x...x...x...x...'}; F1={'s':'x.x.xxx.xxxxxxxx','k':'x...x...x...x...'}
M=[[(0,74,3),(3,75,1),(4,74,2),(6,72,2),(8,70,4),(12,67,4)],[(0,70,3),(3,72,1),(4,74,4),(8,79,8)],[(0,75,3),(3,77,1),(4,75,2),(6,74,2),(8,72,8)],[(0,69,4),(4,72,4),(8,66,8)],[(0,74,3),(3,75,1),(4,74,2),(6,72,2),(8,70,4),(12,67,4)],[(0,79,6),(6,77,2),(8,75,8)],[(0,72,3),(3,74,1),(4,75,4),(8,69,8)],[(0,74,4),(4,72,4),(8,66,8)]]
T=[[(0,79,6),(6,82,2),(8,87,8)],[(0,86,6),(6,82,2),(8,77,8)],[(0,81,4),(4,84,4),(8,89,8)],[(0,86,8),(8,82,8)],[(0,79,6),(6,82,2),(8,87,8)],[(0,89,6),(6,86,2),(8,82,8)],[(0,84,4),(4,87,4),(8,81,8)],[(0,86,8),(8,90,8)]]
tan=lambda b,r:[s.bs(s.t(b,i),(r-12 if r>=42 else r)+o,q*l*.9,1.,rr=b+i) for i,l,o in((0,5,0),(6,2,7),(8,4,0),(12,4,-5 if r>40 else 7))]; bas=lambda b,r:[s.bs(s.t(b,i*2),(r-12 if r>=42 else r)+(0,0,4,4,7,7,9,7)[i]*(1 if i<8 else 0),q*1.8,1.,rr=b+i) for i in range(8)]
ce=lambda b,c,v=1.:[s.add('ce',s.t(b,i),cemb(c[1][k]+o,q*1.6,v)) for i in((0,3,6,8,11,14) if b%2==0 else (0,4,6,8,12,14)) for k,o in((0,0),(1,0),(2,0))]; of=lambda b,c:[s.add('of',s.t(b,i),blech(c[1][2]+0,q*1.,.7)) for i in(2,6,10,14)]
for b in range(4): c=V[b]; ce(b,c); tan(b,c[0]); b>=2 and beat(s,b,TA if b<3 else F1,.7)
for b in range(4,20): c=V[(b-4)%8]; ce(b,c,.8); tan(b,c[0]); beat(s,b,F1 if b in(11,19) else TA); lm(s,b,M[(b-4)%8],(nylon if b<12 else twang),'me',q,1.); b>=12 and s.add('th',s.t(b),theremin([(0,c[1][2]+12,8),(8,c[1][1]+12,8)],q,.6)); (b-4)%8==0 and hit(s,s.t(b),'c',.9)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.xxx.xxx.xxx.xx'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else PC); lm(s,b,T[i%8],lead,'ld',q,1.); lm(s,b,T[i%8],blech,'br',q,.8,-12); s.add('or',s.t(b),orgel(c[1],s.bar*.95,.7)); i%2==0 and hit(s,s.t(b),'c',1.)
cho(20,16)
for b in range(36,44): c=V[(b-36)%8]; ce(b,c); tan(b,c[0]); s.add('th',s.t(b),theremin([[(0,79,8),(8,82,8)],[(0,86,12),(12,84,4)],[(0,84,8),(8,79,8)],[(0,78,8),(8,74,8)]][b%4],q,1.)); beat(s,b,F1 if b==43 else TA,.8)
for b in range(44,52): c=V[(b-44)%8]; [g(b,c[0],'..x...x...x...x.')]; bas(b,c[0]); of(b,c); beat(s,b,F1 if b==51 else SK); lm(s,b,M[(b-44)%8],twang,'me',q,1.); b==44 and hit(s,s.t(b),'c',1.)
cho(52,16)
for b in range(68,70): c=Gm; ce(b,c); tan(b,c[0]); beat(s,b,TA)
s.add('or',s.t(70),orgel([43,55,62,67,70],s.bar*.4,1.2)); hit(s,s.t(70),'c',1.); s.bs(s.t(70),31,q*4,1.,rr=1)
h=ir(2.,5600,.02,4); d=drums(s,.52); b=bass(s,2.6); G=guitars(s,'gl','gr',22,.26); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.95+G+rev(w(N('ce',260),.012)*.20,h,.30)+delay(rev(w(N('me',140),.012)*.27,h,.28),q*3,.28,3,.2)+rev(w(N('th'),.018)*.15,h,.45)+delay(rev(w(N('ld',220),.014)*.22,h,.25),q*3,.3,3,.2)+rev(w(N('br',160),.012)*.17,h,.25)+rev(w(N('of',200),.012)*.13,h,.2)+rev(w(N('or',160),.016)*.13,h,.35),'schloss_4.ogg',71*s.bar)
