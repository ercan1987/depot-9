from film import *
# „Quakor!“ – Monster-Metalpunk mit Männerchor und schwerem Halbtakt, d-Moll phrygisch, 186 BPM
s=Song(186,80); q=s.bar/16; g=rr_(s,q); D_,Es,F_,C_,Bb,G_,A_=(38,(62,65,69)),(39,(63,67,70)),(41,(65,69,72)),(36,(64,67,72)),(46,(65,70,74)),(43,(62,67,70)),(45,(64,69,73))
TH={'k':'x.x.x.x.x.x.x.x.','s':'..x...x...x...x.','h':'x.x.x.x.x.x.x.x.'}; PC={'k':'x.....x.x.x...x.','s':'....x.......x...','O':'x...x...x...x...'}; HT={'k':'x.....x...x.....','s':'........x.......','C':'x...x...x...x...'}; F1={'s':'x.x.xxx.xxxxxxxx','k':'x...x...x...x...'}; TO={'T':'x...x...x...x.xx','k':'x...x...x...x...'}
R1=[[(0,38),(1,38),(2,38),(3,41),(4,38),(5,38),(6,39),(8,38),(9,38),(10,38),(11,44),(12,43),(14,41)],[(0,38),(1,38),(2,38),(3,41),(4,38),(5,38),(6,39),(8,46),(10,45),(12,43),(14,39)]]
def rif(b,v=1.):
    L=R1[b%2]
    for j,(i,r) in enumerate(L):
        e=L[j+1][0] if j+1<len(L) else 16
        for k,d in(('gl',-5),('gr',5)): s.gt(k,s.t(b,i),[r,r+7] if e-i>1 or r!=38 else [r],(e-i)*q*.92,v,pm=r==38,rr=b+i,det=d)
        s.bs(s.t(b,i),r,(e-i)*q*.9,1.,rr=b+i)
bas=lambda b,r:[s.bs(s.t(b,i*2),r-12 if r>=42 else r,q*1.9,1. if i%2==0 else .85,rr=b+i) for i in range(8)]
C=[Bb,F_,C_,D_,Bb,F_,G_,A_]; T=[[(0,77,6),(6,74,2),(8,70,8)],[(0,72,6),(6,77,2),(8,81,8)],[(0,79,6),(6,76,2),(8,72,8)],[(0,74,16)],[(0,77,4),(4,82,4),(8,86,8)],[(0,84,6),(6,81,2),(8,77,8)],[(0,79,4),(4,82,4),(8,79,8)],[(0,81,8),(8,85,8)]]
ho=lambda b,L,v=1.:[s.add('chor',s.t(b,i),chor([38+12,50+7,62],l*q,v)) for i,l in L]
for b in range(8): b<4 and (s.gt('gl',s.t(b),[26,33,38],s.bar*.95,1.,rr=b,det=-5),s.gt('gr',s.t(b),[26,33,38],s.bar*.95,1.,rr=b,det=5),s.bs(s.t(b),26,s.bar*.95,1.,rr=b)); b>=4 and rif(b); beat(s,b,TO if b<7 else F1); ho(b,[(0,6),(8,3)] if b<4 else [(0,3)]); s.add('th',s.t(b),theremin([[(0,74,4),(4,75,4),(8,74,8)],[(0,77,4),(4,75,4),(8,68,8)]][b%2],q,.9)); b%4==0 and hit(s,s.t(b),'c',1.)
for b in range(8,24): rif(b); beat(s,b,F1 if b in(15,23) else TH); b>=16 and ho(b,[(0,2),(4,2)] if b%2==0 else [(8,3)],.8); b%8==0 and hit(s,s.t(b),'c',1.)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.xxx.x.x.xxx.x.'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else PC); lm(s,b,T[i%8],lambda m,l,v:chor([m-12,m],l,v),'ch2',q,1.); lm(s,b,T[i%8],blech,'br',q,.9); i%2==0 and hit(s,s.t(b),'c',1.)
cho(24,16)
for b in range(40,56):   # Quakor stampft durch die Stadt
    r=[38,38,39,36][(b//2)%4]; g(b,r-0,'x.....x...xo.ooo' if b%2==0 else 'x.....x..xx.x.x.'); [s.bs(s.t(b,i),r-12 if r>37 else r,q*l,1.,rr=b+i) for i,l in((0,5),(6,4),(10,5))]; beat(s,b,HT if b%8<7 else F1); ho(b,[(0,5)] if b%2==0 else [(8,2),(12,2)],1.); b>=48 and s.add('th',s.t(b),theremin([[(0,86,8),(8,87,8)],[(0,86,4),(4,84,4),(8,82,8)],[(0,81,8),(8,82,8)],[(0,79,8),(8,74,8)]][b%4],q,1.)); b%4==0 and hit(s,s.t(b),'c',1.)
for b in range(56,64): rif(b); beat(s,b,F1 if b==63 else TH); lm(s,b,T[b%8],lead,'ld',q,.9); b%8==0 and hit(s,s.t(b),'c',1.)
cho(64,16)
h=ir(1.5,5600,.018,4); d=drums(s,.5,1.1); b=bass(s,3.4); G=guitars(s,'gl','gr',36,.44); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.95+G+rev(w(N('chor',90),.021)*.27,h,.3)+rev(w(N('ch2',140),.021)*.20,h,.3)+rev(w(N('br',150),.012)*.15,h,.22)+delay(rev(w(N('th'),.018)*.15,h,.4),q*3,.35,3,.25)+delay(rev(w(N('ld',250),.014)*.18,h,.2),q*3,.3,3,.25),'studio_3.ogg',80*s.bar)
