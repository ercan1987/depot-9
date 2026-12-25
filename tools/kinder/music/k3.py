from spiel import *
# „Murmeln im Kopf“ – Funk-Rock im Halftime mit Xylofon und Slap-Bass, d-Dorisch, 112 BPM
s=Song(112,58); q=s.bar/16; g=rr_(s,q); Dm,G_,Am,C_,Bb,F_,A7=(38,(57,60,65)),(43,(59,62,65)),(45,(57,60,64)),(36,(55,60,64)),(46,(58,62,65)),(41,(57,60,65)),(45,(57,61,67))
V=[Dm,Dm,G_,G_,Dm,Dm,C_,A7]; C=[Bb,F_,C_,Dm,Bb,F_,A7,A7]
FU={'k':'x..x..x...x.....','s':'....x.......x..x','h':'xxxxxxxxxxxxxxxx'}; FV={'k':'x.x....x..x..x..','s':'....x..x....x...','h':'x.xxx.xxx.xxx.xx'}; RO={'k':'x.....x.x.x.....','s':'....x.......x...','O':'x...x...x...x...'}; F1={'s':'x..xx.x.xxxxxxxx','k':'x...x...x...x...'}
BL=[(0,0,1.6),(3,0,.8),(4,12,.8),(6,10,1.4),(8,0,1.),(10,7,1.),(11,10,.8),(13,12,1.),(15,3,.8)]; BM=[(0,0,1.6),(2,0,.8),(3,12,.8),(6,7,1.),(7,10,.8),(10,0,1.4),(12,3,.9),(14,5,.9)]
bas=lambda b,r:[s.bs(s.t(b,p),(r-12 if r>=43 else r)+k,q*l,1.05,rr=b+int(p)) for p,k,l in(BL if b%2==0 else BM)]
M=[[(0,74,1),(2,77,1),(3,79,1),(5,81,2),(8,79,1),(10,77,1),(11,74,3)],[(4,72,1),(6,74,1),(7,77,2),(10,74,4)],[(0,79,1),(2,83,1),(3,86,1),(5,83,2),(8,81,1),(10,79,1),(11,77,3)],[(4,74,1),(6,77,1),(7,79,2),(10,74,4)],[(0,86,1),(2,84,1),(3,81,1),(5,79,2),(8,77,1),(10,79,1),(11,81,3)],[(4,77,1),(6,74,1),(7,72,2),(10,74,4)],[(0,76,1),(2,79,1),(3,84,1),(5,79,2),(8,76,2),(11,72,3)],[(0,73,1),(2,76,1),(4,79,2),(7,81,2),(10,85,4)]]
T=[[(0,82,6),(6,81,2),(8,77,8)],[(0,81,6),(6,77,2),(8,72,8)],[(0,76,4),(4,79,4),(8,84,8)],[(0,81,4),(4,77,4),(8,74,8)],[(0,82,4),(4,86,4),(8,89,8)],[(0,88,4),(4,84,4),(8,81,8)],[(0,79,4),(4,76,4),(8,73,4),(12,76,4)],[(0,81,14)]]
wah=lambda b,c,v=1.:[s.add('or',s.t(b,i),sum(tklav(m+12,q*.7,v*.7) for m in c[1])) for i in(2,5,10,13)]
def roll(b,i0=0): r=np.random.default_rng(b); [s.add('mu',s.t(b,i0+i*.5+.1*r.random()),xylo(98-i*2,.1,.35)) for i in range(16)]   # Murmel kullert herunter
roll(0); [lm(s,b,M[b%2],xylo,'xy',q,1.) for b in range(4)]; bas(2,38); bas(3,38); beat(s,3,F1,.8); roll(2,4)
def vers(b0,n):
    for i in range(n): b=b0+i; c=V[i%8]; bas(b,c[0]); beat(s,b,F1 if i==n-1 else (FU,FV)[i%2]); lm(s,b,M[i%8],xylo,'xy',q,1.); wah(b,c); i>=8 and g(b,c[0],'x..x....x..x..x.'); i%4==0 and hit(s,s.t(b),'c',.8); i%8==7 and roll(b)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; bas(b,c[0]); g(b,c[0],'x.xxx.xxx.xxx.xx'); beat(s,b,F1 if i==n-1 else RO); lm(s,b,T[i%8],lead,'ld',q,1.); lm(s,b,T[i%8],gspiel,'gs',q,.8); lm(s,b,T[i%8],lambda m,l,v:chor([m-24,m-12],l,v),'chor',q,.8); i%4==0 and hit(s,s.t(b),'c',1.)
vers(4,12); cho(16,8)
for i in range(8): b=24+i; c=V[i%8]; bas(b,c[0]); beat(s,b,FU if i<7 else F1,.9); lm(s,b,[[(0,62,3),(4,65,2),(7,67,3),(12,69,3)],[(0,72,2),(3,69,2),(6,67,2),(8,65,6)]][i%2],twang,'tw',q,1.); i%2==1 and roll(b,4)
vers(32,8); cho(40,12)
for b in range(52,54): b==52 and (hit(s,s.t(b),'c',1.),s.bs(s.t(b),26,s.bar*1.2,1.,rr=1),g(b,38,'x...............'),roll(b))
h=ir(1.2,6000,.02,4); d=drums(s,.55); b=bass(s,2.2); G=guitars(s,'gl','gr',22,.24); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*1.1+G+delay(rev(w(N('xy',150),.014)*.28,h,.22),q*3,.28,3,.2)+rev(w(N('or',200),.018)*.15,h,.2)+rev(w(N('gs',300),.014)*.18,h,.25)+rev(w(N('ld',220),.014)*.20,h,.25)+rev(w(N('chor',110),.021)*.15,h,.3)+rev(w(N('tw',120),.012)*.24,h,.3)+rev(w(N('mu',300),.02)*.12,h,.3),'kinder_3.ogg',53.6*s.bar)
