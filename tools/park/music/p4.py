from organ import *
# „Letzte Runde“ – Boom-Bap mit Leierkasten, g-Moll, 88 BPM
s=Song(88,36,3.); sw=.34; st=s.bar/16
PR=[(43,(62,67,70)),(39,(63,67,70)),(48,(60,63,67)),(38,(60,66,69))]
L1=[[(0,74,3),(3,75,1),(4,74,2),(6,70,2),(8,67,4),(12,70,2),(14,74,2)],[(0,75,3),(3,77,1),(4,75,2),(6,70,2),(8,67,6),(14,70,2)],[(0,72,3),(3,74,1),(4,75,2),(6,72,2),(8,67,4),(12,72,4)],[(0,74,2),(2,72,2),(4,69,2),(6,66,2),(8,62,6),(14,66,2)]]
K1={'k':'x..o..x...x.....','s':'....x.......x..-','h':'x-x-x-xox-x-x-xo'}; K2={'k':'x.x...x..x...o..','s':'....x..-....x...','h':'x-x-xox-x-x-xoo.'}; FI={'k':'x..x..x.........','s':'....x..x.xx.xxxx','h':'x-x-x-x-........'}
def sub(t,m,d,v): n=int(d*SR); tt=np.arange(n)/SR; f=440*2**((m-69)/12); s.add('sub',t,np.tanh(1.7*np.sin(2*np.pi*f*tt+1.2*np.exp(-tt*30)))*np.minimum(tt/.004,1)*np.minimum((d-tt)/.05,1),v)
def scratch(t,d,up,v): n=int(d*SR); tt=np.linspace(0,1,n); f=(300+2600*(tt if up else 1-tt)**1.3); ph=2*np.pi*np.cumsum(f)/SR; x=np.sin(ph)*.4+S.sawtooth(ph*.5)*.5; x=x*.6+S.sosfilt(sos(2,[900,5200],'band'),rng.normal(0,1,n))*.9; s.add('scr',t,x*np.sin(np.pi*tt)**.5,v)
BL=[(0,0,3),(3,0,1),(6,7,2),(10,0,3),(14,10,2)]
for b in range(36):
    r,ch=PR[b%4]; sec=b//4; full=sec not in(0,6)
    for i,m,l in L1[b%4]:
        if sec!=5 and sec!=7: s.add('org',s.t(b,i)+(sw*st if i%2 else 0),org(m,l*st*.85,'p'),.7); s.add('org',s.t(b,i)+(sw*st if i%2 else 0),org(m+12,l*st*.6,'f'),.28)
    for i in(4,12): [s.add('org',s.t(b,i),org(m,st*1.2,'f'),.45) for m in ch]; 
    s.add('org',s.t(b,0),org(r,st*2.5,'r'),.35)
    if full: beat(s,b,FI if b%8==7 else (K1 if b%2==0 else K2),1.,sw)
    if b%8==0 and b: hit(s,s.t(b),'c',.8)
    if b>=2:
        for i,iv,l in BL: m=r-12+iv; m=m if m>=26 else m+12; tt=s.t(b,i)+(sw*st if i%2 else 0); full and sub(tt,m,l*st*.95,1.); s.bs(tt,max(m,28),l*st*.9,.8 if full else .5,rr=i)
    if full:
        for i in(2,10): [s.gt(k,s.t(b,i)+(k=='cr')*.011,[c+(12 if c<62 else 0) for c in ch],.18,.8,rr=b+i,strum=.010) for k in('cl','cr')]
    if sec in(5,7,8): [s.gt(k,s.t(b,i),[r if r<46 else r-12,(r if r<46 else r-12)+7],l*st,.9,rr=b+i,det=d) for k,d in(('gl',-4),('gr',5)) for i,l in((0,5),(6,3),(10,5))]
    if sec in(5,7):
        for i,m,l in L1[b%4]: s.gt('ld',s.t(b,i)+(sw*st if i%2 else 0),[m],l*st*.98,.9,rr=i)
    if b%4==3: [scratch(s.t(b,i),l*st,u,1.) for i,l,u in((8,1,1),(9,1,0),(10,1.5,1),(12,.7,0),(13,.7,1),(14,2,0))]
    elif b in(0,1): [scratch(s.t(b,i),l*st,u,.8) for i,l,u in((4,1.4,1),(6,2,0),(12,1,1),(13,2,0))]
d=drums(s,.28,1.3); d=hp(np.tanh(d*1.5)/1.35,48); sb=lp(s.tr['sub'],420); b=bass(s,2.6)*.55+np.stack([sb,sb],1)*.13; tt=np.arange(s.n)/SR
o=nm(s.tr['org']); w=np.arange(s.n)+38*np.sin(2*np.pi*.62*tt)+7*np.sin(2*np.pi*5.1*tt); o=np.interp(w,np.arange(s.n),o); o=lp(hp(np.tanh(o*1.4)/1.3,260),5200); o=rev(o*.27,ir(.7,4200,.015,7),.22)   # leiernde alte Platte
c=np.stack([nm(lp(cleanamp(s.tr['cl']),3600)),nm(lp(cleanamp(s.tr['cr']),3600))],1)*.17; l=rev(nm(crunch(s.tr['ld'],5))*.20,ir(1.3,4200,.04,5),.30); g=guitars(s,'gl','gr',22,.26); sc=nm(s.tr['scr'])*.15; sc=np.stack([sc*.8,sc*1.1],1); cr=rng.normal(0,1,s.n)*(rng.random(s.n)<.00045)*3; cr=hp(lp(cr,7000),900)*.10+hp(lp(rng.normal(0,1,s.n),5000),600)*.0016
master(d*1.05+b+o+c+l+g+sc+np.stack([cr,np.roll(cr,300)],1),'park_4.ogg',36*s.bar,-12)
