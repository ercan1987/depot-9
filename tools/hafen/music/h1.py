from see import *
# „Ablandiger Wind“ – Shanty-Punk, d-dorisch, 184 BPM
s=Song(184,84); q=s.bar/16; g=rr_(s,q); D_,C_,F_,G_,A_,Bb=((50,(62,65,69)),(48,(64,67,72)),(41,(65,69,72)),(43,(62,67,71)),(45,(64,69,72)),(46,(62,65,70)))
bas=lambda b,r,v=1.:[s.bs(s.t(b,i*2),(r-12 if r>=43 else r)+(7 if i in(3,7) else 0),q*1.9,v if i%2==0 else .82*v,rr=b+i) for i in range(8)]
V=[D_,D_,C_,A_,D_,D_,C_,D_]; C=[F_,C_,D_,D_,Bb,C_,D_,D_]
SK={'k':'x.....x...x.....','s':'....x.......x...','h':'x.x.x.x.x.x.x.x.'}; PO={'k':'x...x...x...x...','s':'..x...x...x...x.','O':'x...x...x...x...'}; F1={'k':'x.......x.......','s':'x.x.xxx.xxxxxxxx'}; F2={'k':'x...x...x...x...','s':'x.oox.oox.oo....','t':'............xx..','T':'..............xx'}; ST={'k':'x...x...x...x...','s':'....x.......x...'}
M=[[(0,74,4),(4,69,2),(6,69,2),(8,74,2),(10,76,2),(12,77,4)],[(0,76,2),(2,74,2),(4,72,2),(6,74,2),(8,69,8)],[(0,72,4),(4,67,2),(6,67,2),(8,72,2),(10,74,2),(12,76,4)],[(0,74,2),(2,72,2),(4,71,2),(6,72,2),(8,69,8)],[(0,74,4),(4,69,2),(6,69,2),(8,74,2),(10,76,2),(12,77,4)],[(0,79,2),(2,77,2),(4,76,2),(6,77,2),(8,81,8)],[(0,79,4),(4,76,4),(8,72,2),(10,74,2),(12,76,4)],[(0,74,12),(12,69,4)]]
T=[[(0,81,6),(6,79,2),(8,77,8)],[(0,79,6),(6,77,2),(8,76,8)],[(0,77,4),(4,76,4),(8,74,8)],[(8,69,2),(10,72,2),(12,74,2),(14,76,2)],[(0,77,6),(6,79,2),(8,81,4),(12,82,4)],[(0,81,4),(4,79,4),(8,76,4),(12,72,4)],[(0,74,12)],[]]
mel=lambda b,L,f,k,v=1.,o=0:[s.add(k,s.t(b,i),f(m+o,l*q*.93,v)) for i,m,l in L]
um=lambda b,c,v=.8:[s.add('akk',s.t(b,i),akk(m,q*1.6,v*.6)) for i in(2,6,10,14) for m in c[1]]
hey=lambda b,i,c,l=2:s.add('chor',s.t(b,i),chor([c[0]+12 if c[0]<46 else c[0],c[1][1],c[1][2]],l*q))
for b in range(8): mel(b,M[b],akk,'akk',1.1); b>=4 and mel(b,M[b],fid,'fid',.7,12 if b<6 else 0); b>=2 and beat(s,b,ST if b<7 else F1); b in(3,7) and hey(b,12,V[b])
for b in range(8,24): c=V[b%8]; g(b,c[0],'x.xx.xx.x.xx.xx.' if b>=16 else 'x.o.o.o.x.o.o.o.'); bas(b,c[0]); beat(s,b,F2 if b%8==7 else SK); mel(b,M[b%8],akk,'akk'); b>=16 and mel(b,M[b%8],fid,'fid',.9,12 if b%8<5 else 0); b%8==0 and hit(s,s.t(b),'c',1.); b%4==3 and [hey(b,i,c) for i in(8,12)]
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.......x.x.x.x.' if i%2 else 'x.....x.x.......'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else (F2 if i%8==7 else PO)); s.add('chor',s.t(b),chor([c[0]+(12 if c[0]<46 else 0),c[1][0],c[1][1]],s.bar*.8,.55)); mel(b,T[i%8],chor and (lambda m,l,v:chor([m-12,m],l,v)),'chor',.9); mel(b,T[i%8],akk,'akk',.9); mel(b,T[i%8],fid,'fid',.8,12); um(b,c,.5); i%2==0 and hit(s,s.t(b),'c',1.)
cho(24,16)
for b in range(40,48): c=[D_,C_,Bb,A_][(b-40)//2]; um(b,c,1.); bas(b,c[0],.8); beat(s,b,{'k':'x...x...x...x...','x':'....x.......x...','h':'..x...x...x...x.'} if b<47 else F1); mel(b,M[(b-40)%8],fid,'fid',1.); b%2 and hey(b,12,c)
for b in range(48,64): c=V[b%8]; g(b,c[0],'x.xx.xx.x.xx.xx.'); bas(b,c[0]); beat(s,b,F2 if b%8==7 else (SK if b<56 else PO)); mel(b,M[b%8],akk,'akk'); mel(b,M[b%8],fid,'fid',.9,12 if b%8<5 else 0); b%8==0 and hit(s,s.t(b),'c',1.); b%4==3 and [hey(b,i,c) for i in(8,12)]
cho(64,20)
w=lambda x,t=.011:np.stack([x,np.roll(x,int(t*SR))],1); d=drums(s,.45); b=bass(s,3.); G=guitars(s,'gl','gr',26,.36); h=ir(1.0,6000,.015,4)
master(d+b*.95+G+rev(w(nz_(hp(s.tr['akk'],200)))*.24,h,.14)+rev(w(nz_(hp(s.tr['fid'],300)),.017)[:,::-1]*.15,h,.2)+rev(w(nz_(hp(s.tr['chor'],150)),.021)*.26,h,.28),'hafen_1.ogg',84*s.bar)
