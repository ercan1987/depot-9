# Eigene Kinderzimmer-Texturen: Spielzeugplastik, Noppen, Tapete, Patchworkdecke, Heftpapier, Buchseiten, Pappe, Lineal, Wachsmalkreide
src=open('/home/claude/park/tex_p.py').read(); exec(src[:src.index("lack('px_rot'")]); import math
lp=lambda a,s:cv2.GaussianBlur(np.pad(a.astype('f'),128,'wrap'),(0,0),s)[128:-128,128:-128]; r=np.random.default_rng(1010); xx,yy=np.meshgrid(np.arange(N)/N,np.arange(N)/N)
def kratzer(n,seed,l=(60,300)):
    q=np.random.default_rng(seed); a=np.zeros((N,N),np.uint8)
    for _ in range(n):
        x,y=q.integers(0,N,2); w=q.uniform(0,math.tau); k=q.uniform(*l)
        for ox in(-N,0,N):
            for oy in(-N,0,N): cv2.line(a,(int(x+ox),int(y+oy)),(int(x+ox+k*math.cos(w)),int(y+oy+k*math.sin(w))),int(q.integers(60,200)),1,cv2.LINE_AA)
    return a/255.
def plastik(n,c,seed): k=kratzer(120,seed); g=noise(5,5,seed+1); save(n,np.array(c)*(.93+.12*g)[...,None]*(1-.10*k)[...,None]+.10*k[...,None],-.12*k+.03*g,.24+.16*g+.35*k,6)
P=dict(rot=(.72,.045,.035),blau=(.035,.17,.62),gelb=(.90,.58,.03),gruen=(.07,.46,.10),lila=(.34,.09,.52),tuerk=(.03,.50,.52),weiss=(.80,.79,.75),schwarz=(.035,.035,.045))
for i,(k,c) in enumerate(P.items()): plastik('kz_'+k,c,4000+i*7)
# Noppen: vier mal vier runde Knöpfe je Kachel
h=np.zeros((N,N)); ao=np.ones((N,N))
for j in range(4):
    for i in range(4):
        d=np.hypot((xx-(i+.5)/4)*N,(yy-(j+.5)/4)*N); h=np.maximum(h,2.4*(1-ss(d,70,78))); ao*=1-.38*(ss(d,60,78)*(1-ss(d,80,112)))
for n,k in(('kz_nopr','rot'),('kz_nopb','blau'),('kz_nopy','gelb'),('kz_nopg','gruen')): g=kratzer(70,4100); save(n,np.array(P[k])*(ao*(.95+.08*noise(5,4,4101)))[...,None]+.05*g[...,None],h*4.,.26+.2*g,1.6)
# Tapete: helle Streifen mit Sternen und Monden
def stern(im,cx,cy,R,c,sp=5):
    q=[(cx+(R if i%2==0 else R*.45)*math.sin(math.pi*i/sp),cy-(R if i%2==0 else R*.45)*math.cos(math.pi*i/sp)) for i in range(2*sp)]
    for ox in(-N,0,N):
        for oy in(-N,0,N): cv2.fillPoly(im,[np.int32([[(x+ox)*8,(y+oy)*8] for x,y in q])],c,cv2.LINE_AA,3)
im=np.zeros((N,N,3),np.float32); s=(xx*4)%1; b=(ss(s,.0,.012)-ss(s,.5,.512))[...,None]; im[:]=np.array([.42,.60,.70])*(1-b)+np.array([.48,.66,.76])*b
for i,(x,y,R) in enumerate(((128,160,52),(384,420,34),(640,150,40),(896,400,54),(128,672,36),(384,930,50),(640,660,56),(896,910,34))): stern(im,x,y,R,(.92,.80,.36) if i%2==0 else (.90,.90,.86))
f=noise(120,3,4200); save('kz_tapete',im*(.93+.12*noise(4,5,4201))[...,None],.25*f,.82+0*f,3)
# Patchworkdecke: vier mal vier Flicken mit Mustern und Nähten
c=np.zeros((N,N,3)); F=[(.62,.10,.08),(.10,.26,.52),(.84,.58,.14),(.14,.42,.22),(.80,.76,.66),(.42,.14,.40),(.08,.44,.46),(.80,.34,.12)]; q=256; h=np.zeros((N,N))
for j in range(4):
    for i in range(4):
        k=(i*3+j*5)%8; y,x=np.mgrid[0:q,0:q]/q; b=np.array(F[k])[None,None]*np.ones((q,q,1)); w=np.array([.86,.82,.72]); a=(i+2*j)%4
        m=(ss(np.abs(((x+y)*4)%1-.5),.24,.28) if a==0 else ((np.hypot((x*4)%1-.5,(y*4)%1-.5)<.20).astype('f') if a==1 else (ss(np.abs((x*6)%1-.5),.38,.42) if a==2 else np.maximum(ss(np.abs((x*4)%1-.5),.42,.45),ss(np.abs((y*4)%1-.5),.42,.45)))))[...,None]*.55; c[j*q:(j+1)*q,i*q:(i+1)*q]=b*(1-m)+w*m
        e=np.minimum(np.minimum(x,1-x),np.minimum(y,1-y)); h[j*q:(j+1)*q,i*q:(i+1)*q]=2.2*np.sqrt(np.clip(e*2,0,1)); st=(np.abs(e-.045)<.007)&(((x+y)*30)%1<.62); c[j*q:(j+1)*q,i*q:(i+1)*q][st]=(.9,.88,.8)
