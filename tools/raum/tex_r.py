# Eigene Raumstations-Texturen: Hüllenplatten, Wandpaneele, Gitterboden, Solarzellen, Hitzekacheln, Beckenschale, Laborboden
src=open('/home/claude/park/tex_p.py').read(); exec(src[:src.index("lack('px_rot'")])
lp=lambda a,s:cv2.GaussianBlur(np.pad(a.astype('f'),128,'wrap'),(0,0),s)[128:-128,128:-128]; r=np.random.default_rng(77); xx,yy=np.meshgrid(np.arange(N)/N,np.arange(N)/N)
def pkt(h,c,p,R,dh,k): cv2.circle(h,p,R,float(h[p[1],p[0]]+dh),-1,cv2.LINE_AA); cv2.circle(c,p,R,(c[p[1],p[0]]*k).tolist(),-1,cv2.LINE_AA)
def platten(n,grund,var,teil,seed,fuge=3,niet=True,akz=None,rau=.5,schmutz=.25,gr=.5,hoehe=8):
    """Blechplatten in unregelmäßiger Teilung mit Fugen, Nieten, Klappen und Beschriftung"""
    rr=np.random.default_rng(seed); c=np.ones((N,N,3))*np.array(grund); h=np.zeros((N,N)); ro=np.full((N,N),rau); fu=np.zeros((N,N)); R=[]
    def split(x0,y0,x1,y1,t):
        w,g=x1-x0,y1-y0
        if t==0 or max(w,g)<150 or(t<teil-2 and rr.random()<.18): R.append((x0,y0,x1,y1)); return
        if w>=g: m=x0+int(round(w*rr.choice([.5,.5,.33,.67])/16)*16); split(x0,y0,m,y1,t-1); split(m,y0,x1,y1,t-1)
        else: m=y0+int(round(g*rr.choice([.5,.5,.33,.67])/16)*16); split(x0,y0,x1,m,t-1); split(x0,m,x1,y1,t-1)
    split(0,0,N,N,teil)
    for x0,y0,x1,y1 in R:
        c[y0:y1,x0:x1]*=rr.uniform(1-var,1+var); h[y0:y1,x0:x1]+=rr.uniform(-.12,.12); ro[y0:y1,x0:x1]+=rr.uniform(-.08,.08)
        for k in range(fuge): fu[y0+k,x0:x1]=1; fu[y1-1-k,x0:x1]=1; fu[y0:y1,x0+k]=1; fu[y0:y1,x1-1-k]=1
        w,g=x1-x0,y1-y0
        if niet:
            for q in list(range(x0+14,x1-10,32)): [pkt(h,c,(q,y),3,.35,.82) for y in(y0+12,y1-13)]
        k=rr.random()
        if min(w,g)>110 and k<.42:   # Klappe, Lüftung oder Farbfeld
            cx,cy=(x0+x1)//2,(y0+y1)//2; a,b=int(w*.26),int(g*.26)
            if k<.14:
                for j in range(-b,b,12): c[cy+j:cy+j+6,cx-a:cx+a]*=.45; h[cy+j:cy+j+6,cx-a:cx+a]-=.6
            elif k<.30: cv2.rectangle(h,(cx-a,cy-b),(cx+a,cy+b),float(h[cy,cx]+.3),-1); cv2.rectangle(c,(cx-a,cy-b),(cx+a,cy+b),(c[cy,cx]*.72).tolist(),2)
            elif akz is not None: c[cy-b:cy+b,cx-a:cx+a]=np.array(akz[int(rr.integers(0,len(akz)))])
    d=noise(5,6,seed+1); c*=(1-schmutz/2+schmutz*d)[...,None]; c*=1-.62*lp(fu,1.0)[...,None]*1.2; c*=1-.16*lp(fu,7)[...,None]; kr=ss(noise(160,2,seed+2),.78,.95)*ss(noise(4,4,seed+3),.45,.7); c=c*(1-.25*kr[...,None])
    save(n,np.clip(c,0,1),h-.9*lp(fu,1.2)+.03*noise(180,2,seed+4),np.clip(ro+gr*(d-.5)*.5+.25*lp(fu,2),.08,1),hoehe)
