from welt import *
# „Umlaufbahn“ – Space-Disco trifft Gitarre: laufender Sequenzer, Oktavbass, weiter Refrain, a-Moll, 136 BPM
s=Song(136,72); q=s.bar/16; g=rr_(s,q); Am,F_,C_,G_,Dm,E7=(45,(57,60,64)),(41,(57,60,65)),(36,(55,60,64)),(43,(55,59,62)),(38,(57,62,65)),(40,(56,59,64))
V=[Am,Am,F_,G_,Am,Am,Dm,E7]; C=[F_,G_,Am,Am,F_,G_,C_,E7]
DI={'k':'x...x...x...x...','s':'....x.......x...','O':'..x...x...x...x.','h':'x.xxx.xxx.xxx.xx'}; PU={'k':'x.....x.x.....x.','s':'....x.......x...','h':'x.x.x.x.x.x.x.x.'}; PC={'k':'x...x.x.x...x.x.','s':'....x.......x...','O':'x...x...x...x...'}; F1={'s':'x.x.xxx.xxxxxxxx','k':'x...x...x...x...'}
okt=lambda b,r,v=1.:[s.bs(s.t(b,i),(r-12 if r>=42 else r)+(12 if i%4==2 else 0),q*1.7,v,rr=b+i) for i in range(0,16,2)]
AR=(0,1,2,3,2,1,3,2,0,2,1,3,2,3,1,2)
ar=lambda b,c,v=1.:[s.add('ar',s.t(b,i),arp((*c[1],c[1][0]+12)[AR[i]]+12,q*.9,v*(1.15 if i%4==0 else .85),.6+.4*np.sin(b*.4)**2)) for i in range(16)]
M=[[(0,76,6),(6,74,2),(8,72,8)],[(0,69,10),(12,72,4)],[(0,72,6),(6,69,2),(8,65,8)],[(0,67,8),(8,71,8)],[(0,76,6),(6,79,2),(8,76,8)],[(0,72,12),(12,74,4)],[(0,74,6),(6,77,6),(12,74,4)],[(0,71,8),(8,68,8)]]
T=[[(0,81,8),(8,84,8)],[(0,83,8),(8,79,8)],[(0,81,12),(12,84,4)],[(0,88,14)],[(0,89,8),(8,88,8)],[(0,86,8),(8,83,8)],[(0,84,8),(8,88,8)],[(0,86,8),(8,83,4),(12,80,4)]]
fl=lambda b,c,n=1:s.add('fl',s.t(b),flae((c[0]+12,*c[1]),s.bar*n,1.))
for b in range(8): ar(b,V[b],.5+.07*b); fl(b,V[b]); b>=4 and beat(s,b,{'k':'x...x...x...x...'} if b<7 else F1,.7)
for b in range(8,24): c=V[b%8]; ar(b,c); okt(b,c[0]); beat(s,b,F1 if b in(15,23) else DI); fl(b,c); b>=16 and lm(s,b,M[b%8],lead,'ld',q,1.); b%8==0 and hit(s,s.t(b),'c',1.)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.xxx.xxx.xxx.xx'); okt(b,c[0],1.1); ar(b,c,.8); beat(s,b,F1 if i==n-1 else PC); lm(s,b,T[i%8],lead,'ld',q,1.15); lm(s,b,T[i%8],lambda m,l,v:chor([m-24,m-12],l,v),'chor',q,.7); i%2==0 and hit(s,s.t(b),'c',1.)
cho(24,16)
for b in range(40,48): c=V[b%8]; fl(b,c); ar(b,c,.5); b%2==0 and s.add('bel',s.t(b),bell(57 if b%4==0 else 52,3.,1.1)); lm(s,b,M[b%8],floete,'fo',q,1.1); b>=44 and beat(s,b,{'k':'x...x...x...x...','h':'..x...x...x...x.'} if b<47 else F1,.8)
for b in range(48,56): c=V[b%8]; g(b,c[0],'o.ooo.ooo.ooo.oo'); okt(b,c[0]); ar(b,c); beat(s,b,F1 if b==55 else DI); lm(s,b,M[b%8],lead,'ld',q,1.,12); b%4==0 and hit(s,s.t(b),'c',1.)
cho(56,16)
h=ir(2.4,5600,.025,4); d=drums(s,.55); b=bass(s,2.8); G=guitars(s,'gl','gr',22,.24); z=s.tr; nn=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.9+G+delay(rev(w(nn('ar',220),.009)*.24,h,.25),q*3,.35,4,.28)+delay(rev(w(nn('ld',150),.014)*.27,h,.30),q*6,.25,3,.2)+rev(w(nn('fl',160),.019)*.20,h,.4)+rev(w(nn('chor',120),.02)*.13,h,.35)+rev(w(nn('fo',300),.015)*.22,h,.5)+rev(w(nn('bel'))*.12,h,.5),'raum_1.ogg',72*s.bar)
