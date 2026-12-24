# Eigene Schloss-Texturen: glatt gefahrener Rampenstein, vermooster Stein, Buchrücken, Knochenwand, Kürbishaut, Samttapete
src=open('/home/claude/park/tex_p.py').read(); exec(src[:src.index("lack('px_rot'")]); import math
lp=lambda a,s:cv2.GaussianBlur(np.pad(a.astype('f'),128,'wrap'),(0,0),s)[128:-128,128:-128]; r=np.random.default_rng(99); xx,yy=np.meshgrid(np.arange(N)/N,np.arange(N)/N)
def glatt(n,f0,f1,seed,moos=0.):
    d=noise(4,6,seed); e=noise(16,5,seed+1); fu=np.zeros((N,N)); b=N//4   # große, glatt gefahrene Quader
    for j in range(4):
        fu[j*b:j*b+3]=1; o=(j%2)*b//2
        for i in range(2): x=(o+i*N//2)%N; fu[j*b:(j+1)*b,x:x+3]=1
    v=np.ones((N,N))
    for j in range(4):
        for i in range(2): x=((j%2)*b//2+i*N//2)%N; q=r.uniform(.90,1.09); ix=(np.arange(N//2)+x)%N; v[j*b:(j+1)*b,ix]=q
    c=np.array(f0)*(.80+.36*d)[...,None]*v[...,None]*(.90+.2*e)[...,None]; kr=ss(noise(44,3,seed+2),.62,.86)*.18; c=c*(1-kr)[...,None]*(1-.5*lp(fu,1.1))[...,None]*(1-.14*lp(fu,8))[...,None]
    if moos: m=ss(noise(5,6,seed+5)+.25*lp(fu,6),.50,.68)*moos; c=c*(1-m)[...,None]+np.array(f1)*(.6+.8*noise(60,3,seed+6))[...,None]*m[...,None]
    save(n,np.clip(c,0,1),-.6*lp(fu,1.3)+.08*e,np.clip(.42+.25*(d-.5)+.3*lp(fu,2),.08,1),4)
glatt('kx_glatt',(.46,.46,.48),(0,0,0),3001); glatt('kx_glattm',(.36,.38,.38),(.10,.17,.07),3010,.85)
# Bücherwand: vier Regalböden je 0,875 m, Buchrücken mit Goldstreifen
c=np.ones((N,N,3))*np.array([.030,.020,.014]); h=np.zeros((N,N))-1.5; ro=np.full((N,N),.7); FB=[(.30,.055,.045),(.06,.12,.09),(.055,.075,.17),(.24,.14,.07),(.38,.28,.16),(.12,.07,.045),(.17,.05,.13),(.045,.045,.05),(.33,.22,.06)]
for j in range(4):
    y0,y1=j*N//4,(j+1)*N//4; brett=y1-int(N*.022); c[brett:y1]=np.array([.13,.075,.042])*(.8+.4*r.random((y1-brett,1,1))); h[brett:y1]=1.6
    x=0
    while x<N-6:
        w=int(r.integers(13,38)); w=min(w,N-x); g=int(r.uniform(.60,.90)*(brett-y0))
        if r.random()<.05: x+=w; continue
        f=np.array(FB[r.integers(0,len(FB))])*r.uniform(.7,1.25); q=np.linspace(-1,1,w); sh=(1-.45*q**2)[None,:,None]; t=brett-g; c[t:brett,x:x+w]=f*sh; h[t:brett,x:x+w]=(.9*np.sqrt(np.clip(1-q**2,0,1)))[None]+r.uniform(-.25,.25); ro[t:brett,x:x+w]=.45
        for k in((.10,.13,.20) if r.random()<.6 else (.16,.82,.86)): yk=t+int(g*k); c[yk:yk+3,x+1:x+w-1]=np.array([.62,.44,.14])*sh[0][1:w-1]; ro[yk:yk+3,x:x+w]=.25
        if w>20 and r.random()<.7: a,b=t+int(g*.34),t+int(g*.52); c[a:b,x+3:x+w-3]=np.array([.50,.36,.15])*.8*sh[0][3:w-3]
        x+=w
d=noise(5,5,3021); save('kx_buch',np.clip(c*(.75+.5*d)[...,None],0,1),h,ro,8)
# Knochenwand: Reihen aus Schädeln und Knochenköpfen
c=np.ones((N,N,3))*np.array([.035,.028,.022]); h=np.zeros((N,N))-2.; KNO=np.array([.52,.45,.33])
def kugel(cx,cy,rx,ry,f,hh=2.):
    for ox in(-N,0,N):
        for oy in(-N,0,N):
            x0,x1=max(0,int(cx+ox-rx)),min(N,int(cx+ox+rx)+1); y0,y1=max(0,int(cy+oy-ry)),min(N,int(cy+oy+ry)+1)
            if x0>=x1 or y0>=y1: continue
            Y,X=np.mgrid[y0:y1,x0:x1]; q=((X-cx-ox)/rx)**2+((Y-cy-oy)/ry)**2; m=q<1; z=np.sqrt(np.clip(1-q,0,1)); s=c[y0:y1,x0:x1]; s[m]=(f*(.35+.75*z)[...,None])[m]; t=h[y0:y1,x0:x1]; t[m]=(hh*z-.4)[m]
def dunkel(cx,cy,rx,ry): cv2.ellipse(c,(int(cx)%N,int(cy)%N),(int(rx),int(ry)),0,0,360,(.022,.017,.013),-1,cv2.LINE_AA); cv2.ellipse(h,(int(cx)%N,int(cy)%N),(int(rx),int(ry)),0,0,360,-1.6,-1,cv2.LINE_AA)
for j in range(4):
    y=j*256
    for i in range(16):   # Knochenköpfe in zwei Reihen
        for k in(0,1): f=KNO*r.uniform(.75,1.12); kugel(i*64+32*k,y+30+k*50,25,23,f); kugel(i*64+32*k-13,y+26+k*50,14,14,f*1.05); kugel(i*64+32*k+13,y+26+k*50,14,14,f*1.05)
    for i in range(8):
        X=i*128+(j%2)*64+32; f=KNO*r.uniform(.85,1.2); kugel(X,y+165,54,58,f,2.8); kugel(X,y+208,34,30,f*.95,2.2); [dunkel(X+q*21,y+178,14,15) for q in(-1,1)]; dunkel(X,y+200,6,9); [dunkel(X+q*9,y+222,2,9) for q in(-2,-1,0,1,2)]
d=noise(6,6,3031); save('kx_knochen',np.clip(c*(.62+.62*d)[...,None],0,1),h,np.full((N,N),.75),9)
# Kürbishaut: Rippen laufen in v-Richtung
u=np.abs(np.sin(xx*N/N*math.pi*4)) if xx.max()<2 else np.abs(np.sin(xx/N*math.pi*4)); d=noise(6,6,3041); e=noise(40,3,3042); c=np.array([.80,.27,.035])*(.55+.5*u**.5)[...,None]*(.80+.35*d)[...,None]; c+=ss(e,.68,.85)[...,None]*np.array([.12,.09,.02]); save('kx_kuerbis',np.clip(c,0,1),1.2*u+.1*e,np.clip(.42+.2*(d-.5),.1,1),6)
# Wandstoff: dunkles Damastmuster in Grün und Bordeaux
def damast(n,f0,f1,seed):
    X=(xx if xx.max()<2 else xx/N)*4; Y=(yy if yy.max()<2 else yy/N)*2; o=np.floor(Y*2)%2; a=((X+o*.5)%1-.5)*2; b=((Y*2)%1-.5)*2; R_=np.hypot(a*1.25,b); t=np.arctan2(b,a*1.25); m=ss(.62+.20*np.cos(6*t)-R_,-.02,.04)-ss(.42+.13*np.cos(6*t+math.pi)-R_,-.02,.04)*.75+ss(.17-R_,-.02,.03); ra=ss(np.abs(np.abs(a)+np.abs(b)-.97),.05,.02) if False else 1-ss(np.abs(np.abs(a)+np.abs(b)-1.),.02,.05); m=np.clip(m+.8*ra,0,1); d=noise(4,6,seed); w=noise(220,2,seed+1); c=(np.array(f0)*(1-m)[...,None]+np.array(f1)*m[...,None])*(.78+.4*d)[...,None]*(.92+.16*w)[...,None]; save(n,np.clip(c,0,1),.3*m+.1*w,np.clip(.8-.38*m,.1,1),4)
damast('kx_samt',(.115,.020,.032),(.24,.085,.045),3051)
import glob; S=[cv2.resize(cv2.imread(f),(420,420)) for f in sorted(glob.glob(T+'kx_*/1k/*diff*'))]; S+=[S[0]*0]*((-len(S))%4); cv2.imwrite('s.jpg',np.vstack([np.hstack(S[i:i+4]) for i in range(0,len(S),4)]))
# Fliegender Teppich: Medaillon, Ranken, Bordüre (eigenes Muster), Seitenverhältnis über UV 0..1
w,h=N,N; X=(xx if xx.max()<2 else xx/N); Y=(yy if yy.max()<2 else yy/N); u=(X-.5)*2; v=(Y-.5)*2; c=np.ones((N,N,3))*np.array([.30,.016,.045]); au=np.abs(u); av=np.abs(v); bd=np.minimum((1-au)*.95,(1-av)*1.55); G=np.array([.72,.47,.12]); B2=np.array([.03,.10,.22]); K2=np.array([.75,.66,.48])
band=(bd<.20); c[band]=B2; q=(np.sin((np.where((1-au)*.95<(1-av)*1.55,v*1.55,u*.95))*math.pi*13)>.15)&(bd>.06)&(bd<.15); c[q]=G; [c.__setitem__((bd>a)&(bd<b),k) for a,b,k in((.0,.025,G),(.185,.215,G),(.23,.25,K2))]
R_=np.hypot(u*.95,v*1.55*.72); t=np.arctan2(v*1.55*.72,u*.95)
for r0,am,nn,k in((.62,.07,16,B2),(.55,.07,16,G),(.50,.07,16,np.array([.42,.03,.05])),(.36,.10,8,K2),(.31,.10,8,B2),(.17,.05,8,G),(.10,.0,1,np.array([.42,.03,.05]))): c[(R_<r0+am*np.cos(nn*t))&~band]=k
for sx in(-1,1):
    for sy in(-1,1): r1=np.hypot((u-sx*.80)*.95,(v-sy*.87)*1.55*.72); t1=np.arctan2((v-sy*.87),(u-sx*.80)); c[(r1<.26+.05*np.cos(8*t1))&(bd>.25)]=G; c[(r1<.21+.05*np.cos(8*t1))&(bd>.25)]=B2; c[(r1<.08)&(bd>.25)]=K2
w_=noise(240,2,3061); d=noise(5,5,3062); save('kx_teppichm',np.clip(c*(.80+.3*d)[...,None]*(.80+.4*w_)[...,None],0,1),.5*w_,np.full((N,N),.9),5)
