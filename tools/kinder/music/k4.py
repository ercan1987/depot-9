from spiel import *
# „Gute Nacht, Halfpipe“ – Spieluhr-Walzer, der zum Punkrock wird, G-Dur, Sechsachtel, 100 BPM
s=Song(100,58); q=s.bar/16; g=rr_(s,q); G_,Em,C_,D_,Am,Bm,B7=(43,(59,62,67)),(40,(59,64,67)),(36,(60,64,67)),(38,(57,62,66)),(45,(57,60,64)),(47,(59,62,66)),(47,(57,63,66))
z3=16/12.   # zwölf Achteltriolen je Takt
V=[G_,Em,C_,D_,G_,B7,C_,D_]; C=[C_,D_,G_,Em,C_,D_,B7,Em]
M=[[(0,74,2),(2,79,1),(3,83,3),(6,81,2),(8,79,1),(9,78,3)],[(0,79,2),(2,76,1),(3,71,3),(6,76,6)],[(0,72,2),(2,76,1),(3,79,3),(6,84,2),(8,83,1),(9,81,3)],[(0,81,2),(2,78,1),(3,74,3),(6,81,6)],[(0,74,2),(2,79,1),(3,83,3),(6,86,2),(8,83,1),(9,79,3)],[(0,78,2),(2,75,1),(3,83,3),(6,81,6)],[(0,79,2),(2,81,1),(3,84,3),(6,88,2),(8,86,1),(9,84,3)],[(0,83,3),(3,81,3),(6,78,6)]]
T=[[(0,84,3),(3,83,3),(6,79,6)],[(0,81,3),(3,86,3),(6,90,6)],[(0,91,6),(6,86,3),(9,83,3)],[(0,79,3),(3,83,3),(6,88,6)],[(0,88,3),(3,84,3),(6,79,6)],[(0,81,3),(3,78,3),(6,86,6)],[(0,83,3),(3,87,3),(6,90,6)],[(0,88,11)]]
L3=lambda L:[(p*z3,m,l*z3) for p,m,l in L]
arp=lambda b,c,I,k,v=1.,o=12:[s.add(k,s.t(b,i*z3),I(c[1][(0,1,2,1,2,1)[i%6]]+o,q*z3,v*(1. if i%3==0 else .75))) for i in range(12)]
def bt(b,A,v=1.): [hit(s,s.t(b,i*z3),k,v*(1. if i%3==0 else .8)) for k,P in A.items() for i,x in enumerate(P) if x=='x']
bas=lambda b,r:[s.bs(s.t(b,i*z3),(r-12 if r>=43 else r)+(0,0,7,0,0,5)[i%6],q*z3*.9,1.,rr=b+i) for i in range(12)]
WA={'k':'x.....x.....','s':'...x.....x..','h':'x.xx.xx.xx.x'}; PU={'k':'x.xx.xx.xx.x','s':'...x.....x..','O':'x..x..x..x..'}; F1={'s':'x.xxxxx.xxxx','k':'x..x..x..x..'}
for b in range(8): lm(s,b,L3(M[b]),gspiel,'gs',q,1.); b>=2 and arp(b,V[b],gspiel,'sp',.6)
for i in range(8): b=8+i; c=V[i]; lm(s,b,L3(M[i]),gspiel,'gs',q,1.); lm(s,b,L3(M[i]),melod,'me',q,.8,-12); arp(b,c,tklav,'tk',.8); bas(b,c[0]); bt(b,WA if i<7 else F1,.85)
def cho(b0,n,fett=True):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x..x.x..x..x.x..'); bas(b,c[0]); bt(b,F1 if i==n-1 else PU); lm(s,b,L3(T[i%8]),lead,'ld',q,1.); lm(s,b,L3(T[i%8]),lambda m,l,v:chor([m-24,m-12],l,v),'chor',q,1.); arp(b,c,gspiel,'sp',.6,24); i%4==0 and hit(s,s.t(b),'c',1.)
def vers(b0,n):
    for i in range(n): b=b0+i; c=V[i%8]; g(b,c[0],'x.....x.....x...'); bas(b,c[0]); bt(b,F1 if i==n-1 else WA); lm(s,b,L3(M[i%8]),kazoo,'kz',q,1.,-12); lm(s,b,L3(M[i%8]),gspiel,'gs',q,.8); arp(b,c,tklav,'tk',.7); i%8==0 and hit(s,s.t(b),'c',1.)
cho(16,8); vers(24,8); cho(32,8)
for i in range(4): b=40+i; lm(s,b,L3(M[i]),gspiel,'gs',q,1.); arp(b,V[i],tklav,'tk',.7); i==3 and bt(b,F1,.8)
cho(44,8)
for i in range(3): b=52+i; lm(s,b,L3([[(0,79,2),(2,83,1),(3,86,3),(6,91,6)],[(0,79,3),(3,83,3),(6,86,6)],[(0,91,8)]][i]),gspiel,'gs',q,1.-.2*i); i==0 and (hit(s,s.t(b),'c',.9),s.bs(s.t(b),31,s.bar,1.,rr=1))
h=ir(1.7,6000,.02,4); d=drums(s,.5); b=bass(s,2.6); G=guitars(s,'gl','gr',22,.28); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.9+G+rev(w(N('gs',300),.012)*.27,h,.32)+rev(w(N('sp',300),.02)*.15,h,.35)+rev(w(N('me',200),.012)*.17,h,.25)+rev(w(N('tk',200),.018)*.14,h,.25)+rev(w(N('kz',200),.010)*.18,h,.2)+rev(w(N('ld',220),.014)*.20,h,.28)+rev(w(N('chor',110),.021)*.18,h,.3),'kinder_4.ogg',55*s.bar)
