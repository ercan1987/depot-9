from film import *
# „Abspann“ – Agentenfunk mit Bläsern und Nylongitarre, dann Vollgas-Verfolgungsjagd, a-Moll, 148 BPM
s=Song(148,64); q=s.bar/16; g=rr_(s,q); Am,F_,E7,Dm,C_,G_=(45,(64,69,72)),(41,(65,69,72)),(40,(64,68,74)),(38,(65,69,74)),(36,(64,67,72)),(43,(62,67,71)); V=[Am,Am,F_,E7,Am,Am,Dm,E7]; C=[Am,F_,C_,G_,Am,F_,Dm,E7]
FU={'k':'x..x..x...x..x..','s':'....x..o.o..x..o','h':'x.xxx.xxx.xxx.xx'}; FI={'s':'x.xox.xox.xoxxxx','k':'x..x..x..x..x...'}; HR={'k':'x..x..x..x.x....','s':'....x.......x...','O':'x...x...x...x...'}; PU={'k':'x.....x.x.....x.','s':'....x.......x...','r':'x.x.x.x.x.x.x.x.'}
WK=[[(0,45,2),(3,45,1),(4,48,2),(6,50,2),(8,51,2),(10,52,2),(12,48,2),(14,43,2)],[(0,45,2),(3,45,1),(4,57,2),(6,55,2),(8,52,2),(10,51,2),(12,50,2),(14,48,2)]]
def wa(b,c,v=1.): L=WK[b%2]; o=c[0]-45; [s.bs(s.t(b,i),m+o-(12 if m+o>=50 else 0),q*l*.92,v,rr=b+i) for i,m,l in L]
wah=lambda b,c,v=1.:[s.add('wah',s.t(b,i),nylon(m,q*1.1,v*a)) for i,a in((2,.7),(3,1.),(6,.8),(10,.7),(11,1.),(14,.9)) for m in c[1]]
SP=[[(0,81,3),(3,80,3),(6,81,6),(12,76,4)],[(0,72,3),(3,71,3),(6,69,10)],[(0,77,3),(3,76,3),(6,77,6),(12,81,4)],[(0,80,8),(8,76,8)],[(0,81,3),(3,84,3),(6,88,6),(12,86,4)],[(0,84,3),(3,83,3),(6,81,10)],[(0,82,3),(3,81,3),(6,77,6),(12,74,4)],[(0,76,4),(4,80,4),(8,83,8)]]
ST=[[(0,2),(3,2)],[(10,1),(12,3)]]
sta=lambda b,c,v=1.:[s.add('br',s.t(b,i),blech(m+o,l*q*.9,v*.6)) for i,l in ST[b%2] for m,o in zip(c[1],(12,12,0))]
for b in range(8): c=V[b]; wa(b,c); b>=2 and wah(b,c,.8); beat(s,b,{'h':'x.xxx.xxx.xxx.xx','s':'....o.......o...'} if b<4 else FU if b<7 else FI,.8); b>=4 and lm(s,b,SP[b-4],lambda m,l,v:nylon(m-12,l*1.4,v),'nyl',q,1.); b==0 and hit(s,0,'c',.7)
for b in range(8,24): c=V[b%8]; wa(b,c); wah(b,c); beat(s,b,FI if b in(15,23) else FU); lm(s,b,SP[b%8],lambda m,l,v:nylon(m-12,l*1.4,v),'nyl',q,1.) if b<16 else lm(s,b,SP[b%8],blech,'br',q,1.,-0); b<16 and b%4>1 and sta(b,c); b%8==0 and hit(s,s.t(b),'c',.9)
def jagd(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.xxx.x.x.x.x.xx'); [s.bs(s.t(b,k*2),c[0]-12 if c[0]>=42 else c[0],q*1.8,1.,rr=b+k) for k in range(8)]; beat(s,b,FI if i==n-1 else (HR if i%8<4 else PU)); lm(s,b,SP[i%8],blech,'br',q,1.); lm(s,b,SP[i%8],lead,'ld',q,.7); i%2==0 and hit(s,s.t(b),'c',1.)
jagd(24,16)
for b in range(40,48): c=V[b%8]; wa(b,c,.9); wah(b,c,.9); beat(s,b,{'h':'x.xxx.xxx.xxx.xx','k':'x.........x.....','s':'............o...'} if b<47 else FI,.8); lm(s,b,SP[b%8],floete,'fl',q,1.); b%2==1 and sta(b,c,.8)
jagd(48,16)
h=ir(1.3,6200,.016,4); d=drums(s,.45); b=bass(s,2.2); G=guitars(s,'gl','gr',28,.36); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*1.0+G+rev(w(N('wah',200),.008)*.17,h,.12)+rev(w(N('nyl',110),.012)*.28,h,.28)+rev(w(N('br',150),.012)*.24,h,.24)+rev(w(N('fl'),.015)*.20,h,.32)+delay(rev(w(N('ld',250),.014)*.13,h,.2),q*3,.3,3,.2),'studio_4.ogg',64*s.bar)
