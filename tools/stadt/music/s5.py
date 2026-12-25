from klang import *
# „Letzter Bus“ – müde Nachtfahrt: Kontrabass, E-Piano, Besen und Saxofon, F-Dur/d-Moll, 76 BPM
s=Song(76,40); q=s.bar/16; Dm=(38,(53,57,60,64)); G7=(43,(53,57,59,64)); Cj=(36,(52,55,59,62)); Fj=(41,(52,55,57,60)); Bb=(46,(50,53,57,60)); A7=(45,(49,55,58,64)); Gm=(43,(50,53,58,62)); C7=(36,(52,58,62,64))
V=[Dm,G7,Cj,Fj,Bb,A7,Dm,Dm]; C=[Gm,C7,Fj,Bb,Gm,A7,Dm,A7]
BE={'k':'x.....x.........','s':'....x.......x...','h':'x..xx..xx..xx..x'}; F1={'k':'x.....x...x.....','s':'....x.....xxx.x.','h':'x..xx..xx..x....'}
def bas(b,r,n):
    for p,k in((0,0),(4,7),(8,12),(12,None)): m=(r-12 if r>=43 else r)+k if k is not None else (n-12 if n>=43 else n)+(1 if b%2 else -1); s.bs(s.t(b,p),m,q*3.7,1.05,rr=b+p)
def ep(b,c,v=1.): s.add('rh',s.t(b),akk(rhodes)(c[1],q*7,v)); s.add('rh',s.t(b,8+.7),akk(rhodes)(c[1],q*3,v*.6)); b%2 and s.add('rh',s.t(b,13.3),rhodes(c[1][3]+12,q*2.5,v*.8))
M=[[(2,69,3),(5.3,72,2),(8,76,7)],[(1,74,2),(3.3,71,2),(6,67,7)],[(2,67,2),(4,71,2),(6,74,3),(9.3,76,6)],[(1,72,4),(6,69,8)],[(2,70,2),(4,74,2),(6,77,4),(11,76,3)],[(0,73,4),(5.3,70,2),(8,69,3),(12,67,3)],[(0,69,4),(5.3,65,2),(8,62,8)],[(4,65,2),(6,69,2),(8,72,3),(12,74,4)]]
T=[[(0,74,6),(7.3,77,2),(10,79,5)],[(0,76,6),(7.3,74,2),(10,70,5)],[(0,69,3),(4,72,3),(8,76,8)],[(0,74,8),(9.3,72,2),(12,70,4)],[(0,70,6),(7.3,74,2),(10,77,5)],[(0,76,4),(5.3,73,3),(9.3,69,6)],[(0,69,10)],[(8,69,2),(10,73,2),(12,76,4)]]
for b in range(4): ep(b,V[b]); b>1 and bas(b,V[b][0],V[b+1][0])
def teil(b0,n,P,mel,ins,k='tr',v=1.):
    for i in range(n): b=b0+i; ep(b,P[i%8]); bas(b,P[i%8][0],P[(i+1)%8][0]); beat(s,b,F1 if i==n-1 else BE,.55); lm(s,b,mel[i%8],ins,k,q,v)
teil(4,8,V,M,sax); teil(12,8,C,T,sax); teil(20,8,V,M,lambda m,d,v:rhodes(m+12,d,v)); teil(28,8,C,T,tromp)
ep(36,Dm); bas(36,38,43); ep(37,G7,.8); ep(38,Fj,.7); s.add('tr',s.t(38,2),sax(69,q*10,.7))
h=ir(2.0,4600,.025,4); d=drums(s,.40); b=bass(s,1.6); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k]); kn=knistern(len(d)/SR+1,3)[:len(d)]
master(d*.75+b*1.15+rev(w(N('rh',100),.018)*.36,h,.24)+delay(rev(w(N('tr',200),.012)*.27,h,.34),q*4,.28,3,.2)+w(kn,.01)*.04,'stadt_5.ogg',39.6*s.bar)
