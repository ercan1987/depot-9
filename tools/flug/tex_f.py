# Eigene Flughafen-Texturen: Flugzeuglack mit Nietreihen, Aluminiumhaut, Flughafenteppich, Kabinenverkleidung
src=open('/home/claude/park/tex_p.py').read(); exec(src[:src.index("lack('px_rot'")])
xx,yy=np.meshgrid(np.arange(N)/N,np.arange(N)/N)
def haut(n,col,seed,ab=.0,rau=.32,stoss=(2,2),schmutz=.18):
    """Beplankung: Stöße, Nieten, Schlieren, etwas Schmutz"""
    a=noise(4,6,seed); b=noise(30,4,seed+1); f=np.zeros((N,N)); 
    for i in range(stoss[0]): f[int(i*N/stoss[0]):int(i*N/stoss[0])+3]=1
    for i in range(stoss[1]): f[:,int(i*N/stoss[1]):int(i*N/stoss[1])+3]=1
    f=cv2.GaussianBlur(f.astype('f'),(0,0),.9); niet=np.zeros((N,N),'f'); st=N//42
    for i in range(stoss[0]):
        for d in(-9,11): [cv2.circle(niet,(int(k*st+st/2),int((i*N/stoss[0]+d)%N)),2,1,-1,cv2.LINE_AA) for k in range(42)]
    for i in range(stoss[1]):
        for d in(-9,11): [cv2.circle(niet,(int((i*N/stoss[1]+d)%N),int(k*st+st/2)),2,1,-1,cv2.LINE_AA) for k in range(42)]
    run=cv2.blur(noise(60,3,seed+3).astype('f'),(3,181)); run=(run-run.min())/(run.max()-run.min()); s=ss(run*.6+a*.4,.45,.85)[...,None]
    c=np.array(col)*(.90+.14*a[...,None]); c=c*(1-schmutz*s)+np.array([.20,.17,.13])*schmutz*.6*s; c*=1-.42*f[...,None]; c*=1-.16*niet[...,None]; m=ss(b*.5+noise(7,6,seed+5)*.5,.80,.84)[...,None]*ab; c=c*(1-m)+np.array([.46,.46,.45])*m; save(n,c,-.35*f+.10*niet+.01*b,rau+.25*s[...,0]+.12*b,6)
haut('fx_weiss',(.83,.83,.80),901,.0,.28); haut('fx_blau',(.03,.20,.36),911,.5,.30); haut('fx_rot',(.72,.09,.05),921,.4,.30); haut('fx_grau',(.46,.48,.50),931,.3,.42,(3,3),.3); haut('fx_alu',(.60,.62,.64),941,.0,.36,(4,1),.25)
# Teppich: Bodennebel-Muster aus versetzten Bögen
c=np.zeros((N,N,3)); base=np.array([.050,.085,.16]); g1=np.array([.10,.26,.36]); g2=np.array([.72,.30,.08]); c[:]=base; q=N//4
for j in range(-1,5):
    for i in range(-1,5):
        cx=int(i*q+(q//2 if j%2 else 0)); cy=int(j*q+q//2); im=np.zeros((N,N),'f'); [cv2.ellipse(im,(cx,cy),(int(q*r),int(q*r)),0,180,360,1,int(q*.045),cv2.LINE_AA) for r in(.18,.30,.42)]; c=c*(1-im[...,None])+(g2 if (i+2*j)%5==0 else g1)*im[...,None]
fl=noise(180,2,951)[...,None]; tr=noise(4,5,953)[...,None]; c=c*(.62+.6*fl)*(.75+.4*tr); save('fx_teppich',c,.25*fl[...,0],np.full((N,N),.95),5)
a=noise(3,5,961)[...,None]; f=np.zeros((N,N),'f'); f[:,:4]=1; f[:,N//2:N//2+3]=1; f[int(N*.62):int(N*.62)+3]=1; f=cv2.GaussianBlur(f,(0,0),1.); c=np.array([.74,.71,.64])*(.88+.18*a); c*=1-.4*f[...,None]; save('fx_kabine',c,-.3*f,.5+.1*a[...,0],5)
import glob; S=[cv2.resize(cv2.imread(f),(300,300)) for f in sorted(glob.glob(T+'fx_*/1k/*diff*'))]; S+=[S[0]*0]*((-len(S))%4); cv2.imwrite('s.jpg',np.vstack([np.hstack(S[i:i+4]) for i in range(0,len(S),4)]))