save('kz_decke',c*(.80+.24*noise(6,5,4300))[...,None]*(.72+.28*np.clip(h,0,1))[...,None],h*5+.2*noise(120,2,4301),.88+0*h,2)
def stoff(n,c,seed): w=np.sin(xx*math.tau*128)*np.sin(yy*math.tau*128); f=noise(5,5,seed); save(n,np.array(c)*(.90+.12*f+.05*w)[...,None],.10*w+.9*f,.9+0*f,5)
stoff('kz_laken',(.62,.72,.80),4400); stoff('kz_kissen',(.86,.80,.70),4410); stoff('kz_vorhang',(.30,.56,.58),4420)
f=noise(90,4,4430); g=noise(5,4,4431); save('kz_wolle',np.array([.50,.29,.13])*(.62+.55*f)[...,None]*(.86+.24*g)[...,None],1.6*f,.95+0*f,4)
# Heftpapier mit Linien und Rand, Buchseiten, Pappe
im=np.ones((N,N,3))*np.array([.86,.86,.82]); 
for j in range(16): im[j*64+30:j*64+33]=(.42,.58,.80)
im[:,120:124]=(.80,.30,.30); save('kz_papier',im*(.95+.07*noise(6,4,4500))[...,None],.1*noise(100,3,4501),.8+0*xx,2)
k=np.random.default_rng(4510).normal(0,1,(N,1))*np.ones((1,N)); k=lp(k,.8); k/=np.abs(k).max(); save('kz_seiten',np.array([.82,.78,.66])*(.82+.22*k+.08*noise(5,4,4511))[...,None],k*1.4,.9+0*k,4)
f=noise(140,3,4520); g=noise(4,6,4521); w=np.sin(xx*math.tau*26); save('kz_pappe',np.array([.46,.31,.17])*(.82+.18*f+.14*g+.035*w)[...,None],.35*w+.2*f,.9+0*f,3)
# Lineal: gelbes Holz mit Strichen und Zahlen; Länge läuft entlang der ersten Texturachse
im=Image=None; from PIL import Image,ImageDraw,ImageFont
I=Image.new('RGB',(N,N),(222,172,84)); d=ImageDraw.Draw(I); ft=ImageFont.truetype('/home/claude/work/fonts/anton.ttf' if os.path.exists('/home/claude/work/fonts/anton.ttf') else '/home/claude/depot-9/assets/fonts/Anton.ttf',74)
for i in range(40):
    y=i*N/40; l=150 if i%10==0 else 104 if i%5==0 else 62; d.line([(0,y),(l,y)],fill=(40,26,16),width=6 if i%10==0 else 4)
for i in range(4): d.text((176,i*N/4+4),str((i*1+1)%10),font=ft,fill=(40,26,16))
a=np.asarray(I,float)/255; a=np.where(a>.04045,((a+.055)/1.055)**2.4,a/12.92)**(1/2.2) if False else a; g=lp(np.random.default_rng(4530).random((N,N)),1.2); m=cv2.blur(np.random.default_rng(4531).random((N,N)).astype('f'),(3,181),borderType=cv2.BORDER_WRAP) if False else cv2.resize(np.random.default_rng(4531).random((8,N)).astype('f'),(N,N)); save('kz_lineal',a*(.86+.24*m)[...,None],.3*m,.45+.2*m,3)
# Wachsmalkreide: dichte Striche, Papier blitzt durch
def kreide(n,c,seed,dicht=2600,w0=.35,pap=(.90,.89,.85),st=.9):
    q=np.random.default_rng(seed); a=np.zeros((N,N),np.float32)
    for _ in range(dicht):
        x,y=q.uniform(0,N,2); w=w0+q.normal(0,.10); l=q.uniform(90,260); t=np.linspace(-.5,.5,7); cu=q.normal(0,8); p=np.c_[x+l*t*math.cos(w)-cu*(t*t*4)*math.sin(w),y+l*t*math.sin(w)+cu*(t*t*4)*math.cos(w)]; v=float(q.uniform(.10,.26)); b=np.zeros((N,N),np.uint8) if False else None
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                z=p+[ox,oy]
                if z[:,0].max()<0 or z[:,0].min()>N or z[:,1].max()<0 or z[:,1].min()>N: continue
                x0,y0=np.maximum(np.floor(z.min(0)-8),0).astype(int); x1,y1=np.minimum(np.ceil(z.max(0)+8),N).astype(int); s=np.zeros((y1-y0,x1-x0),np.uint8); cv2.polylines(s,[np.int32((z-[x0,y0])*8)],False,255,int(q.integers(5,11)),cv2.LINE_AA,3); a[y0:y1,x0:x1]+=s/255.*v
    korn=noise(150,3,seed+1); m=np.clip(a*1.15-.62*(1-ss(korn,.25,.62)),0,1)*st; col=np.array(c)*(.86+.24*noise(7,4,seed+2))[...,None]; im=np.array(pap)*(1-m)[...,None]+col*m[...,None]; save(n,im,.3*m+.12*korn,.72+.1*korn,2)
kreide('kz_kr_g',(.16,.52,.13),4600,w0=.5); kreide('kz_kr_b',(.10,.30,.72),4610,w0=.1); kreide('kz_kr_y',(.94,.66,.08),4620,w0=.8); kreide('kz_kr_r',(.78,.12,.10),4630,w0=.35); kreide('kz_kr_p',(.55,.74,.90),4640,1500,.2,st=.5)
print('fertig')
