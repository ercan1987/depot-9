# Eigene Hafen-Texturen: Containerblech in Reedereifarben, Schiffslack, Decksfarbe, Dockbeton mit Algen, Steganstrich
src=open('/home/claude/park/tex_p.py').read(); exec(src[:src.index("lack('px_rot'")])
lack('hx_rumpf',(.05,.155,.33),201,-2.0); lack('hx_unter',(.40,.055,.035),221,-1.9); lack('hx_deck',(.085,.235,.185),241,-2.0); lack('hx_weiss',(.80,.80,.76),261,-2.6); lack('hx_orange',(.86,.23,.03),281,-2.4); lack('hx_kran',(.90,.62,.05),301,-3.0); lack('hx_blau',(.05,.24,.50),321,-1.3); lack('hx_grau',(.33,.36,.38),341,-1.2); lack('hx_uboot',(.88,.66,.06),361,-2.6); lack('hx_ltrot',(.70,.07,.05),381,-2.8)
# Containerblech: Trapezprofil, Lack, Roststreifen von den Ecken
def container(n,col,seed):
    x=(np.arange(N)/N*8)%1; prof=np.interp(x,[0,.10,.40,.50,.90,1.],[0,1,1,0,0,0]) ; h=np.tile(prof,(N,1)); a=noise(5,7,seed); b=noise(40,4,seed+2); y=np.linspace(0,1,N)[:,None]; m=a*.6+b*.4+.10*ss(np.abs(y-.5),.36,.5); k=ss(m,.655,.70); run=cv2.blur(k.astype('f'),(3,201),borderType=cv2.BORDER_REPLICATE)
    c=np.array(col)*(.80+.34*noise(3,5,seed+3)[...,None]); c=c*(1-.30*(ss(np.abs(np.gradient(h,axis=1))*60,.2,.9))[...,None]); c=c*(1-.42*np.clip(run*1.8,0,1)[...,None])+np.array([.26,.12,.05])*.42*np.clip(run*1.8,0,1)[...,None]; c=c*(1-k[...,None])+rust(seed+5)*k[...,None]
    g=noise(6,6,seed+9)[...,None]; c*=.80+.28*g; sal=ss(noise(9,6,seed+12),.70,.9)[...,None]; c=c*(1-.28*sal)+np.array([.75,.74,.70])*.28*sal; save(n,c,h*.9+.02*b,.42+.4*k+.12*g[...,0],16)
for i,(n,c) in enumerate(dict(cr=(.56,.075,.04),cb=(.04,.17,.38),cg=(.06,.27,.15),co=(.76,.27,.04),cw=(.72,.71,.66),ct=(.05,.36,.38),cp=(.36,.10,.24)).items()): container('hx_'+n,c,401+i*20)
# Dockbeton: Gussfugen, Wasserlinien, Algen
def dock(n,seed):
    a=noise(4,7,seed); b=noise(32,5,seed+1); y=np.linspace(0,1,N)[:,None]; base=np.array([.40,.385,.355])*(.72+.5*a[...,None])*(.86+.24*b[...,None]); st=cv2.blur(noise(48,3,seed+2).astype('f'),(1,241)); st=(st-st.min())/(st.max()-st.min()); al=ss(st*.7+.3*noise(6,5,seed+3),.50,.78)[...,None]; c=base*(1-.55*al)+np.array([.10,.15,.075])*.55*al; ro=ss(noise(5,6,seed+6),.72,.86)[...,None]; c=c*(1-.35*ro)+np.array([.28,.15,.07])*.35*ro
    f=np.zeros((N,N)); f[:4]=1; f[N//2:N//2+3]=1; f[:, :4]=1; f=cv2.GaussianBlur(f.astype('f'),(0,0),1.2)[...,None]; c*=1-.55*f; po=(noise(150,2,seed+8)>.86)[...,None]; c=np.where(po,c*.72,c); save(n,c,.35*b-.6*f[...,0]-.12*po[...,0],.86-.35*al[...,0],7)
dock('hx_dock',601)
# Zebra: Warnmarkierung
xx,yy=np.meshgrid(np.arange(N)/N,np.arange(N)/N); z=((xx+yy)*4)%1; m=ss(z,.0,.02)*(1-ss(z,.5,.52)); w=noise(5,6,701)[...,None]; ab=ss(noise(24,5,703)*.5+noise(5,5,704)*.5,.60,.70)[...,None]; c=(np.array([.88,.60,.04])*m[...,None]+np.array([.035,.035,.04])*(1-m[...,None]))*(.7+.4*w); c=c*(1-ab)+np.array([.36,.35,.33])*ab*(.7+.4*w); save('hx_zebra',c,.03*ab[...,0],.6+.25*ab[...,0],8)
import glob; S=[cv2.resize(cv2.imread(f),(240,240)) for f in sorted(glob.glob(T+'hx_*/1k/*diff*'))]; S+=[S[0]*0]*((-len(S))%7); cv2.imwrite('s.jpg',np.vstack([np.hstack(S[i:i+7]) for i in range(0,len(S),7)]))
