# Eigene Mall-Texturen der Achtziger: Terrazzo, Karofliesen, Spielhallen-Teppich, Lack, Deckenplatten
exec(open('/home/claude/park/tex_p.py').read().split("rust=lambda")[0])
import math
def dirt(c,seed,k=.25): g=noise(5,7,seed)[...,None]; s=ss(noise(9,6,seed+3),.60,.82)[...,None]; return c*(1-k*.55+k*g)*(1-k*.8*s)
Y,X=np.mgrid[0:N,0:N]/N
def fugen(k,w=.006): u=(X*k)%1; v=(Y*k)%1; d=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v))/k; return 1-ss(d,w*.4,w)
# Terrazzo: heller Grund, bunte Splitter
def terrazzo(n,base,cols,seed,fug=2,cnt=5200):
    r=np.random.default_rng(seed); im=np.ones((N,N,3),np.float32)*np.array(base,np.float32)
    for i in range(cnt):
        c=np.array(cols[r.integers(len(cols))])*r.uniform(.75,1.15); x,y=r.uniform(0,N,2); s=r.uniform(2,11)*r.uniform(.6,1); m=r.integers(4,7); a=np.sort(r.uniform(0,2*np.pi,m)); p=np.stack([x+s*np.cos(a)*r.uniform(.6,1.1,m),y+s*np.sin(a)*r.uniform(.6,1.1,m)],1)
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                q=p+[ox,oy]
                if q.max()<0 or q[:,0].min()>N or q[:,1].min()>N: continue
                cv2.fillPoly(im,[np.round(q*8).astype(np.int32)],tuple(float(v) for v in c),cv2.LINE_AA,3)
    f=fugen(fug,.0035); c=im*(1-.5*f[...,None])+np.array([.35,.28,.16])*.4*f[...,None]; save(n,dirt(c,seed+1,.22),.03*(1-f),.20+.30*ss(noise(7,6,seed+5),.45,.85)+.3*f,6)
terrazzo('mx_terrazzo',(.74,.70,.64),[(.86,.42,.40),(.20,.50,.50),(.90,.86,.78),(.30,.27,.28),(.82,.62,.30)],3)
terrazzo('mx_terrazzo2',(.16,.17,.21),[(.10,.42,.46),(.72,.24,.42),(.62,.60,.58),(.30,.32,.38)],23,2,3600)
def karo(n,a,b,k,seed,r0=.16):
    m=((np.floor(X*k)+np.floor(Y*k))%2)[...,None]; v=noise(4,7,seed)[...,None]; ad=noise(3,8,seed+7)[...,None]; c=np.array(a)*(1-m)+np.array(b)*m; vein=ss(1-np.abs(ad-.5)*9,0,1)*.16; c=c*(.86+.2*v)+vein*(1-m)*np.array([-.2,-.2,-.18])+vein*m*np.array([.12,.12,.12]); f=fugen(k,.0035)[...,None]; c=c*(1-.55*f); save(n,dirt(c,seed+2,.24),.02*(1-f[...,0]),r0+.30*ss(noise(6,6,seed+4),.45,.85)+.35*f[...,0],6)
