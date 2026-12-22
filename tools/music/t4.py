from daw import *
# „Eisenzeit“ – Groove-Riff, tiefer gestimmt (Cis), 112 BPM
s=Song(112,44); R=37
p5=lambda r:[r,r+7,r+12]
def rif(b,ev,rr=0,k2=True):
    """ev: (Schritt, Halbtöne ab R, Länge, abgedämpft)"""
    for k,det in(('gl',-4),('gr',5)):
        for i,(st,n,ln,pm) in enumerate(ev): s.gt(k,s.t(b,st),p5(R+n) if not pm else [R+n,R+n+7],ln*s.bar/16*.98,1.,pm=pm,rr=rr+i+(k=='gr')*2,det=det)
    for i,(st,n,ln,pm) in enumerate(ev): s.bs(s.t(b,st),max(R+n-12,25),ln*s.bar/16*(.9 if not pm else .7),1.,rr=rr+i)
Ra=[[(0,0,1,1),(1,0,1,1),(3,0,2,0),(6,0,1,1),(7,3,2,0),(10,0,1,1),(11,0,1,1),(12,5,2,0),(14,3,2,0)],[(0,0,1,1),(1,0,1,1),(3,0,2,0),(6,0,1,1),(7,3,2,0),(10,6,2,0),(12,5,2,0),(14,3,2,0)]]
Rb=[[(0,0,1,1),(2,0,1,1),(3,0,1,1),(4,0,3,0),(8,0,1,1),(10,0,1,1),(11,0,1,1),(12,1,3,0)],[(0,0,1,1),(2,0,1,1),(3,0,1,1),(4,0,3,0),(8,3,2,0),(10,1,2,0),(12,0,4,0)]]
Rc=[[(0,8,8,0),(8,8,6,0),(14,10,2,0)],[(0,3,8,0),(8,3,6,0),(14,5,2,0)],[(0,10,8,0),(8,10,8,0)],[(0,0,6,0),(6,0,2,0),(8,12,4,0),(12,10,4,0)]]
def bt(b,k,sn='....x.......x...',**o): beat(s,b,{'k':k,'s':sn,**o})
FI={'k':'x..x..x...x.x.x.','s':'....x..o..x.x.xx','T':'........x.x.x...'}
def ldl(b,L):
    for i,(st,n,ln) in enumerate(L): s.gt('ld',s.t(b,st),[n],ln*s.bar/16*.98,.9,rr=i); s.gt('l2',s.t(b,st),[n+7 if n%12 not in(3,10) else n+5],ln*s.bar/16*.98,.8,rr=i+1)
for b in range(44):
    q=b//4
    if q==0: rif(b,Ra[b%2],b); beat(s,b,{'h':'x...x...x...x...'} if b<2 else ({'k':'xx.x..xx..xxx.x.','h':'x...x...x...x...'} if b<3 else FI))
    elif q in(1,2,8): rif(b,Ra[b%2],b); bt(b,'xx.x..xx..xxx.x.',o='x...x...x...x...') if b%4<3 else beat(s,b,FI)
    elif q in(3,4,9): rif(b,Rb[b%2],b); bt(b,'x.xxx...x.xxx...',r='x.x.x.x.x.x.x.x.') if b%4<3 else beat(s,b,FI)
    elif q in(5,6,10): rif(b,Rc[b%4],b); bt(b,'x.....x.x.x.....',z='x...x...x...x...') if b%4<3 else beat(s,b,FI); ldl(b,[[(0,68,6),(6,69,2),(8,73,8)],[(0,71,6),(6,69,2),(8,68,8)],[(0,71,4),(4,73,4),(8,75,8)],[(0,76,6),(6,75,2),(8,73,8)]][b%4])
    else: # ruhiger Teil: Schlagzeug und Bass
        for i,(st,n,ln,pm) in enumerate(Ra[b%2]): s.bs(s.t(b,st),max(R+n-12,25),ln*s.bar/16*.8,.8,rr=i)
        beat(s,b,{'k':'x..x..x...x.....','x':'....x.......x...','r':'x.x.x.x.x.x.x.x.'} if b%4<3 else FI); s.gt('cl',s.t(b,0),[61,64,68,73],s.bar*.95,.8,rr=b,strum=.05)
    if b%4==0 and b>0: hit(s,s.t(b),'c' if q%2 else 'C',1.)
nm=lambda x:x/np.percentile(np.abs(x[np.abs(x)>1e-4]),99.7); d=drums(s,.6,1.3); g=guitars(s,'gl','gr',38,.46); b=bass(s,4.); l=np.stack([nm(amp(s.tr['ld'],18,3)),nm(amp(s.tr['l2'],18,3))],1)*.26; l=rev(l,ir(1.1,4500,.03,5),.25); c=nm(cleanamp(s.tr['cl']))*.2; c=rev(c,ir(1.6,4000,.03,6),.4)
master(d*1.05+g+b+l+c,'/home/claude/work/music/m4.ogg',44*s.bar)
