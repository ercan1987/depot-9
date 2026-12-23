from luft import *
# „Handgepäck“ – Ska-Punk mit Bläsersatz, G-Dur/e-Moll, 168 BPM
s=Song(168,72); q=s.bar/16; g=rr_(s,q); G_,E_,C_,D_,A_,B_=((43,(62,67,71)),(40,(64,67,71)),(36,(64,67,72)),(38,(66,69,74)),(45,(64,69,72)),(47,(63,66,71)))
V=[G_,E_,C_,D_]; C=[C_,D_,G_,E_,C_,D_,B_,E_]
sk=lambda b,c,v=1.:[s.gt(k,s.t(b,i),list(c[1]),q*1.1,v*.8,rr=b+i,det=d,strum=.003) for k,d in(('sl',-3),('sr',3)) for i in(2,6,10,14)]
og=lambda b,c,v=1.:[s.add('org',s.t(b,i),org(m,q*1.2,'p',v*.5)) for i in(2,6,10,14) for m in c[1]]
WA=lambda b,c:[s.bs(s.t(b,i*2),(c[0]-12 if c[0]>=42 else c[0])+o,q*1.8,1. if i%2==0 else .85,rr=b+i) for i,o in enumerate((0,4 if c in(G_,C_,D_) else 3,7,9 if c in(G_,C_,D_) else 10,12,9 if c in(G_,C_,D_) else 10,7,4 if c in(G_,C_,D_) else 3))]
BL=[[(0,74,3),(4,74,1),(6,76,2),(8,79,6)],[(0,83,3),(4,79,2),(8,76,6)],[(0,76,3),(4,76,1),(6,79,2),(8,84,6)],[(0,81,2),(4,78,2),(8,74,2),(10,76,2),(12,78,3)]]
RF=[[(0,79,4),(4,84,4),(8,83,8)],[(0,81,4),(4,86,4),(8,84,4),(12,81,4)],[(0,83,6),(6,79,2),(8,74,8)],[(0,79,4),(4,83,4),(8,88,8)],[(0,88,4),(4,86,4),(8,84,8)],[(0,86,4),(4,84,4),(8,81,8)],[(0,83,8),(8,87,8)],[(0,88,16)]]
SK={'k':'x.......x.......','s':'....x.......x...','h':'x.o.x.o.x.o.x.o.'}; S2={'k':'x...x...x...x...','s':'....x.......x..o','r':'x.x.x.x.x.x.x.x.'}; PU={'k':'x.....x.x.....x.','s':'....x.......x...','O':'x...x...x...x...'}; FI={'s':'xx.xx.xxx.xxxxxx','k':'x...x...x...x...'}; OS={'x':'....x.......x...','h':'x.o.x.o.x.o.x.o.','k':'x.......x.......'}
br=lambda b,L,v=1.:(lm(s,b,L,blech,'bl',q,v),lm(s,b,[(i,m-5 if (m-5)%12 in(2,4,6,7,9,11,0) else m-4,l) for i,m,l in L],blech,'b2',q,v*.8))
for b in range(8): c=V[b%4]; WA(b,c); beat(s,b,OS if b<7 else FI); b>=2 and sk(b,c); b>=4 and og(b,c); b in(3,7) and br(b,[(8,74,1),(10,76,1),(12,78,3)])
for b in range(8,24): c=V[b%4]; WA(b,c); sk(b,c); og(b,c,.7); beat(s,b,FI if b==23 else (SK if b<16 else S2)); br(b,BL[b%4]) if b%8>=4 or b>=16 else None; b%8==0 and hit(s,s.t(b),'c',.9)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.x.x.x.x.x.x.xx'); [s.bs(s.t(b,k*2),c[0]-12 if c[0]>=42 else c[0],q*1.8,1.,rr=b+k) for k in range(8)]; beat(s,b,FI if i==n-1 else PU); br(b,RF[i%8]); i%4==3 and s.add('chor',s.t(b,8),chor([c[0]+12,c[1][1]],s.bar*.4,1.)); i%2==0 and hit(s,s.t(b),'c',1.)
cho(24,16)
SO=[[(0,79,2),(2,81,2),(4,83,2),(6,86,4),(12,83,4)],[(0,88,3),(4,86,2),(8,83,2),(10,79,2),(12,76,4)],[(0,76,2),(2,79,2),(4,84,4),(8,83,2),(10,79,2),(12,76,2),(14,79,2)],[(0,81,4),(4,78,2),(6,81,2),(8,86,8)]]
for b in range(40,48): c=V[b%4]; WA(b,c); og(b,c); beat(s,b,OS if b<47 else FI); sk(b,c,.7); lm(s,b,SO[b%4],lambda m,l,v:blech(m-12,l,v),'solo',q,1.)
for b in range(48,56): c=V[b%4]; WA(b,c); sk(b,c); og(b,c); beat(s,b,S2 if b<55 else FI); br(b,BL[b%4]); b%4==0 and hit(s,s.t(b),'c',.9)
cho(56,16)
d=drums(s,.55); b=bass(s,2.); G=guitars(s,'gl','gr',26,.36); h=ir(.9,6500,.012,4); cl=np.stack([cleanamp(nz_(s.tr['sl'])*1.2),cleanamp(nz_(s.tr['sr'])*1.2)],1); cl=cl/np.abs(cl).max()*.40
master(d+b*1.05+G+rev(cl,h,.1)+w(nz_(hp(s.tr['org'],300)))*.12+rev(np.stack([nz_(s.tr['bl'])*.9+nz_(s.tr['b2'])*.45,nz_(s.tr['bl'])*.55+nz_(s.tr['b2'])*.8],1)*.27,h,.2)+rev(w(nz_(s.tr['solo']),.013)*.25,h,.25)+rev(w(nz_(s.tr['chor']),.02)*.22,h,.3),'flug_3.ogg',72*s.bar)
