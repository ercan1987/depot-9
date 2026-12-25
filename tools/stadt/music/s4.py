from klang import *
# „Hydrant offen“ – sommerlicher Ska mit Orgel-Offbeats und Bläsern, D-Dur, 152 BPM
s=Song(152,76); q=s.bar/16; g=rr_(s,q); D_,G_,A_,Bm,Em,Fs=(38,(62,66,69)),(43,(62,67,71)),(45,(61,64,69)),(47,(62,66,71)),(40,(64,67,71)),(42,(61,66,70))
V=[D_,Bm,G_,A_]; C=[G_,A_,D_,Bm,G_,A_,D_,D_]
SK={'k':'x.......x.......','s':'....x.......x...','h':'..x...x...x...x.'}; SV={'k':'x..x....x..x....','s':'....x.......x.x.','h':'x.x.x.x.x.x.x.x.'}; F1={'s':'x..xx..xx.xxxxxx','k':'x...x...x...x...'}; RO={'k':'x...x...x...x...','s':'....x.......x...','O':'..x...x...x...x.'}
bas=lambda b,r:[s.bs(s.t(b,i*4),(r-12 if r>=43 else r)+(0,4,7,9)[i] if True else 0,q*3.4,1.05,rr=b+i) for i in range(4)]
off=lambda b,c,v=1.:[(s.add('or',s.t(b,i),sum(tklav(m,q*.9,v*.6) for m in c[1])),s.add('or',s.t(b,i),sum(rhodes(m+12,q*.8,v*.5) for m in c[1]))) for i in(2,6,10,14)]
M=[[(0,78,2),(3,81,1),(4,86,3),(8,85,2),(10,81,2),(12,78,4)],[(0,83,2),(3,81,1),(4,78,3),(8,74,2),(10,78,5)],[(0,79,2),(3,83,1),(4,86,3),(8,88,2),(10,86,5)],[(0,85,3),(4,81,3),(8,76,2),(10,79,2),(12,76,4)]]
T=[[(0,86,4),(4,83,4),(8,79,8)],[(0,85,4),(4,81,4),(8,76,8)],[(0,78,4),(4,81,4),(8,86,8)],[(0,90,6),(6,88,2),(8,86,8)],[(0,91,4),(4,88,4),(8,86,8)],[(0,88,4),(4,85,4),(8,81,8)],[(0,86,14)],[(8,81,2),(10,83,2),(12,85,3)]]
for b in range(4): off(b,V[b]); b>1 and bas(b,V[b][0]); beat(s,b,SK if b<3 else F1,.8)
def vers(b0,n,ins,k):
    for i in range(n): b=b0+i; c=V[i%4]; bas(b,c[0]); off(b,c); beat(s,b,F1 if i%8==7 else (SK,SV)[i%2]); lm(s,b,M[i%4],ins,k,q,1.); i%8==0 and hit(s,s.t(b),'c',.8)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; bas(b,c[0]); off(b,c); g(b,c[0],'x.xxx.xxx.xxx.xx'); beat(s,b,F1 if i%8==7 else RO); lm(s,b,T[i%8],blech,'bl',q,1.); lm(s,b,T[i%8],lead,'ld',q,.7); i%4==0 and hit(s,s.t(b),'c',.9)
vers(4,16,blech,'bl'); cho(20,16); vers(36,8,sax,'sx'); 
for i in range(8): b=44+i; c=[Em,Em,G_,G_,Em,Fs,Bm,A_][i]; bas(b,c[0]); off(b,c); beat(s,b,SK if i<7 else F1,.85); lm(s,b,[[(0,76,3),(4,79,3),(8,83,7)],[(0,81,3),(4,79,3),(8,76,7)]][i%2],tromp,'bl',q,1.)
vers(52,8,blech,'bl'); cho(60,14)
for b in range(74,76): b==74 and (hit(s,s.t(b),'c',1.),s.bs(s.t(b),26,s.bar*1.2,1.,rr=1),off(b,D_),s.add('bl',s.t(b),blech(78,q*8)))
h=ir(1.2,6000,.02,4); d=drums(s,.5); b=bass(s,2.2); G=guitars(s,'gl','gr',22,.22); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*1.1+G+rev(w(N('or',200),.016)*.24,h,.16)+rev(w(N('bl',200),.014)*.28,h,.22)+rev(w(N('sx',200),.012)*.24,h,.25)+rev(w(N('ld',220),.014)*.13,h,.25),'stadt_4.ogg',75.6*s.bar)