karo('mx_karo',(.80,.76,.68),(.10,.36,.38),4,31); karo('mx_karo2',(.82,.78,.72),(.74,.26,.38),4,41); karo('mx_schach',(.80,.79,.76),(.05,.05,.06),6,51)
# Glänzende schwarze Fliese, rosa und weiße Wandfliese
def fliese(n,col,k,seed,ro=.10): t=np.floor(X*k)+97*np.floor(Y*k); r=np.random.default_rng(seed).random(20000)[(t.astype(int)*7)%20000]; f=fugen(k,.005)[...,None]; c=np.array(col)*(.85+.25*r[...,None])*(1-f)+np.array([.42,.40,.36])*f*.8; save(n,dirt(c,seed,.18),.05*(1-f[...,0]),ro+.5*f[...,0]+.12*noise(6,5,seed)[...],8)
fliese('mx_schwarz',(.055,.055,.07),4,61); fliese('mx_rosaf',(.80,.42,.46),10,71); fliese('mx_weissf',(.80,.82,.80),12,81)
# Teppiche
def teppich(n,bg,seed,art):
    S=2048; r=np.random.default_rng(seed); im=np.ones((S,S,3),np.uint8)*np.array([int(255*v) for v in bg],np.uint8); P=[(255,60,150),(30,220,230),(255,205,40),(130,70,240),(60,230,110)]
    def rep(f):
        for ox in(-S,0,S):
            for oy in(-S,0,S): f(ox,oy)
    if art=='neon':
        for i in range(74):
            x,y=r.uniform(0,S,2); c=tuple(int(v*r.uniform(.6,.95)) for v in P[r.integers(5)]); k=r.integers(6); a=r.uniform(0,6.28); s=r.uniform(50,120)
            def f(ox,oy):
                o=np.array([x+ox,y+oy])
                if (o<-200).any() or (o>S+200).any(): return
                R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]); g=lambda q:[np.round((np.array(q)*s@R.T+o)).astype(np.int32)]
                if k==0: t=np.linspace(-1.6,1.6,60); cv2.polylines(im,g(np.stack([t,.32*np.sin(t*5.5)],1)),False,c,13,cv2.LINE_AA)
                elif k==1: cv2.polylines(im,g([(-.8,.6),(.8,.6),(0,-.8)]),True,c,11,cv2.LINE_AA)
                elif k==2: cv2.circle(im,tuple(o.astype(int)),int(s*.5),c,11,cv2.LINE_AA); cv2.circle(im,tuple(o.astype(int)),int(s*.18),c,-1,cv2.LINE_AA)
                elif k==3: cv2.polylines(im,g([(-1.2,.3),(-.6,-.3),(-.1,.3),(.4,-.3),(.9,.3),(1.4,-.3)]),False,c,13,cv2.LINE_AA)
                elif k==4: cv2.fillPoly(im,g([(math.cos(q)*(1 if j%2 else .42)*.6,math.sin(q)*(1 if j%2 else .42)*.6) for j,q in enumerate(np.linspace(0,2*math.pi,11)[:-1])]),c,cv2.LINE_AA)
                else: [cv2.circle(im,tuple((o+[u*26,v*26]).astype(int)),7,c,-1,cv2.LINE_AA) for u in range(4) for v in range(4)]
            rep(f)
    else:
        for i in range(8):
            for j in range(8):
                o=((i+.5*(j%2))*256+128,j*256+128)
                for ox in(-S,0,S):
                    q=(int(o[0]+ox),int(o[1])); cv2.ellipse(im,q,(92,112),0,0,360,(196,132,44),8,cv2.LINE_AA); cv2.ellipse(im,q,(50,66),0,0,360,(120,18,26),-1,cv2.LINE_AA); cv2.ellipse(im,q,(26,36),0,0,360,(206,150,60),6,cv2.LINE_AA)
    c=cv2.resize(im,(N,N),interpolation=cv2.INTER_AREA).astype(float)/255; h=np.random.default_rng(seed).random((N,N)); h=cv2.GaussianBlur(h,(0,0),.9); h=(h-h.min())/(h.max()-h.min()); c=(c**2.0)*(.55+.9*h[...,None]); save(n,dirt(c,seed+3,.35),h*.16,.92+0*h,5)
teppich('mx_teppich',(.17,.14,.36),7,'neon'); teppich('mx_kinot',(.50,.10,.12),17,'kino')
# Wandlack mit Schmutzläufern
def wand(n,col,seed,ro=.55,kk=.78):
    run=cv2.blur(ss(noise(50,3,seed),.55,.9).astype('f'),(1,241)); run=(run-run.min())/(run.max()-run.min()); a=noise(3,6,seed+1); p=noise(60,3,seed+2); k=ss(noise(7,6,seed+4),kk,kk+.03)[...,None]; c=np.array(col)*(.84+.2*a[...,None])*(1-.22*run[...,None]); c=c*(1-k)+np.array([.62,.58,.52])*k*(.8+.3*p[...,None]); save(n,c,.012*p-.03*k[...,0],ro+.15*a+.15*k[...,0],7)
