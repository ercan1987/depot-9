from burg import *
# „Dreizehn Schläge“ – Orgelpunk mit Doppelbass: rasende Läufe, d-Moll, 186 BPM, dreizehn Glockenschläge
s=Song(186,84); q=s.bar/16; g=rr_(s,q); Dm,Gm,A7,Bb,C_,F_,Ed=(38,(62,65,69)),(43,(62,67,70)),(45,(61,64,69)),(46,(62,65,70)),(36,(60,64,67)),(41,(60,65,69)),(40,(58,64,67))
V=[Dm,Dm,Bb,A7,Dm,Gm,Ed,A7]; C=[Bb,C_,Dm,Dm,Gm,F_,Ed,A7]
TH={'k':'x.x.x.x.x.x.x.x.','s':'..x...x...x...x.','h':'x.x.x.x.x.x.x.x.'}; PC={'k':'x.....x.x.x...x.','s':'....x.......x...','O':'x...x...x...x...'}; HT={'k':'x.....x...x.....','s':'........x.......','C':'x...x...x...x...'}; F1={'s':'x.x.xxx.xxxxxxxx','k':'x...x...x...x...'}
SK=[(0,2,4,5,4,2,0,-3,0,4,7,9,7,5,4,2)]; 
def lauf(b,c,v=1.,o=12): t=c[1]; P=[t[0],t[1],t[2],t[0]+12,t[2],t[1]]; [s.add('or',s.t(b,i),orgel([P[(i+(b%2)*2)%6]+o],q*.95,v*(1.2 if i%4==0 else .9))) for i in range(16)]
T=[[(0,82,6),(6,81,2),(8,77,8)],[(0,79,6),(6,76,2),(8,72,8)],[(0,74,4),(4,77,4),(8,81,8)],[(0,86,14)],[(0,82,4),(4,79,4),(8,74,8)],[(0,81,6),(6,77,2),(8,72,8)],[(0,79,4),(4,82,4),(8,76,8)],[(0,81,8),(8,85,8)]]
bas=lambda b,r:[s.bs(s.t(b,i*2),r-12 if r>=42 else r,q*1.9,1. if i%2==0 else .85,rr=b+i) for i in range(8)]
for i in range(5): s.add('gk',s.t(i),glocke(38,4.,1.))
s.add('or',s.t(0),orgel([38,50,57,62],s.bar*1.9,1.2)); s.add('or',s.t(2),orgel([37,49,57,64],s.bar*1.9,1.2)); [lauf(b,(Dm,A7)[b%2],.8) for b in(4,5,6,7)]; [beat(s,b,{'k':'x...x...x...x...'} if b<7 else F1,.8) for b in(4,5,6,7)]
for b in range(8,24): c=V[(b-8)%8]; g(b,c[0],'o.oxo.oxo.oxo.ox'); bas(b,c[0]); beat(s,b,F1 if b in(15,23) else TH); lauf(b,c,.9 if b<16 else 1.); b>=16 and lm(s,b,T[(b-8)%8],lambda m,l,v:chor([m-24,m-12],l,v),'chor',q,.9); (b-8)%8==0 and (hit(s,s.t(b),'c',1.),s.add('gk',s.t(b),glocke(38,3.,.8)))
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.xxx.xxx.xxx.xx'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else PC); lm(s,b,T[i%8],lead,'ld',q,1.); s.add('o2',s.t(b),orgel([c[1][0]-12,*c[1]],s.bar*.95,1.)); lm(s,b,T[i%8],lambda m,l,v:chor([m-12,m],l,v),'chor',q,.8); i%2==0 and hit(s,s.t(b),'c',1.); i%8==0 and s.add('gk',s.t(b),glocke(38,3.,.8))
cho(24,16)
for b in range(40,56): c=(Dm,Dm,Bb,A7,Gm,Gm,Ed,A7)[(b-40)%8]; g(b,c[0],'x.....x..xx.x.x.'); [s.bs(s.t(b,i),c[0]-12 if c[0]>37 else c[0],q*l,1.,rr=b+i) for i,l in((0,5),(6,4),(10,5))]; beat(s,b,F1 if b in(47,55) else HT); b<48 and s.add('o2',s.t(b),orgel([c[0],c[0]+12,*c[1]],s.bar*.9,1.)); b>=48 and lauf(b,c,1.); b%2==0 and s.add('gk',s.t(b),glocke(38,3.,.7)); b%8==0 and hit(s,s.t(b),'c',1.)
for b in range(56,64): c=V[(b-56)%8]; g(b,c[0],'o.oxo.oxo.oxo.ox'); bas(b,c[0]); beat(s,b,F1 if b==63 else TH); lauf(b,c); b==56 and hit(s,s.t(b),'c',1.)
cho(64,16)
s.add('o2',s.t(80),orgel([38,50,57,62,66],s.bar*3,1.4)); s.add('gk',s.t(80),glocke(38,6.,1.2)); hit(s,s.t(80),'c',1.)
h=ir(3.,5400,.03,4); d=drums(s,.5,1.05); b=bass(s,3.2); G=guitars(s,'gl','gr',32,.38); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.95+G+rev(w(N('or',170),.012)*.23,h,.35)+rev(w(N('o2',130),.018)*.20,h,.4)+delay(rev(w(N('ld',220),.014)*.21,h,.26),q*3,.3,3,.2)+rev(w(N('chor',110),.021)*.20,h,.38)+rev(w(N('gk'),.02)*.17,h,.5),'schloss_3.ogg',83*s.bar)
