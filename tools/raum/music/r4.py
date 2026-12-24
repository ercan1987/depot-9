from welt import *
# „T minus Jetzt“ – Vollgas-Punk mit Countdown-Piepsen und Startrampe, D-Dur/h-Moll, 184 BPM
s=Song(184,88); q=s.bar/16; g=rr_(s,q); D_,A_,Bm,G_,Em,F7=(38,(62,66,69)),(33,(61,64,69)),(35,(59,62,66)),(43,(59,62,67)),(40,(59,64,67)),(42,(58,61,66))
V=[Bm,G_,D_,A_,Bm,G_,Em,F7]; C=[D_,A_,Bm,G_,D_,A_,G_,A_]
PU={'k':'x.....x.x.....x.','s':'....x.......x...','h':'x.x.x.x.x.x.x.x.'}; PC={'k':'x...x.x.x...x.x.','s':'..x...x...x...x.','O':'x...x...x...x...'}; TO={'T':'x.x.x.x.x.x.x.x.','k':'x.......x.......'}; F1={'s':'x.x.xxx.xxxxxxxx','k':'x...x...x...x...'}; HA={'k':'x.......x.x.....','s':'........x.......','O':'x...x...x...x...'}
ba=lambda b,r,v=1.:[s.bs(s.t(b,i),(r-12 if r>=42 else r)+(7 if i==14 and r<44 else 0),q*1.8,v,rr=b+i) for i in range(0,16,2)]
AR=(0,2,1,3,2,1,3,2); ar=lambda b,c,v=1.:[s.add('ar',s.t(b,i),arp((*c[1],c[1][0]+12)[AR[i//2]]+12,q*1.6,v)) for i in range(0,16,2)]
M=[[(0,74,6),(6,73,2),(8,71,8)],[(0,74,6),(6,76,2),(8,79,8)],[(0,78,8),(8,74,8)],[(0,76,8),(8,73,8)],[(0,74,6),(6,78,2),(8,83,8)],[(0,83,8),(8,79,8)],[(0,79,8),(8,76,8)],[(0,78,8),(8,82,8)]]
T=[[(0,86,8),(8,81,8)],[(0,85,8),(8,88,8)],[(0,86,6),(6,85,2),(8,83,8)],[(0,83,8),(8,79,8)],[(0,86,8),(8,90,8)],[(0,88,8),(8,85,8)],[(0,83,8),(8,86,8)],[(0,88,14)]]
for b in range(8): s.add('fl',s.t(b),flae((V[b][0]+12,*V[b][1]),s.bar,.5+.08*b)); [s.add('bu',s.t(b,i),bup(83 if b<7 else 95,.09,1.)) for i in((0,8) if b<4 else (0,4,8,12))]; b>=4 and beat(s,b,TO if b<7 else F1,.5+.07*b)
for b in range(8,24): c=V[b%8]; g(b,c[0],'x.x.xxx.x.x.xxx.' if b<16 else 'o.ooo.ooo.ooo.oo'); ba(b,c[0]); beat(s,b,F1 if b in(15,23) else PU); b>=16 and (lm(s,b,M[b%8],lead,'ld',q,.9),ar(b,c,.7)); b%8==0 and hit(s,s.t(b),'c',1.)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'xxxxxxxxxxxxxxxx' if i%8==7 else 'x.xxx.xxx.xxx.xx'); ba(b,c[0],1.1); ar(b,c,.9); beat(s,b,F1 if i==n-1 else PC); lm(s,b,T[i%8],lead,'ld',q,1.15); lm(s,b,T[i%8],lambda m,l,v:chor([m-24,m-12],l,v),'chor',q,.8); i%2==0 and hit(s,s.t(b),'c',1.)
cho(24,16)
for b in range(40,56): c=V[b%8]; s.add('fl',s.t(b),flae((c[0]+12,*c[1]),s.bar,1.)); lm(s,b,M[b%8],blech if b>=48 else floete,'br',q,1.,-12 if b>=48 else 0); [s.add('bu',s.t(b,i),bup(83,.09,.7)) for i in((0,8) if b<52 else (0,4,8,12))]; b%2==0 and s.add('bel',s.t(b),bell(47 if b%4==0 else 50,2.6,1.)); b>=44 and beat(s,b,HA if b<55 else F1,.8); b>=48 and ba(b,c[0],.8)
for b in range(56,64): c=V[b%8]; g(b,c[0],'x.x.xxx.x.x.xxx.'); ba(b,c[0]); beat(s,b,F1 if b==63 else PU); lm(s,b,M[b%8],lead,'ld',q,1.,12); b%4==0 and hit(s,s.t(b),'c',1.)
cho(64,24)
h=ir(1.9,5600,.022,4); d=drums(s,.55); b=bass(s,2.8); G=guitars(s,'gl','gr',26,.34); z=s.tr; nn=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.9+G+delay(rev(w(nn('ar',250),.009)*.17,h,.25),q*3,.3,3,.2)+rev(w(nn('ld',150),.013)*.26,h,.28)+rev(w(nn('chor',120),.02)*.15,h,.35)+rev(w(nn('fl',160),.019)*.18,h,.4)+rev(w(nn('br',150),.012)*.20,h,.3)+delay(rev(w(nn('bu',400),.0)*.12,h,.35),q*4,.3,3,.25)+rev(w(nn('bel'))*.11,h,.5),'raum_4.ogg',88*s.bar)