O=(.86,.33,.07); T_=(.09,.42,.44); W_=(.80,.79,.75)
platten('rx_huelle',(.74,.74,.73),.10,6,2001,akz=[O,(.30,.31,.33),(.84,.83,.80)],rau=.52)
platten('rx_deck',(.36,.38,.41),.10,6,2005,akz=[O,(.25,.26,.29),(.66,.66,.63)],rau=.55,schmutz=.3)
platten('rx_dunkel',(.150,.160,.180),.16,6,2002,akz=[(.62,.24,.05),(.09,.10,.11)],rau=.45,schmutz=.4)
platten('rx_kachel',(.075,.077,.082),.22,8,2003,fuge=2,niet=False,rau=.85,schmutz=.5)
# Wandpaneel innen: weiße Felder mit weichen Kanten, unten Trittleiste, Farbband
def wand(n,f1,f2,band,seed,hy=(.60,.72)):
    if band is not None: wand(n+'0',f1,f1,None,seed+1,hy)
    ohne=band is None; band=f1 if ohne else band
    c=np.ones((N,N,3))*np.array(f1); h=np.zeros((N,N)); fu=np.zeros((N,N)); m=(yy>hy[0]*N)&(yy<hy[1]*N) if yy.max()>2 else (yy>hy[0])&(yy<hy[1]); c[m]=np.array(band); u=yy/N if yy.max()>2 else yy; c[u>.90]=np.array(f2)
    for x in range(0,N,N//4): fu[:,x:x+4]=1; fu[:,x-3 if x else N-3:x if x else N]=1
    for y in((.62,.02,.31) if ohne else (hy[0],hy[1],.90,.02,.31)): fu[int(y*N)-2:int(y*N)+3]=1
    for i in range(4):
        x=i*N//4
        if i%2==0: [h.__setitem__((slice(int(N*.40)+j,int(N*.40)+j+7),slice(x+60,x+196)),-.5) or c.__setitem__((slice(int(N*.40)+j,int(N*.40)+j+7),slice(x+60,x+196)),np.array(f1)*.45) for j in range(0,84,16)]
        else: cv2.rectangle(h,(x+50,int(N*.36)),(x+206,int(N*.54)),.35,-1); cv2.rectangle(c,(x+50,int(N*.36)),(x+206,int(N*.54)),(np.array(f1)*.80).tolist(),3)
        for y in(.05,.28,.34,.57): [pkt(h,c,(x+q,int(N*y)),4,.4,.78) for q in(18,N//4-18)]
    h=lp(h,1.6); d=noise(4,6,seed); c=c*(.90+.18*d)[...,None]*(1-.6*lp(fu,1.2))[...,None]*(1-.12*lp(fu,9))[...,None]; save(n,np.clip(c,0,1),h-.8*lp(fu,1.5),np.clip(.42+.2*(d-.5)+.3*lp(fu,2),.1,1),8)
wand('rx_wand',(.76,.74,.69),(.20,.21,.23),O,2011); wand('rx_wandt',(.72,.74,.73),(.14,.18,.20),T_,2012); wand('rx_wandd',(.235,.25,.275),(.09,.10,.11),(.80,.52,.08),2013,(.60,.66))
# Boden innen: dunkle Sechsecke mit hellen Fugen
def sechs(n,f0,f1,fug,k,seed,rau):
    s=N/k; X=xx*N if xx.max()<2 else xx; Y=yy*N if yy.max()<2 else yy; H_=s*math.sqrt(3) if False else N/round(k/math.sqrt(3)); best=np.full((N,N),1e9); sec=best.copy(); idx=np.zeros((N,N),int); r_=np.random.default_rng(seed); q=0
    for j in range(-1,round(k/math.sqrt(3))+1):
        for o in(0,1):
            for i in range(-1,k+1):
                cx=(i+.5*o)*s; cy=(j+.5*o)*H_; dx=np.abs(X-cx); dy=np.abs(Y-cy)*(s*math.sqrt(3)/H_); d=np.maximum(dx,dx*.5+dy*math.sqrt(3)/2); m=d<best; sec=np.where(m,best,np.minimum(sec,d)); idx=np.where(m,((j%round(k/math.sqrt(3)))*2+o)*k+i%k,idx); best=np.where(m,d,best)
    e=sec-best; f=1-ss(e,2.,6.); v=r_.uniform(.82,1.18,4000)[idx]; ak=(r_.random(4000)<.06)[idx]; d=noise(5,6,seed+1); c=np.array(f0)*v[...,None]; c[ak]=np.array(f1); c=c*(.84+.3*d)[...,None]*(1-f)[...,None]+np.array(fug)*f[...,None]; save(n,np.clip(c,0,1),-.7*f+.04*noise(200,2,seed+2),np.clip(rau+.25*(d-.5)+.3*f,.05,1),6)
import math
sechs('rx_hex',(.20,.215,.235),(.55,.23,.06),(.05,.055,.06),12,2021,.34); sechs('rx_labor',(.62,.65,.66),(.10,.44,.46),(.30,.33,.34),10,2022,.24)
# Solarzellen
g=np.zeros((N,N)); c=np.ones((N,N,3))*np.array([.018,.035,.115])
for k in range(0,N,N//8): g[k:k+5]=1; g[:,k:k+5]=1
fein=np.zeros((N,N)); fein[::16]=1; fein=lp(fein,.8); z=noise(9,2,2031); X=(xx*N if xx.max()<2 else xx).astype(int); Y=(yy*N if yy.max()<2 else yy).astype(int); zz=r.uniform(.7,1.5,(8,8))[(Y//(N//8))%8,(X//(N//8))%8]; c=c*zz[...,None]*(.8+.5*z)[...,None]+np.array([.20,.22,.26])*(fein*.45)[...,None]; c=c*(1-lp(g,.8)[...,None])+np.array([.62,.63,.64])*lp(g,.8)[...,None]; save('rx_solar',np.clip(c,0,1),.35*lp(g,1.),np.clip(.16+.35*g+.1*z,.05,1),4)
# Beckenschale: glatter Verbundstoff mit Ringlinien
d=noise(4,6,2041); c=np.array([.70,.72,.72])*(.90+.16*d)[...,None]; w=noise(60,3,2042); kr=ss(noise(26,4,2043),.60,.80)*.10; c*=(1-kr)[...,None]; save('rx_schale',c,.10*w,.30+.2*(d-.5),3)
c=np.array([.085,.33,.36])*(.86+.24*d)[...,None]; save('rx_schalet',c,.10*w,.30+.2*(d-.5),3)
c=np.array([.80,.30,.06])*(.86+.22*d)[...,None]*(1-kr*1.5)[...,None]; save('rx_orange',c,.12*w,.36+.2*(d-.5),4); c=np.array([.80,.79,.75])*(.88+.18*d)[...,None]*(1-kr*1.4)[...,None]; save('rx_weiss',c,.12*w,.36+.2*(d-.5),4)
c=np.array([.06,.30,.33])*(.86+.24*d)[...,None]*(1-kr*1.5)[...,None]; save('rx_petrol',c,.12*w,.34+.2*(d-.5),4)
import glob; S=[cv2.resize(cv2.imread(f),(320,320)) for f in sorted(glob.glob(T+'rx_*/1k/*diff*'))]; S+=[S[0]*0]*((-len(S))%5); cv2.imwrite('s.jpg',np.vstack([np.hstack(S[i:i+5]) for i in range(0,len(S),5)]))
