from klang import *
# „Lichtermeile“ – nächtlicher Synth-Funk mit Bläsersatz, c-Moll, 116 BPM
s=Song(116,64); q=s.bar/16; g=rr_(s,q); Cm,Ab,Bb,Gm,Fm,Eb,G7=(36,(60,63,67,70)),(44,(60,63,68,72)),(46,(58,62,65,70)),(43,(58,62,67,70)),(41,(56,60,63,68)),(39,(58,63,67,70)),(43,(59,62,65,71))
V=[Cm,Cm,Ab,Bb]; C=[Ab,Bb,Cm,Eb,Fm,Gm,Ab,G7]
FU={'k':'x...x...x...x...','s':'....x.......x...','h':'..x...x...x...x.'}; FV={'k':'x...x..xx...x...','s':'....x.......x..x','h':'x.xxx.xxx.xxx.xx'}; F1={'s':'..x.x..xx.xxxxxx','k':'x...x...x...x...'}
bas=lambda b,r:[s.bs(s.t(b,p),(r-12 if r>=43 else r)+k,q*l,1.05,rr=b+p) for p,k,l in((0,0,1.2),(2,12,.7),(3,0,.7),(6,0,.9),(7,12,.7),(8,0,1.),(10,10,.8),(11,12,.8),(13,7,.8),(14,10,1.2))]
M=[[(0,72,2),(3,75,1),(4,79,3),(8,77,1),(9,75,1),(10,72,4)],[(4,70,1),(5,72,1),(6,75,2),(10,72,4)],[(0,80,2),(3,79,1),(4,75,3),(8,77,1),(9,75,1),(10,72,4)],[(4,74,1),(5,77,1),(6,82,2),(10,80,2),(13,77,2)]]
T=[[(0,84,6),(6,82,2),(8,80,8)],[(0,82,6),(6,80,2),(8,77,8)],[(0,79,4),(4,84,4),(8,87,8)],[(0,86,4),(4,82,4),(8,79,8)],[(0,80,4),(4,84,4),(8,87,8)],[(0,86,4),(4,82,4),(8,79,8)],[(0,84,8),(8,80,8)],[(0,83,8),(8,86,8)]]
st=lambda b,c:[s.add('bl',s.t(b,i),blech(c[1][3],q*l)) for i,l in((0,1.),(3,.8),(11,.8),(14,1.4))]; pad=lambda b,c:s.add('pa',s.t(b),flae(c[1],s.bar,1.)); ch=lambda b,c:[s.add('rh',s.t(b,i),akk(rhodes)(c[1],q*.8,.9)) for i in(2,5,10,13)]
arp_=lambda b,c:[s.add('ar',s.t(b,i),arp(c[1][(0,2,1,3)[i%4]]+12,q*.9,.8)) for i in range(16)]
for b in range(8): arp_(b,V[b%4]); pad(b,V[b%4]); b>3 and bas(b,V[b%4][0]); b>3 and beat(s,b,FU if b<7 else F1,.8)
def vers(b0,n,ins=twang):
    for i in range(n): b=b0+i; c=V[i%4]; bas(b,c[0]); ch(b,c); beat(s,b,F1 if i%8==7 else (FU,FV)[i%2]); lm(s,b,M[i%4],ins,'tw',q,1.); i>=8 and st(b,c); pad(b,c); i%8==0 and hit(s,s.t(b),'c',.8)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; bas(b,c[0]); arp_(b,c); pad(b,c); beat(s,b,F1 if i%8==7 else FV); lm(s,b,T[i%8],lead,'ld',q,1.); lm(s,b,T[i%8],lambda m,l,v:blech(m-12,l,v),'bl',q,.7); i%4==0 and hit(s,s.t(b),'c',.9)
vers(8,16); cho(24,8)
for i in range(8): b=32+i; c=V[i%4]; pad(b,c); arp_(b,c); bas(b,c[0]); beat(s,b,FU if i<7 else F1,.7); lm(s,b,[[(0,75,6),(8,79,6)],[(0,77,3),(4,75,3),(8,72,7)],[(0,80,6),(8,84,6)],[(0,82,4),(6,79,2),(8,77,8)]][i%4],sax,'sx',q,1.)
vers(40,8,sax); cho(48,14)
for b in range(62,64): b==62 and (hit(s,s.t(b),'c',1.),s.bs(s.t(b),24,s.bar*1.2,1.,rr=1),pad(b,Cm),s.add('bl',s.t(b),blech(75,q*2)))
h=ir(1.7,6500,.02,4); d=drums(s,.55); b=bass(s,2.2); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*1.1+rev(w(N('pa',160),.02)*.16,h,.3)+delay(rev(w(N('ar',300),.018)*.13,h,.25),q*3,.35,4,.3)+rev(w(N('rh',150),.016)*.20,h,.18)+rev(w(N('tw',180),.012)*.20,h,.25)+rev(w(N('bl',200),.014)*.22,h,.25)+rev(w(N('ld',220),.014)*.20,h,.25)+(rev(w(N('sx',200),.012)*.24,h,.3) if 'sx' in z else 0),'stadt_3.ogg',63.6*s.bar)
