# Eigene Studio-Texturen: Mondstaub, Sternenhimmel, Wüste, Kulissenfels, Froschhaut, Miniaturfassaden, Samt, Goldfolie, Farbbretter
src=open('/home/claude/park/tex_p.py').read(); exec(src[:src.index("lack('px_rot'")])
xx,yy=np.meshgrid(np.arange(N)/N,np.arange(N)/N); lp=lambda a,s:cv2.GaussianBlur(np.pad(a.astype('f'),128,'wrap'),(0,0),s)[128:-128,128:-128]
# Mond: feiner grauer Staub, viele kleine Einschläge
h=.5*noise(5,7,1001)+.12*noise(120,3,1002); r=np.random.default_rng(3)
for i in range(420):
    R=r.choice([4,6,9,14,22,34],p=[.34,.26,.2,.12,.06,.02]); cx,cy=r.integers(0,N,2); g=np.arange(-int(R*2),int(R*2)+1); X,Y=np.meshgrid(g,g); d=np.hypot(X,Y)/R; k=np.where(d<1,-(1-d*d)*.9,0)+.35*np.exp(-((d-1.08)/.22)**2); ix=((cy+g)%N)[:,None]; iy=((cx+g)%N)[None,:]; h[ix,iy]+=k*R*.0038
a=noise(3,6,1003); sh=np.clip((h-lp(h,14))*3.2,-.35,.35); c=(np.array([.46,.45,.44])*(.80+.34*a[...,None])+sh[...,None]*.42); save('gx_mond',c,h*1.0,.93+0*h,14)
# Sternenhimmel als Studiowand: fast schwarz, Sterne, zarter Nebel, Stoffnähte
c=np.array([.012,.014,.030])+np.array([.055,.030,.085])*ss(noise(3,6,1011),.52,.95)[...,None]+np.array([.015,.045,.075])*ss(noise(4,6,1012),.55,.95)[...,None]
for i in range(900):
    s=r.choice([1,1,1,2,3],p=[.4,.25,.2,.12,.03]); p=(int(r.integers(4,N-4)),int(r.integers(4,N-4))); col=np.array([[1,1,1],[1,.86,.7],[.75,.86,1]][r.integers(0,3)])*r.uniform(.35,1.); cv2.circle(c,p,s-1,col.tolist(),-1,cv2.LINE_AA)
    if s==3: [cv2.line(c,(p[0]-7*dx,p[1]-7*dy),(p[0]+7*dx,p[1]+7*dy),(col*.6).tolist(),1,cv2.LINE_AA) for dx,dy in((1,0),(0,1))]
