from spiel import *
# „Kuddelmuddel“ – fröhlicher Skatepunk mit Glockenspiel und Kazoo, C-Dur, 184 BPM
s=Song(184,84); q=s.bar/16; g=rr_(s,q); C_,G_,Am,F_,Dm,Em,E7=(36,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69)),(38,(57,62,65)),(40,(59,64,67)),(40,(56,62,64))
V=[C_,G_,Am,F_,C_,G_,F_,G_]; C=[F_,G_,C_,Am,F_,G_,E7,Am]; B=[Dm,Dm,Am,Am,F_,F_,G_,G_]
PU={'k':'x.....x.x.....x.','s':'....x.......x...','h':'x.x.x.x.x.x.x.x.'}; TH={'k':'x.x.x.x.x.x.x.x.','s':'..x...x...x...x.','h':'x.x.x.x.x.x.x.x.'}; F1={'s':'x.x.xxx.xxxxxxxx','k':'x...x...x...x...'}; HT={'k':'x.......x.x.....','s':'........x.......','C':'x...x...x...x...'}
M=[[(0,72,2),(2,76,2),(4,79,4),(8,76,2),(10,79,2),(12,84,4)],[(0,83,2),(2,79,2),(4,74,4),(8,79,6)],[(0,72,2),(2,76,2),(4,81,4),(8,79,2),(10,76,2),(12,72,4)],[(0,77,2),(2,76,2),(4,77,2),(6,79,2),(8,81,8)],[(0,72,2),(2,76,2),(4,79,4),(8,76,2),(10,79,2),(12,88,4)],[(0,86,2),(2,83,2),(4,79,4),(8,74,4),(12,79,4)],[(0,81,2),(2,79,2),(4,77,2),(6,76,2),(8,77,4),(12,81,4)],[(0,79,8),(8,83,8)]]
T=[[(0,81,4),(4,77,4),(8,84,8)],[(0,83,6),(6,79,2),(8,86,8)],[(0,88,6),(6,86,2),(8,84,8)],[(0,81,8),(8,84,8)],[(0,81,4),(4,84,4),(8,89,8)],[(0,88,4),(4,86,4),(8,83,8)],[(0,80,4),(4,83,4),(8,88,8)],[(0,84,14)]]
bas=lambda b,r:[s.bs(s.t(b,i*2),(r-12 if r>=43 else r)+(0,0,0,0,0,0,7,5)[i],q*1.8,1.,rr=b+i) for i in range(8)]
pk=lambda b,c,v=1.,o=12:[s.add('tk',s.t(b,i*2),tklav(c[1][(0,1,2,1,2,1,0,1)[i]]+o,q*1.8,v)) for i in range(8)]
for b in range(4): lm(s,b,M[b],gspiel,'gs',q,1.); pk(b,V[b],.8); b==3 and beat(s,b,F1,.8)
def vers(b0,n,ki=False):
    for i in range(n): b=b0+i; c=V[i%8]; g(b,c[0],'o.oxo.oxo.oxo.ox' if not ki else 'x.xxx.xxx.xxx.xx'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else PU); lm(s,b,M[i%8],gspiel,'gs',q,1.); ki and lm(s,b,M[i%8],kazoo,'kz',q,.9,-12); i%8==0 and hit(s,s.t(b),'c',1.)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.xxx.xxx.xxx.xx'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else TH); lm(s,b,T[i%8],lead,'ld',q,1.); lm(s,b,T[i%8],kazoo,'kz',q,1.,-12); lm(s,b,T[i%8],lambda m,l,v:chor([m-24,m-12],l,v),'chor',q,.8); pk(b,c,.7,24); i%4==0 and hit(s,s.t(b),'c',1.)
vers(4,16); cho(20,16)
for i in range(12):
    b=36+i; c=B[i%8]; beat(s,b,HT if i<8 else (PU if i<11 else F1),.9); lm(s,b,[[(0,77,4),(4,74,4),(8,69,8)],[(0,74,2),(2,77,2),(4,81,8)],[(0,76,4),(4,72,4),(8,69,8)],[(0,72,2),(2,76,2),(4,81,8)]][i%4],xylo,'xy',q,1.); pk(b,c,.9); s.bs(s.t(b),c[0]-(12 if c[0]>=43 else 0),s.bar*.9,.9,rr=b); i%4==3 and s.add('qu',s.t(b,12),quietsch_i(79,.2)); i>=8 and g(b,c[0],'x...x...x...x...')
vers(48,16,True); cho(64,16)
for b in range(80,82): b==80 and (hit(s,s.t(b),'c',1.),s.bs(s.t(b),24,s.bar*1.4,1.,rr=1),g(b,36,'x...............'),[s.add('gs',s.t(b,i),gspiel(m,1.5)) for i,m in enumerate((72,76,79,84,88,91,96))],s.add('qu',s.t(b,14),quietsch_i(84,.2)))
h=ir(1.3,6200,.02,4); d=drums(s,.5); b=bass(s,2.6); G=guitars(s,'gl','gr',22,.28); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.9+G+rev(w(N('gs',300),.012)*.26,h,.25)+rev(w(N('tk',200),.018)*.15,h,.2)+rev(w(N('kz',200),.010)*.20,h,.18)+rev(w(N('ld',220),.014)*.17,h,.25)+rev(w(N('chor',110),.021)*.14,h,.3)+rev(w(N('xy',150),.014)*.26,h,.3)+rev(w(N('qu',200),.01)*.16,h,.25),'kinder_1.ogg',81.6*s.bar)
