from klang import *
# „Erste U-Bahn“ – staubiger Hip-Hop mit E-Piano und gestopfter Trompete, a-Moll, 92 BPM
s=Song(92,48); q=s.bar/16; Am,F_,Dm,E7,C_,G_=(45,(57,60,64,67)),(41,(57,60,64,69)),(38,(57,60,65,69)),(40,(56,59,62,68)),(36,(55,60,64,71)),(43,(59,62,65,69))
V=[Am,F_,Dm,E7]; C=[F_,G_,Am,C_,F_,G_,Am,E7]
B1={'k':'x..x......x.....','s':'....x.......x...','h':'x.x.x.x.x.x.x.x.'}; B2={'k':'x..x...x..x..x..','s':'....x..x....x...','h':'x.x.x.xxx.x.x.xx'}; F1={'s':'....x..x..x.xxxx','k':'x..x......x.....','h':'x.x.x.x.x.......'}
bas=lambda b,r:[s.bs(s.t(b,p+(.35 if p%2 else 0)),(r-12 if r>=43 else r)+k,q*l,1.1,rr=b+p) for p,k,l in((0,0,2.6),(3,0,.9),(6,7,1.6),(10,0,2.2),(13,(10 if b%2 else 12),1.),(15,7,.8))]
M=[[(0,69,3),(4,72,1),(5,74,1),(6,76,4),(12,74,2),(14,72,2)],[(0,72,2),(3,69,5),(10,67,1),(11,69,4)],[(0,74,3),(4,77,2),(7,76,1),(8,74,4),(13,72,1),(14,74,2)],[(0,71,3),(4,68,3),(8,64,6)]]
N_=[[(2,76,2),(5,79,1),(6,81,5),(12,79,3)],[(0,77,3),(4,76,1),(5,72,6),(13,74,2)],[(2,77,2),(5,81,1),(6,84,4),(11,81,4)],[(0,80,4),(5,76,2),(8,74,2),(11,71,4)]]
def ep(b,c,v=1.): [s.add('rh',s.t(b,i),akk(rhodes)(c[1],q*l,v)) for i,l in((0,5),(6.4,1.2),(10,4))]
def teil(b0,n,mel=None,ins=tromp,bt=B1,p=V):
    for i in range(n): b=b0+i; c=p[i%len(p)]; ep(b,c); bas(b,c[0]); beat(s,b,F1 if i%8==7 else bt if i%2==0 else B2,.95); mel and lm(s,b,mel[i%4],ins,'tr',q,1.)
for b in range(2): ep(b,V[b])
for b in range(2,4): ep(b,V[b]); bas(b,V[b][0])
teil(4,8); teil(12,8,M); teil(20,8,N_,sax,B2,C); teil(28,4,[[(0,69,12)],[(0,65,12)],[(0,62,12)],[(0,64,12)]],lambda m,d,v:rhodes(m+12,d,v)); teil(32,8,M,sax); teil(40,6,N_,tromp,B2,C)
ep(46,Am); bas(46,45); ep(47,Am,.6)
h=ir(1.1,4800,.02,4); d=drums(s,.42); b=bass(s,2.); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k]); kn=knistern(len(d)/SR+1)[:len(d)]
master(d*1.05+b*1.15+rev(w(N('rh',110),.016)*.34,h,.18)+delay(rev(w(N('tr',220),.012)*.26,h,.28),q*3,.30,3,.2)+w(kn,.01)*.05,'stadt_1.ogg',47.6*s.bar)