f=np.zeros((N,N),'f'); f[:,:2]=1; f[:,N//2:N//2+2]=1; c*=1-.5*lp(f,1.2)[...,None]; save('gx_sterne',c,-.1*f+.02*noise(200,1,1013),.88+0*f,5)
# Wüste: festgefahrener Sand mit Spuren und Kieseln
h=.5*noise(6,6,1021)+.2*noise(60,4,1022); a=noise(3,6,1023); c=np.array([.62,.44,.27])*(.74+.40*a[...,None])*(.86+.24*noise(90,3,1024)[...,None])
for i in range(700):
    R=int(r.integers(2,6)); p=(int(r.integers(8,N-8)),int(r.integers(8,N-8))); g=r.uniform(.7,1.25); cv2.ellipse(c,p,(R,max(1,R-1)),float(r.uniform(0,180)),0,360,(np.array([.52,.40,.29])*g).tolist(),-1,cv2.LINE_AA); cv2.circle(h,p,R,float(h[p[1],p[0]]+.10),-1,cv2.LINE_AA)
for q in(230,330,700,800): t=np.exp(-((np.abs(((yy*N-q-14*np.sin(xx*2*np.pi))+N/2)%N-N/2))/26)**4); c*=1-.13*t[...,None]; h-=.05*t+.03*t*(np.sin(xx*2*np.pi*44)>0)
save('gx_sand',c,h,.95+0*h,7)
# Kulissenfels: Schichten in Rot und Ocker, von Hand bemalt
w=noise(4,6,1031); q=(yy*9+w*2.2)%1; band=noise(5,3,1032)[:,:1]*0+np.interp((yy*9+w*2.2)%9,np.arange(10),np.append(np.random.default_rng(5).random(9),0.2)); ri=ss(np.abs(q-.5),.40,.5); n1=noise(9,6,1033); c=(np.array([.58,.27,.13])*(1-band[...,None])+np.array([.74,.49,.27])*band[...,None])*(.72+.5*n1[...,None]); c*=1-.38*ri[...,None]; save('gx_fels',c,.35*n1-.35*ri+.1*noise(50,4,1034),.9+0*w,9)
# Froschhaut: Warzen, Flecken; Bauch heller; Zunge
def haut(n,c0,c1,seed,wz=260,hoch=1.):
    h=.12*noise(30,4,seed); m=ss(noise(5,5,seed+1),.52,.60); rr=np.random.default_rng(seed); W=np.zeros((N,N))
    for i in range(wz):
        R=rr.uniform(5,20); cx,cy=rr.integers(0,N,2); g=np.arange(-int(R*1.5),int(R*1.5)+1); X,Y=np.meshgrid(g,g); k=np.clip(1-(X*X+Y*Y)/R**2,0,1)**.7; ix=((cy+g)%N)[:,None]; iy=((cx+g)%N)[None,:]; W[ix,iy]=np.maximum(W[ix,iy],k*R/20)
    c=np.array(c0)*(1-m[...,None])+np.array(c1)*m[...,None]; c=c*(.78+.36*noise(8,6,seed+2)[...,None])*(1+.30*W[...,None])*(1-.4*ss(lp(W,5)-W,.0,.25)[...,None]); save(n,c,h+W*.8*hoch,.42-.12*W+.15*noise(20,4,seed+3),8)
haut('gx_frosch',(.13,.36,.08),(.05,.17,.055),1041); haut('gx_bauch',(.72,.66,.36),(.60,.55,.26),1051,90,.6); haut('gx_zunge',(.70,.16,.20),(.58,.10,.15),1061,420,.35)
# Miniaturfassaden: Fensterraster mit einzelnen erleuchteten Scheiben
def haus(n,wand,nx,ny,seed,fw,fh,licht=.35,sims=True):
    rr=np.random.default_rng(seed); c=np.ones((N,N,3))*np.array(wand)*(.80+.3*noise(6,6,seed)[...,None]); h=np.zeros((N,N)); ro=np.full((N,N),.85); W,H=N/nx,N/ny
    for j in range(ny):
        for i in range(nx):
            x0,x1=int((i+.5-fw/2)*W),int((i+.5+fw/2)*W); y0,y1=int((j+.5-fh/2)*H),int((j+.5+fh/2)*H); an=rr.random()<licht; col=np.array([1.,.74,.36])*rr.uniform(.7,1.1) if an else np.array([.05,.075,.10])*rr.uniform(.6,1.6); c[y0-4:y1+4,x0-4:x1+4]=np.array(wand)*1.25+.05; g=np.linspace(1.15,.75,y1-y0)[:,None,None]; c[y0:y1,x0:x1]=col*g; c[(y0+y1)//2-1:(y0+y1)//2+2,x0:x1]*=.35; h[y0:y1,x0:x1]=-.5; ro[y0:y1,x0:x1]=.18
        if sims: y=int(j*H); c[y:y+7]*=1.18; h[y:y+7]+=.35; c[y+7:y+11]*=.6
    save(n,c,lp(h,1.2),ro,3)
haus('gx_haus1',(.46,.20,.13),6,7,1071,.5,.6); haus('gx_haus2',(.50,.47,.40),5,8,1081,.72,.5,.4); haus('gx_haus3',(.15,.26,.33),8,9,1091,.6,.62,.5)
# Samt, roter Teppich, Goldfolie
f=noise(220,2,1101); w=noise(3,4,1102); c=np.array([.40,.02,.03])*(.55+.9*w[...,None])*(.8+.4*f[...,None]); save('gx_samt',c,.2*f,.92+0*f,4); c=np.array([.52,.03,.035])*(.72+.5*f[...,None])*(.85+.25*noise(5,5,1103)[...,None]); c[:int(N*.0)]=0; save('gx_rteppich',c,.3*f,.95+0*f,5)
k=noise(14,5,1111); e=np.abs(k-.5); fa=ss(.045-e,0,.045); c=np.array([.92,.62,.20])*(.55+.75*noise(9,6,1112)[...,None])*(1-.35*fa[...,None]); save('gx_folie',c,.9*k-.3*fa,.24+.25*fa,9)
# Farbbretter aus der verwitterten Bohlenwand
B=lambda n,k:cv2.imread(f'{T}{n}/1k/{n}_{k}_1k.jpg',cv2.IMREAD_COLOR)
for n,s,col in(('gx_brettr','distressed_painted_planks',(.50,.10,.07)),('gx_brettg','distressed_painted_planks',(.13,.27,.20)),('gx_brettb','distressed_painted_planks',(.16,.34,.42)),('gx_brettw','distressed_painted_planks',(.70,.66,.56)),('gx_sperr','plywood',(.56,.42,.27))):
    d=B(s,'diff').astype('f')/255; l=d.mean(2); q=l/np.percentile(l,80); sat=(d.max(2)-d.min(2)); holz=ss(.62-q,0,.25)[...,None]; c=np.array(col)*np.clip(q,0,1.15)[...,None]*(1-holz)+np.array([.30,.21,.14])*np.clip(q*1.5,0,1.1)[...,None]*holz; dd=f'{T}{n}/1k'; os.makedirs(dd,exist_ok=True); cv2.imwrite(f'{dd}/{n}_diff_1k.jpg',(np.clip(c,0,1)*255).astype(np.uint8)[...,::-1],[1,94]); [cv2.imwrite(f'{dd}/{n}_{k}_1k.jpg',B(s,k)) for k in('nor_gl','rough')]
import glob; S=[cv2.resize(cv2.imread(f),(300,300)) for f in sorted(glob.glob(T+'gx_*/1k/*diff*'))]; S+=[S[0]*0]*((-len(S))%6); cv2.imwrite('s.jpg',np.vstack([np.hstack(S[i:i+6]) for i in range(0,len(S),6)]))
