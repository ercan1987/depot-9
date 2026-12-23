import sys; sys.path[:0]=['/home/claude/mall/audio','/home/claude/work/music','/home/claude/hafen/audio']
src=open('/home/claude/work/music/t5.py').read(); src=src[:src.index("TH=[[")].replace("s=Song(172,64)","s=Song(168,68)"); exec(src)
from see import akk,rev,ir,nz_
# „Zwölf Knoten“ – Surfgitarre auf Vollgas, a-Moll
F=41; MI[F]=[53,57,60,65]; pa,pb=[A,G,F,E],[D,A,B,E]
TH=[[(0,69,3),(3,72,3),(6,76,2),(8,74,4),(12,72,4)],[(0,71,3),(3,74,3),(6,79,2),(8,76,4),(12,74,4)],[(0,72,3),(3,77,3),(6,81,2),(8,79,4),(12,77,4)],[(0,76,2),(2,77,2),(4,76,2),(6,74,2),(8,72,2),(10,71,2),(12,68,4)]]
TB=[[(0,81,8),(8,77,4),(12,74,4)],[(0,76,8),(8,72,4),(12,69,4)],[(0,74,4),(4,77,4),(8,83,8)],[(0,80,6),(6,76,4),(10,71,6)]]
def sec(b,n,pr,th,pat,h,o=0,ak=False):
    for i in range(n):
        r=pr[i%4]; bl(b+i,r,i); (hv if h else rh)(b+i,r,i); tw(b+i,[(p,m+o,l) for p,m,l in th[i%4]]); beat(s,b+i,FL if i%8==7 else pat); ak and [s.add('akk',s.t(b+i,p),akk(m,.11,.8)) for p in(2,6,10,14) for m in MI[r][1:]]
        if i%8==0: hit(s,s.t(b+i),'c',.95)
for i in range(4): beat(s,i,TM if i<3 else FL); tw(i,[(0,45+12*(i%2),12),(12,[52,57,60,64][i],4)],.85); i>=2 and bl(i,A,i)
sec(4,16,pa,TH,SU,False); sec(20,8,pb,TB,TM,False,0,True); sec(28,8,pa,TH,PK,True)
for i in range(8): r=[A,A,F,F,D,D,E,E][i]; bl(36+i,r,i); beat(s,36+i,{'k':'x.......x.x.....','s':'....x.......x...','r':'x.x.x.x.x.x.x.x.'} if i<7 else FL); [s.add('akk',s.t(36+i,0),akk(m,s.bar*.9,.6)) for m in MI[r][1:]]; tw(36+i,[(0,MI[r][3]+12,8),(8,MI[r][2]+12,8)] if i<6 else [(0,[80,83][i-6],8),(8,[83,88][i-6],8)])
sec(44,8,pb,TB,PK,True,0,True); sec(52,16,pa,TH,PK,True)
nm=lambda x:x/np.percentile(np.abs(x[np.abs(x)>1e-4]),99.7); d=drums(s,.5); b=bass(s,1.8); g=guitars(s,'gl','gr',24,.34); c=np.stack([nm(cleanamp(s.tr['cl'])),nm(cleanamp(s.tr['cr']))],1)*.22
t=np.arange(s.n)/SR; l=nm(cleanamp(s.tr['ld']))*(1-.22*(.5+.5*np.sin(2*np.pi*6.3*t))); l=rev(np.stack([l,np.roll(l,int(.013*SR))],1)*.40,ir(1.7,4200,.02,9),.42)
master(d+b+g+c+l+rev(np.stack([nz_(s.tr['akk'])]*2,1)*.13,ir(1.,6000,.015,4),.2),'hafen_3.ogg',68*s.bar)
