from luft import *
# „Startbahn West“ – Lounge-Bossa im Wartebereich, dann Schubhebel nach vorn: Hardrock, d-Moll, 138 BPM
s=Song(138,64); q=s.bar/16; g=rr_(s,q); Dm,Gm,C7,F7,Bb,A7,Em=((38,(65,69,72)),(43,(65,70,74)),(36,(64,70,74)),(41,(64,69,72)),(46,(65,69,74)),(45,(61,67,70)),(40,(62,67,70)))
L=[Dm,Gm,C7,F7,Bb,Em,A7,A7]
def bossa(b,c,v=1.):
    [s.add('nyl',s.t(b,i),nylon(m,q*2.4,v*(1. if i in(0,6) else .8))) for i in((0,3,6,10,12) if b%2==0 else (2,6,8,11,14)) for m in c[1]]; r=c[0]-12 if c[0]>=42 else c[0]; [s.bs(s.t(b,i),r+o,q*l,.8,rr=b+i,st=False) for i,o,l in((0,0,6),(6,7,2),(8,7,6),(14,0,2))]
BO={'x':'x..x..x...x..x..','h':'x.o.x.o.x.o.x.o.','k':'x..xx..xx..xx..x'}; 
M=[[(0,69,6),(6,72,2),(8,77,8)],[(0,76,4),(4,74,4),(8,70,8)],[(0,67,6),(6,70,2),(8,76,8)],[(0,74,4),(4,72,4),(8,69,8)],[(0,65,4),(4,69,4),(8,74,6),(14,77,2)],[(0,76,6),(6,74,2),(8,70,8)],[(0,69,4),(4,73,4),(8,76,8)],[(0,79,6),(6,76,2),(8,73,8)]]
RI=['x..x.ox..x.xo.oo','x..x.ox..xxx.x..']; RR=[(38,38),(38,41),(36,36),(43,41)]
HR={'k':'x..x..x..x.x....','s':'....x.......x...','O':'x...x...x...x...'}; H2={'k':'x.x...x.x.x.....','s':'....x.......x..x','r':'x...x...x...x...'}; FI={'s':'x.xxx.xxxxxxxxxx','k':'x...x...x...x...'}; ST={'k':'x...x...x...x...','T':'x...x...x...x...','t':'..x...x...x...x.'}
C=[Dm,Bb,F7,C7,Dm,Bb,Gm,A7]; T=[[(0,81,6),(6,77,2),(8,74,8)],[(0,77,4),(4,79,4),(8,81,8)],[(0,84,6),(6,81,2),(8,77,8)],[(0,79,8),(8,76,8)],[(0,81,6),(6,86,2),(8,84,8)],[(0,82,4),(4,81,4),(8,77,8)],[(0,79,4),(4,82,4),(8,86,8)],[(0,85,8),(8,81,8)]]
for b in range(12): c=L[b%8]; bossa(b,c); beat(s,b,BO,.75); b>=4 and lm(s,b,M[(b-4)%8],floete,'fl',q,1.); b%4==0 and s.add('pd',s.t(b),pad(c[1],s.bar,.5,1500),1.,True)
for b in range(12,16):   # Triebwerke laufen hoch
    beat(s,b,ST if b<15 else FI,.7+.1*(b-12)); g(b,38,'oooooooooooooooo' if b<15 else 'x.x.x.x.xxxxxxxx',v=.7+.1*(b-12)); [s.bs(s.t(b,i*2),38,q*1.8,.9,rr=b+i) for i in range(8)]; n=int(s.bar*SR); s.add('rau',s.t(b),S.sosfilt(sos(2,[300+500*(b-12),1500+1500*(b-12)],'band'),rng.normal(0,1,n))*np.linspace(.2+.2*(b-12),.4+.2*(b-12),n))
def rif(b,i,lead_=None):
    r=RR[i%4]; g(b,r[0],RI[i%2]); [s.bs(s.t(b,k),r[0],q*l,1.,rr=b+k) for k,l in((0,3),(3,3),(6,3),(9,2),(11,4))]
for b in range(16,32): i=b-16; rif(b,i); beat(s,b,FI if b%8==7 else (HR if b<24 else H2)); b%8==0 and hit(s,s.t(b),'c',1.); b>=24 and [s.add('ld',s.t(b,k),lead(m,l*q*.9,.9)) for k,m,l in [[(0,74,3),(3,77,3),(6,81,8)],[(0,79,3),(3,77,3),(6,74,8)],[(0,72,3),(3,76,3),(6,79,8)],[(0,82,3),(3,81,3),(6,77,4),(12,76,4)]][i%4]]
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.xxx.x.x.x.x.xx'); [s.bs(s.t(b,k*2),c[0]-12 if c[0]>=42 else c[0],q*1.8,1.,rr=b+k) for k in range(8)]; beat(s,b,FI if i==n-1 else HR); lm(s,b,T[i%8],lead,'ld',q,1.); lm(s,b,T[i%8],lambda m,l,v:chor([m-12,m],l,v),'chor',q,.7); i%2==0 and hit(s,s.t(b),'c',1.)
cho(32,8)
for b in range(40,48): c=L[b%8]; bossa(b,c); beat(s,b,BO if b<47 else ST,.75); lm(s,b,M[b%8],floete,'fl',q,.9); lm(s,b,M[b%8],lambda m,l,v:nylon(m-12,l,v),'nyl',q,.9)
for b in range(48,56): rif(b,b-48); beat(s,b,FI if b==55 else H2); b%8==0 and hit(s,s.t(b),'c',1.); lm(s,b,M[b%8],floete,'fl',q,.8,12)
cho(56,8)
h=ir(1.2,6500,.015,4); d=drums(s,.55); b=bass(s,2.6); G=guitars(s,'gl','gr',34,.42); z=s.tr
master(d+b*.95+G+rev(w(nz_(z['nyl']))*.30,h,.18)+rev(w(nz_(z['fl']),.015)*.24,h,.32)+z['pd']/np.abs(z['pd']).max()*.10+w(nz_(z['rau']))*.12+delay(rev(w(nz_(hp(z['ld'],250)),.014)*.20,h,.2),q*3,.3,3,.25)+rev(w(nz_(hp(z['chor'],150)),.02)*.20,h,.3),'flug_4.ogg',64*s.bar)