wand('mx_rosa',(.80,.44,.48),91); wand('mx_mint',(.40,.66,.58),101); wand('mx_creme',(.80,.74,.62),111); wand('mx_nacht',(.11,.10,.22),121,.45,.86); wand('mx_petrol',(.06,.27,.32),131,.4); wand('mx_weiss',(.80,.80,.78),141,.45)
# Deckenplatten: Raster aus Metallschienen, Lochplatten, Wasserflecken
k=4; f=fugen(k,.010); r=np.random.default_rng(5); t=(np.floor(X*k)+4*np.floor(Y*k)).astype(int); v=r.uniform(.88,1.03,16)[t][...,None]; lo=(((X*64)%1-.5)**2+((Y*64)%1-.5)**2<.045)*(noise(40,2,8)>.42); st=ss(noise(4,6,9),.66,.82)[...,None]; ring=ss(1-np.abs(noise(4,6,9)-.66)*30,0,1)[...,None]
c=np.array([.78,.77,.73])*v*(1-.30*lo[...,None]); c=c*(1-.35*st)+np.array([.50,.38,.20])*.30*st-ring*np.array([.10,.14,.18]); c=c*(1-f[...,None])+np.array([.70,.70,.70])*f[...,None]; save('mx_decke',c,.05*f-.012*lo,.85-.4*f,8)
# Messing, Edelstahl, Kunststoff
def metall(n,col,seed,ro): b=cv2.blur(np.random.default_rng(seed).random((N,N)).astype('f'),(121,1)); b=(b-b.min())/(b.max()-b.min()); g=ss(noise(8,6,seed+1),.6,.85); c=np.array(col)*(.80+.32*b[...,None])*(1-.35*g[...,None]); save(n,c,b*.012,ro+.18*b+.35*g,3)
metall('mx_messing',(.72,.50,.20),151,.22); metall('mx_stahl',(.56,.57,.58),161,.20)
def plaste(n,col,seed): a=noise(4,5,seed)[...,None]; kr=ss(noise(90,2,seed+1),.80,.86)[...,None]; c=np.array(col)*(.86+.2*a)*(1-.12*kr); save(n,dirt(c,seed+4,.14),.004*kr[...,0],.24+.2*a[...,0]+.2*kr[...,0],4)
plaste('mx_pink',(.88,.14,.40),171); plaste('mx_blau',(.05,.30,.70),181); plaste('mx_gelb',(.93,.62,.05),191); plaste('mx_gruen',(.12,.55,.20),201); plaste('mx_rot',(.74,.05,.05),211)
# Bällebad
r=np.random.default_rng(6); im=np.zeros((N,N,3),np.float32); hh=np.zeros((N,N),np.float32); D=N/12; pts=[]
for lay in range(3):
    for i in range(170):
        x,y=r.uniform(0,N,2); c=np.array([(.85,.06,.06),(.05,.25,.80),(.95,.70,.04),(.08,.60,.16),(.90,.25,.55)][r.integers(5)]); R_=D*.62; z=lay*.5+r.uniform(0,.45)
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                cx_,cy_=x+ox,y+oy
                if cx_<-R_ or cx_>N+R_ or cy_<-R_ or cy_>N+R_: continue
                a0,a1,b0,b1=max(0,int(cx_-R_)),min(N,int(cx_+R_)+1),max(0,int(cy_-R_)),min(N,int(cy_+R_)+1); q=((np.arange(a0,a1)-cx_)/R_)[None]**2+((np.arange(b0,b1)-cy_)/R_)[:,None]**2; s=np.sqrt(np.clip(1-q,0,1)); H=z+s*.6; m=(q<1)&(H>hh[b0:b1,a0:a1]); hh[b0:b1,a0:a1][m]=H[m]; im[b0:b1,a0:a1][m]=(c*(.35+.65*s[...,None]))[m]
hh/=hh.max(); save('mx_baelle',im*(.4+.7*hh[...,None]),hh*.35,.25+0*hh,5)
# Bodenmarkierung Garage
a=cv2.cvtColor(cv2.imread(T+'garage_floor/1k/garage_floor_diff_1k.jpg'),cv2.COLOR_BGR2RGB)/255.; g=a.mean(2,keepdims=True); c=(g+(a-g)*.35)*np.array([.86,.88,.92]); save('mx_garage',c*1.05,cv2.cvtColor((c*255).astype(np.uint8),cv2.COLOR_RGB2GRAY)/255.*.1,.45+.25*noise(5,6,4),6)
L='terrazzo terrazzo2 karo karo2 schach schwarz rosaf weissf teppich kinot rosa mint creme nacht petrol weiss decke messing stahl pink baelle garage'.split(); S=[cv2.resize(cv2.imread(f'{T}mx_{n}/1k/mx_{n}_diff_1k.jpg'),(230,230),interpolation=cv2.INTER_AREA) for n in L]; S+=[np.zeros_like(S[0])]*(24-len(S)); cv2.imwrite('/tmp/g.jpg',np.vstack([np.hstack(S[i:i+8]) for i in(0,8,16)]))
