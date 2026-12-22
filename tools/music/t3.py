from daw import *
# „Schichtbeginn“ – Boom-Bap mit Gitarre, d-Moll, 93 BPM
s=Song(93,40,3.); sw=.36
prog=[(38,[53,57,60,64]),(43,[53,58,62,65]),(46,[53,58,62,65]),(45,[52,55,61,64])]   # Dm7 Gm7 Bbmaj A7
K1={'k':'x..o..x...x.....','s':'....x.......x..-','h':'x-x-x-xox-x-x-xo'}; K2={'k':'x..x..x...x..o..','s':'....x..-....x...','h':'x-x-xox-x-x-xoo.'}; FI={'k':'x..x..x.........','s':'....x..x.xx.xxxx','h':'x-x-x-x-........'}
def sub(t,m,d,v): n=int(d*SR); tt=np.arange(n)/SR; f=440*2**((m-69)/12); x=np.tanh(1.6*np.sin(2*np.pi*f*tt+1.2*np.exp(-tt*30)))*np.minimum(tt/.004,1)*np.minimum((d-tt)/.05,1); s.add('sub',t,x,v)
BL=[[(0,0,3),(3,0,1),(6,7,2),(10,0,3),(14,3,2)],[(0,0,3),(3,0,1),(6,7,2),(10,10,2),(13,7,3)],[(0,0,3),(4,4,2),(6,7,2),(10,0,3),(14,-1,2)],[(0,0,4),(6,4,2),(8,7,3),(12,4,2),(14,2,2)]]
def scratch(t,d,up,v):
    n=int(d*SR); tt=np.linspace(0,1,n); f=(300+2600*(tt if up else 1-tt)**1.3); ph=2*np.pi*np.cumsum(f)/SR; x=np.sin(ph)*.4+S.sawtooth(ph*.5)*.5; nz=rng.normal(0,1,n); x=x*.6+S.sosfilt(sos(2,[900,5200],'band'),nz)*.9; s.add('scr',t,x*np.sin(np.pi*tt)**.5,v)
CR=lambda b,pat:[scratch(s.t(b,st),ln*s.bar/16,u,1.) for st,ln,u in pat]
LICK=[[(0,74,3),(3,77,1),(4,76,2),(6,74,2),(8,72,3),(11,69,5)],[(2,70,2),(4,72,2),(6,74,4),(10,77,2),(12,74,4)],[(0,74,3),(3,77,1),(4,81,3),(7,79,1),(8,77,2),(10,74,6)],[(0,73,2),(2,76,2),(4,79,4),(8,76,2),(10,73,2),(12,69,4)]]
for b in range(40):
    r,ch=prog[b%4]; sec=b//8; 
    if b>=2: beat(s,b,FI if b%8==7 else (K1 if b%2==0 else K2),1.,sw)
    if b%8==0 and b>1: hit(s,s.t(b),'c',.8)
    if b>=4 or b>=2:
        for st,iv,ln in BL[b%4]: m=r-12+iv; tt=s.t(b,st)+(sw*s.bar/16 if st%2 else 0); sub(tt,m if m>=26 else m+12,ln*s.bar/16*.95,1.); s.bs(tt,max(m,28),ln*s.bar/16*.9,.8,rr=st)
    for st in((2,10) if sec!=2 else (2,5,10,13)): # Gitarren-Chops
        for k in('cl','cr'): s.gt(k,s.t(b,st)+(k=='cr')*.011,ch,.20 if st%4==2 else .12,.9,rr=b+st,strum=.011)
    if sec in(1,3) or b>=36:
        for i,(st,m,ln) in enumerate(LICK[b%4]): s.gt('ld',s.t(b,st)+(sw*s.bar/16 if st%2 else 0),[m],ln*s.bar/16*.98,.9,rr=i)
    if sec==2 or sec==4:
        for k,det in(('gl',-4),('gr',5)):
            for st,ln in((0,5),(6,3),(10,5)): q=r if r>=37 else r+12; s.gt(k,s.t(b,st)+(sw*s.bar/16 if st%2 else 0),[q,q+7,q+12],ln*s.bar/16,.9,rr=b+st,det=det)
    if b%4==3: CR(b,[(8,1,1),(9,1,0),(10,1.5,1),(12,.7,0),(13,.7,1),(14,2,0)] if b%8==7 else [(12,1,1),(13,1,0),(14,1.8,1)])
    elif b in(0,1): CR(b,[(0,1.4,1),(2,1.4,0),(4,.8,1),(5,.8,0),(6,2,1),(10,1,0),(11,1,1),(12,3,0)])
nm=lambda x:x/np.percentile(np.abs(x[np.abs(x)>1e-4]),99.7); d=drums(s,.28,1.3); d=hp(np.tanh(d*1.5)/1.35,48); sb=lp(s.tr['sub'],420); b=bass(s,2.6)*.62+np.stack([sb,sb],1)*.13
c=np.stack([nm(lp(cleanamp(s.tr['cl']),3600)),nm(lp(cleanamp(s.tr['cr']),3600))],1)*.24; tt=np.arange(s.n)/SR; c*=(1+.22*np.stack([np.sin(2*np.pi*3.1*tt),-np.sin(2*np.pi*3.1*tt)],1)); c=rev(c,ir(.9,4200,.015,7),.2)
l=nm(crunch(s.tr['ld'],5))*.20; l=rev(l,ir(1.3,4200,.04,5),.30); k=int(s.b*.75*SR); e=np.zeros_like(l); e[k:]=l[:-k,::-1]*.35; e[2*k:]+=l[:-2*k]*.16; g=guitars(s,'gl','gr',22,.26); sc=nm(s.tr['scr'])*.17; sc=np.stack([sc*.8,sc*1.1],1)
cr=rng.normal(0,1,s.n)*(rng.random(s.n)<.00035)*3; cr=hp(lp(cr,7000),900)*.10+hp(lp(rng.normal(0,1,s.n),5000),600)*.0016
master(d*1.05+b+c+l+e+g+sc+np.stack([cr,np.roll(cr,300)],1),'/home/claude/work/music/m3.ogg',40*s.bar,-12)
