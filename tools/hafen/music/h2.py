from see import *
# „Klabautermann“ – Piraten-Jig, e-Moll, 6/8 (zwei Schläge je Takt), 142 BPM
s=Song(284/2,112); s.bar=2*s.b*2/2*1.; s.bar=60/142*2; s.n=int((112*s.bar+2)*SR); q=s.bar/6; g=rr_(s,q); E_,D_,C_,B_,G_,A_=((40,(64,67,71)),(50,(62,66,69)),(48,(64,67,72)),(47,(63,66,71)),(43,(62,67,71)),(45,(64,69,72)))
V=[E_,E_,D_,D_,C_,C_,B_,B_]; C=[G_,D_,E_,C_,G_,D_,B_,E_]
R=[[76,79,76,71,74,76],[79,78,76,71,71,71],[74,78,81,78,74,69],[71,73,74,69,69,69],[72,76,79,76,72,67],[72,74,76,79,78,76],[75,78,83,81,78,75],[71,73,75,76,78,75]]; R2=[[88,0,83,79,0,76],[78,79,78,76,74,71],[86,0,81,78,0,74],[78,0,76,74,0,69],[84,0,79,76,0,72],[79,81,79,78,76,74],[83,0,78,75,0,71],[76,0,0,76,0,0]]
T=[(0,83,3),(3,79,3)],[(0,81,2),(2,79,1),(3,78,3)],[(0,79,2),(2,78,1),(3,76,3)],[(0,76,1),(1,78,1),(2,79,1),(3,76,3)],[(0,83,3),(3,86,3)],[(0,86,2),(2,83,1),(3,81,3)],[(0,83,2),(2,81,1),(3,78,3)],[(0,76,6)]
jig=lambda b,L,f,k,v=1.,o=0:[s.add(k,s.t(b,i,6),f(m+o,q*(.9 if L[(i+1)%6] else 1.8),v*(1. if i%3==0 else .8))) for i,m in enumerate(L) if m]
bas=lambda b,r:[s.bs(s.t(b,i,6),(r-12 if r>=43 else r)+(7 if i==5 else 0),q*(1.8 if i%3==0 else .9),1. if i%3==0 else .8,rr=b+i) for i in(0,2,3,5)]
A1={'k':'x..x..','s':'...x..','h':'x.xx.x'}; A2={'k':'x.x..x','s':'...x..','O':'x..x..'}; TM={'k':'x..x..','T':'x.xx.x'}; F={'s':'xxxxxx','k':'x..x..'}; F2={'t':'xx.x..','T':'...xxx','s':'x.....'}
ho=lambda b,i,c,l=1.5:s.add('chor',s.t(b,i,6),chor([c[0]+(12 if c[0]<46 else 0),c[1][0],c[1][2]],l*q))
for b in range(16): c=V[b//1%8]; jig(b,R[b%8],fid,'fid',1.); b>=8 and jig(b,R[b%8],akk,'akk',.6,-12); b>=4 and beat(s,b,TM if b<15 else F); b>=8 and b%2 and ho(b,3,c)
for b in range(16,48): c=V[b%8]; g(b,c[0],'x.xx.x' if b>=32 else 'x.ox.o'); bas(b,c[0]); beat(s,b,(F if b%16==15 else F2) if b%8==7 else A1); jig(b,(R if b<32 else R2)[b%8],fid,'fid'); jig(b,(R if b<32 else R2)[b%8],akk,'akk',.8,-12 if b>=32 else 0); b%8==0 and hit(s,s.t(b),'c',1.); b%4==3 and ho(b,3,c)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x..x.x'); bas(b,c[0]); beat(s,b,F if i==n-1 else (F2 if i%8==7 else A2)); [(s.add('chor',s.t(b,k,6),chor([m-12,m],l*q*.92,.9)),s.add('akk',s.t(b,k,6),akk(m,l*q*.92,.9)),s.add('fid',s.t(b,k,6),fid(m+(0 if m>84 else 12),l*q*.92,.7))) for k,m,l in T[i%8]]; i%2==0 and hit(s,s.t(b),'c',.95)
cho(48,16)
for b in range(64,80): c=[E_,C_,A_,B_][((b-64)//2)%4]; [s.bs(s.t(b,i,6),c[0]-12 if c[0]>=43 else c[0],q*2.6,.9,rr=b) for i in(0,3)]; beat(s,b,{'k':'x.....','x':'...x..','T':'..x..x'} if b<78 else F); s.add('akk',s.t(b),akk(c[1][0],s.bar*.95,.7)); s.add('akk',s.t(b),akk(c[1][2],s.bar*.95,.7)); b>=72 and jig(b,R2[b%8] if (b//2)%4 else R[b%8],fid,'fid',.9); b%2 and ho(b,3,c,2.5)
for b in range(80,96): c=V[b%8]; g(b,c[0],'x.xx.x'); bas(b,c[0]); beat(s,b,F2 if b%8==7 else A2); jig(b,R[b%8],fid,'fid',1.,12 if b>=88 and max(R[b%8])<80 else 0); jig(b,R[b%8],akk,'akk',.9); b%8==0 and hit(s,s.t(b),'c',1.); b%2 and ho(b,3,c)
cho(96,16)
w=lambda x,t=.011:np.stack([x,np.roll(x,int(t*SR))],1); d=drums(s,.5); b=bass(s,3.); G=guitars(s,'gl','gr',28,.38); h=ir(1.1,6000,.015,4)
master(d+b*.95+G+rev(w(nz_(hp(s.tr['akk'],200)))*.18,h,.14)+rev(w(nz_(hp(s.tr['fid'],300)),.017)[:,::-1]*.22,h,.2)+rev(w(nz_(hp(s.tr['chor'],150)),.021)*.26,h,.28),'hafen_2.ogg',112*s.bar)
