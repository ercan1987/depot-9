from klang import *
# „Feuerleiter“ – schneller Skatepunk mit Bläsern, e-Moll/G-Dur, 190 BPM
s=Song(190,92); q=s.bar/16; g=rr_(s,q); Em,C_,G_,D_,Am,Bm=(40,(59,64,67)),(36,(60,64,67)),(43,(59,62,67)),(38,(57,62,66)),(45,(60,64,69)),(47,(59,62,66))
V=[Em,C_,G_,D_]; C=[G_,D_,Em,C_,G_,D_,C_,C_]; B=[Am,Am,Em,Em,C_,C_,D_,D_]
PU={'k':'x.....x.x.....x.','s':'....x.......x...','h':'x.x.x.x.x.x.x.x.'}; TH={'k':'x.x.x.x.x.x.x.x.','s':'..x...x...x...x.','h':'x.x.x.x.x.x.x.x.'}; F1={'s':'x.x.xxx.xxxxxxxx','k':'x...x...x...x...'}; HT={'k':'x.......x.x.....','s':'........x.......','C':'x...............'}
bas=lambda b,r:[s.bs(s.t(b,i*2),(r-12 if r>=43 else r)+(0,0,0,7,0,0,5,7)[i],q*1.8,1.,rr=b+i) for i in range(8)]
M=[[(0,76,2),(2,79,2),(4,83,3),(8,81,2),(10,79,2),(12,76,4)],[(0,76,2),(2,79,2),(4,84,4),(8,83,2),(10,79,6)],[(0,74,2),(2,79,2),(4,83,4),(8,86,2),(10,83,6)],[(0,81,4),(4,78,4),(8,74,8)]]
T=[[(0,83,4),(4,86,4),(8,91,8)],[(0,90,6),(6,88,2),(8,86,8)],[(0,88,4),(4,86,4),(8,83,8)],[(0,84,6),(6,83,2),(8,79,8)],[(0,83,4),(4,86,4),(8,91,8)],[(0,93,6),(6,91,2),(8,90,8)],[(0,91,8),(8,88,8)],[(0,86,8),(8,83,8)]]
def vers(b0,n,m=False):
    for i in range(n): b=b0+i; c=V[i%4]; g(b,c[0],'o.oxo.oxo.oxo.ox'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else PU); m and lm(s,b,M[i%4],twang,'tw',q,1.); i%4==3 and [s.add('bl',s.t(b,k),blech(c[1][2]+12,q*1.2)) for k in(8,11,14)]; i%8==0 and hit(s,s.t(b),'c',1.)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.xxx.xxx.xxx.xx'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else TH); lm(s,b,T[i%8],lead,'ld',q,1.); lm(s,b,T[i%8],lambda m,l,v:blech(m-12,l,v),'bl',q,.9); lm(s,b,T[i%8],lambda m,l,v:chor([m-24,m-12],l,v),'chor',q,.8); i%4==0 and hit(s,s.t(b),'c',1.)
for b in range(4): g(b,V[b][0],'x...x...x...x...' if b<2 else 'x.xxx.xxx.xxx.xx'); b>1 and bas(b,V[b][0]); beat(s,b,HT if b<3 else F1,.8)
vers(4,16,True); cho(20,16)
for i in range(12): b=36+i; c=B[i%8]; beat(s,b,HT if i<8 else (PU if i<11 else F1),.9); s.bs(s.t(b),c[0]-(12 if c[0]>42 else 0),s.bar*.95,1.,rr=b); lm(s,b,[[(0,72,4),(4,76,4),(8,81,8)],[(0,79,4),(4,76,4),(8,72,8)],[(0,71,4),(4,76,4),(8,79,8)],[(0,83,4),(4,79,4),(8,76,8)]][i%4],tromp,'bl',q,1.); i>7 and g(b,c[0],'x.x.x.x.x.x.x.x.')
vers(48,16,True); cho(64,24)
for b in range(88,90): b==88 and (hit(s,s.t(b),'c',1.),s.bs(s.t(b),28,s.bar*1.4,1.,rr=1),g(b,40,'x...............'),s.add('bl',s.t(b),blech(76,q*10)))
h=ir(1.3,6200,.02,4); d=drums(s,.5); b=bass(s,2.6); G=guitars(s,'gl','gr',22,.30); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.9+G+rev(w(N('tw',150),.012)*.26,h,.22)+rev(w(N('bl',180),.014)*.26,h,.22)+rev(w(N('ld',220),.014)*.15,h,.25)+rev(w(N('chor',110),.021)*.15,h,.3),'stadt_2.ogg',89.6*s.bar)
