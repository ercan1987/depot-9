from daw import *
# „Kurbelwelle“ – schneller Skatepunk, E-Dur, 188 BPM
s=Song(188,72); E,A,B,Cs,Fs,Gs=40,45,47,49,42,44
p5=lambda r:[r,r+7,r+12]
def rhythm(bar,roots,mode,rr=0):
    for k,det in(('gl',-3),('gr',4)):
        for h,r in enumerate(roots):   # Grundton je halbem Takt
            if mode=='open':
                for i in range(4): s.gt(k,s.t(bar,h*8+i*2),p5(r),s.b*.52,1. if i%2==0 else .82,rr=rr+i+(k=='gr')*2,det=det)
            elif mode=='pm':
                acc={0,3} if h==0 else {0,2}
                for i in range(4): s.gt(k,s.t(bar,h*8+i*2),p5(r) if i in acc and h==0 and i==0 else [r,r+7],s.b*.5,.95,pm=not(i in acc and i==0),rr=rr+i+(k=='gr'),det=det)
            elif mode=='ring': s.gt(k,s.t(bar,h*8),p5(r),s.b*2.02,1.,rr=rr+h+(k=='gr'),det=det)
            elif mode=='stop':
                for i in(0,3): s.gt(k,s.t(bar,h*8+i),p5(r),s.b*.24,1.,rr=rr+i,det=det)
def bassl(bar,roots,busy=True):
    for h,r in enumerate(roots):
        rr=r-12 if r-12>=28 else r
        for i in range(4 if busy else 1): m=rr+(0 if i<3 or not busy else (7 if h else 0)); s.bs(s.t(bar,h*8+i*2),m,s.b*(.48 if busy else 2),1. if i==0 else .85,rr=i+h)
SK={'k':'x.....x.x.x.....','s':'....x.......x...','h':'x.x.x.x.x.x.x.x.'}
FAST={'k':'x...x...x...x...','s':'..x...x...x...x.','r':'x.x.x.x.x.x.x.x.'}
CH={'k':'x.....x.x.x.....','s':'....x.......x...','O':'x.x.x.x.x.x.x.x.'}
F1={'k':'x.......x.......','s':'....x.xoxoxxxxxx'}; F2={'k':'x...x.......x...','s':'x.xx....x.......','t':'....xxx.........','T':'........xxxxxx..'}
HT={'k':'x.........x.....','s':'........x.......','z':'x...x...x...x...'}
chor=[[E,E],[B,B],[Cs,Cs],[A,A]]; vers=[[Cs,Cs],[A,A],[E,E],[B,B]]; pre=[[A,A],[B,B],[A,A],[B,B]]; brg=[[Cs,Cs],[A,A],[Fs,Fs],[B,B]]
mel=[[(0,68),(4,68),(6,66),(8,64),(12,63)],[(0,66),(6,66),(8,63),(12,59)],[(0,64),(4,64),(6,66),(8,68),(12,71)],[(0,69),(6,68),(8,66),(12,64)],
 [(0,68),(4,71),(8,71),(12,68)],[(0,66),(4,66),(6,68),(8,66),(12,63)],[(0,64),(6,63),(8,64),(12,66)],[(0,69),(4,71),(8,73),(12,71)]]
def lead(bar,m):
    for i,(st,n) in enumerate(m):
        nx=m[i+1][0] if i+1<len(m) else 16; s.gt('ld',s.t(bar,st),[n-12,n],(nx-st)*s.bar/16*.97,.9,rr=i,strum=0); 
def part(b0,n,prog,mode,dp,fill=None,ld=None,busy=True,cr=True):
    for i in range(n):
        rhythm(b0+i,prog[i%4],mode,i); bassl(b0+i,prog[i%4],busy); beat(s,b0+i,(fill or F1) if i==n-1 else (F2 if i%8==7 and fill is None else dp))
        if cr and i%8==0: hit(s,s.t(b0+i),'c',1.)
        if ld: lead(b0+i,ld[i%8])
# Aufbau
for i in range(4):
    rhythm(i,chor[i],'stop' if i<3 else 'open',i); beat(s,i,{'k':'x..x....x..x....','h':'x...x...x...x...'} if i<3 else F1)
    bassl(i,chor[i],i==3)
part(4,8,chor,'open',SK,ld=mel); part(12,16,vers,'pm',SK); part(28,4,pre,'open',{'k':'x.x.x.x.x.x.x.x.','s':'....x.......x...','T':'x.x.x.x.x.x.x.x.'},cr=False)
part(32,16,chor,'open',FAST,ld=mel); part(48,8,brg,'ring',HT,busy=False,fill=F2); part(56,16,chor,'open',CH,ld=mel)
d=drums(s,.5); g=guitars(s,'gl','gr',30,.40); b=bass(s); l=amp(s.tr['ld']/np.abs(s.tr['ld']).max(),16,3); l=l/np.percentile(np.abs(l),99.7)*.34; l=rev(l,ir(.9,4500,.03,5),.22)
master(d*1.0+g+b*.95+l*.8,'/home/claude/work/music/m1.ogg',72*s.bar)
