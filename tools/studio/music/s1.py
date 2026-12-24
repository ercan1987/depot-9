from film import *
# „Zwölf Uhr Mittags“ – Prärie-Surf: Twang, Pfeifen, Galopp, dann Punk, e-Moll, 168 BPM
s=Song(168,72); q=s.bar/16; g=rr_(s,q); Em,G_,D_,C_,Am,B7,F_=(40,(64,67,71)),(43,(62,67,71)),(38,(62,66,69)),(36,(64,67,72)),(45,(64,69,72)),(35,(63,66,71)),(41,(65,69,72))
V=[Em,Em,G_,D_,Em,Em,C_,B7]; C=[Em,C_,G_,D_,Em,C_,Am,B7]
GAL={'k':'x...x...x...x...','T':'x.xxx.xxx.xxx.xx','s':'....x.......x...'}; GA={'T':'x.xxx.xxx.xxx.xx'}; PU={'k':'x.....x.x.....x.','s':'....x.......x...','h':'x.x.x.x.x.x.x.x.'}; PC={'k':'x.....x.x.x...x.','s':'....x.......x...','O':'x...x...x...x...'}; F1={'s':'x.x.xxx.xxxxxxxx','k':'x...x...x...x...'}
bas=lambda b,r,v=1.:[s.bs(s.t(b,i),(r-12 if r>=42 else r)+(7 if i in(8,11) and r<45 else 0),q*l*.95,v,rr=b+i) for i,l in((0,2),(2,1),(3,1),(4,2),(6,1),(7,1),(8,2),(10,1),(11,1),(12,2),(14,1),(15,1))]
tw=lambda b,L,v=1.,o=0:[s.add('tw',s.t(b,i),twang(m+o,l*q*1.15,v)) for i,m,l in L]
RI=[[(0,52,3),(3,55,3),(6,59,4),(10,57,2),(12,55,4)],[(0,52,3),(3,55,3),(6,57,10)],[(0,55,3),(3,59,3),(6,62,4),(10,59,2),(12,55,4)],[(0,54,3),(3,57,3),(6,50,10)],[(0,52,3),(3,55,3),(6,59,4),(10,62,2),(12,64,4)],[(0,64,3),(3,62,3),(6,59,10)],[(0,60,3),(3,59,3),(6,55,4),(10,57,2),(12,60,4)],[(0,59,3),(3,57,3),(6,54,10)]]
M=[[(0,76,8),(8,79,4),(12,78,4)],[(0,76,12),(12,71,4)],[(0,74,8),(8,79,4),(12,83,4)],[(0,81,14)],[(0,83,8),(8,86,4),(12,83,4)],[(0,79,12),(12,76,4)],[(0,76,6),(6,79,6),(12,76,4)],[(0,75,14)]]
T=[[(0,88,6),(6,86,2),(8,83,8)],[(0,84,6),(6,83,2),(8,79,8)],[(0,83,6),(6,86,2),(8,91,8)],[(0,90,8),(8,86,8)],[(0,88,6),(6,91,2),(8,88,8)],[(0,84,4),(4,86,4),(8,88,8)],[(0,84,6),(6,81,2),(8,76,8)],[(0,83,8),(8,87,8)]]
for b in range(8): tw(b,RI[b]); b>=2 and beat(s,b,GA if b<6 else GAL if b<7 else F1,.6+.05*b); b>=4 and lm(s,b,M[b-4],pfiff,'pf',q,1.); b%4==0 and s.add('bel',s.t(b),bell(52,3.4,1.2))
for b in range(8,24): c=V[b%8]; tw(b,RI[b%8],.9); bas(b,c[0]); beat(s,b,F1 if b in(15,23) else GAL); b>=16 and (lm(s,b,M[b%8],pfiff,'pf',q,1.),g(b,c[0],'x.xx' if False else 'o.ooo.ooo.ooo.oo')); b%8==0 and hit(s,s.t(b),'c',1.)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.xxx.xxx.xxx.xx'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else PC); lm(s,b,T[i%8],blech,'br',q,1.,-12); lm(s,b,T[i%8],lambda m,l,v:chor([m-24,m-12],l,v),'chor',q,.8); i%2==0 and hit(s,s.t(b),'c',1.)
cho(24,16)
for b in range(40,48): c=V[b%8]; tw(b,RI[b%8]); b%2==0 and s.add('bel',s.t(b),bell(52 if b%4==0 else 50,3.,1.)); lm(s,b,M[b%8],pfiff,'pf',q,1.1); beat(s,b,{'k':'x.......x.......','T':'............x.xx'} if b<47 else F1,.8)
for b in range(48,56): c=V[b%8]; g(b,c[0],'x.xxx.xxx.xxx.xx'); tw(b,RI[b%8],1.,12); bas(b,c[0]); beat(s,b,F1 if b==55 else PU); b%4==0 and hit(s,s.t(b),'c',1.)
cho(56,16)
h=ir(2.2,5200,.025,4); d=drums(s,.6); b=bass(s,2.6); G=guitars(s,'gl','gr',24,.32); z=s.tr; nn=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.9+G+delay(rev(w(nn('tw',80),.013)*.34,h,.34),q*3,.25,3,.18)+rev(w(nn('pf'),.017)*.24,h,.45)+rev(w(nn('br',150),.012)*.22,h,.22)+rev(w(nn('chor',120),.02)*.17,h,.35)+rev(w(nn('bel'))*.12,h,.5),'studio_1.ogg',72*s.bar)
