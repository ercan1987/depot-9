# Eigene Winter-Texturen: Neuschnee, gewalzte Piste, Eis, Gletscherwand, Blockhaus, Schindeln, Kupfer + Geländemaske und Geländefarbe
src=open('/home/claude/park/tex_p.py').read(); exec(src[:src.index("lack('px_rot'")])
xx,yy=np.meshgrid(np.arange(N)/N,np.arange(N)/N); lp=lambda a,s:cv2.GaussianBlur(np.pad(a.astype('f'),128,'wrap'),(0,0),s)[128:-128,128:-128]
col=lambda c,k:np.array(c)*k[...,None]
# Neuschnee: weiche Wellen, feines Korn, einzelne Klümpchen
h=.55*noise(4,5,2001)+.22*noise(14,4,2002)+.06*noise(170,2,2003); r=np.random.default_rng(4)
for i in range(260): cv2.circle(h,(int(r.integers(6,N-6)),int(r.integers(6,N-6))),int(r.integers(2,6)),float(r.uniform(.42,.72)),-1,cv2.LINE_AA)
h=lp(h,1.3); sh=np.clip((h-lp(h,18))*2.2,-.25,.2); save('wx_schnee',col((.90,.93,.97),.93+.05*noise(6,5,2004)+.10*sh),h,.72+.12*noise(60,3,2005),6)
# Piste: Cordrillen der Pistenraupe (Kachel 3 m, 32 Rillen), Spurstöße, Krümel
p=(xx*32)%1; ri=np.clip(1.25-np.abs(p-.5)*3.0,0,1); st_=ss(np.abs((xx*1.)%1-.5),.488,.497); h=.55*lp(ri*(.80+.35*noise(40,3,2011)),1.)+.10*noise(5,5,2012)-.35*st_
for i in range(420): cv2.circle(h,(int(r.integers(4,N-4)),int(r.integers(4,N-4))),int(r.integers(1,4)),float(r.uniform(.45,.75)),-1,cv2.LINE_AA)
sh=np.clip((h-lp(h,10)),-.4,.3); save('wx_piste',col((.88,.915,.96),.90+.05*noise(5,5,2013)+.16*sh),h,.66+.1*noise(50,3,2014),7)
# Eis: dunkles Blau, weiße Risse, Schneereste
def risse(n,sd,b=.05):
    r=np.random.default_rng(sd); P=r.random((n,2)); d1=np.full((N,N),9.,'f'); d2=d1.copy()
    for a,b_ in P:
        for ox in(-1,0,1):
            for oy in(-1,0,1): d=np.hypot(xx-a-ox,yy-b_-oy).astype('f'); m=d<d1; d2=np.where(m,d1,np.minimum(d2,d)); d1=np.where(m,d,d1)
    return d2-d1
wa=noise(6,5,2021); k1=np.exp(-(risse(14,5)/.0035)**1); k2=np.exp(-(risse(60,6)/.0016)**1)*(noise(4,3,2022)>.5); bl=np.clip((noise(38,3,2023)-.70)/.1,0,1); sn=ss(noise(5,6,2024),.60,.74); wh=np.clip(.75*k1+.5*k2+.25*bl,0,1)
c=col((.19,.40,.56),.62+.75*wa)*(1-wh[...,None]*.75)+np.array([.80,.90,.96])*wh[...,None]*.75; c=c*(1-sn[...,None]*.7)+np.array([.86,.90,.95])*sn[...,None]*.7; save('wx_eis',c,.25*wa-.25*k1+.25*sn,.10+.55*sn+.25*wh,2.5)
# Gletscherwand: blaue Schichten, senkrechte Schmelzrillen
b=np.interp((yy*7+.8*noise(4,5,2031))%7,np.arange(8),[.2,.8,.4,.95,.3,.7,.5,.2]); v=noise(9,5,2032); vr=lp(noise(40,2,2033),2.); m=np.clip(.55*b+.45*v,0,1); c=np.array([.16,.42,.62])*(1-m[...,None])+np.array([.72,.88,.96])*m[...,None]; kr=np.exp(-(risse(22,8)/.004)); c=c*(1-.35*kr[...,None]); save('wx_gletscher',c,.8*v+.25*vr-.4*kr,.26+.35*m,9)
# Blockhaus: runde Stämme mit Fugen; Schindeln; Kupfer mit Patina
B=lambda n,k:cv2.imread(f'{T}{n}/1k/{n}_{k}_1k.jpg',cv2.IMREAD_COLOR)
n_=8; q=(yy*n_)%1; prof=np.sqrt(np.clip(1-(2*q-1)**2,0,1)); i_=np.floor(yy*n_); f=noise(3,3,2041); fa=np.zeros((N,N),'f'); g=np.random.default_rng(5)
for j in range(n_): z=cv2.resize(g.random((24,5)).astype('f'),(N,N//n_),interpolation=cv2.INTER_CUBIC) if False else cv2.resize(g.random((40,6)).astype('f'),(N,N//n_),interpolation=cv2.INTER_CUBIC); fa[j*N//n_:(j+1)*N//n_]=z
to=np.array([g.uniform(.8,1.15) for _ in range(n_)])[i_.astype(int)]; c=np.array([.40,.225,.115])*((.62+.55*fa)*to*(.30+.80*prof))[...,None]; ast=np.zeros((N,N),'f')
for j in range(26): cv2.ellipse(ast,(int(g.integers(20,N-20)),int((g.integers(0,n_)+.5)*N/n_+g.integers(-16,16))),(int(g.integers(6,13)),int(g.integers(4,8))),0,0,360,1.,-1,cv2.LINE_AA)
c=c*(1-.5*lp(ast,1.2)[...,None]); save('wx_block',c,1.1*prof+.10*fa,.72+.15*fa,13)
zl=10; j=np.floor(yy*zl); u=xx*9+.5*(j%2)+.12*np.sin(j*7.); i2=np.floor(u); hsh=np.modf(np.sin(i2*12.9+j*78.2)*43758.5)[0]; hsh=np.abs(hsh); q=(yy*zl)%1; ed=np.minimum(u%1,1-u%1); c=np.array([.34,.27,.22])*((.6+.6*hsh)*(.75+.4*noise(70,2,2051))*(1-.55*np.exp(-(q/.10)**2)))[...,None]; c=c*(1-.6*np.exp(-(ed/.03)**2))[...,None]; save('wx_schindel',c,.7*q+.3*hsh-.5*np.exp(-(ed/.03)**2),.85+0*q,8)
a=noise(5,6,2061); pa=ss(a,.45,.62); c=np.array([.45,.24,.14])*(1-pa[...,None])+np.array([.25,.52,.45])*pa[...,None]; save('wx_kupfer',c*(.8+.4*noise(20,4,2062))[...,None],.2*a,.45+.3*pa,3)
c=B('rock_face_03','diff').astype('f')[...,::-1]/255; l=c.mean(2,keepdims=True); c=l+(c-l)*.25; c=c*np.array([.92,.98,1.08])*.80; d_=f'{T}wx_fels/1k'; os.makedirs(d_,exist_ok=True); cv2.imwrite(f'{d_}/wx_fels_diff_1k.jpg',(np.clip(c,0,1)*255).astype(np.uint8)[...,::-1],[1,94]); [cv2.imwrite(f'{d_}/wx_fels_{k}_1k.jpg',B('rock_face_03',k)) for k in('nor_gl','rough')]
c=B('roof_planks','diff').astype('f')/255; c=c*np.array([.55,.62,.72]); d_=f'{T}wx_schalung/1k'; os.makedirs(d_,exist_ok=True); cv2.imwrite(f'{d_}/wx_schalung_diff_1k.jpg',(np.clip(c,0,1)*255).astype(np.uint8),[1,94]); [cv2.imwrite(f'{d_}/wx_schalung_{k}_1k.jpg',B('roof_planks',k)) for k in('nor_gl','rough')]
# Geländemaske 8 Pixel je Meter: R Piste, G Fels, B Eis; Farbe fürs Backen
from gelaende import PIS,FELS,EISM,RA
W8,H8=140*8,222*8; up=lambda a:cv2.resize(np.pad(a.T.astype('f'),0),(W8+8,H8+8),interpolation=cv2.INTER_CUBIC)[4:-4,4:-4]; g=np.random.default_rng(9); nz=cv2.GaussianBlur(g.random((H8,W8)).astype('f'),(0,0),5); nz=(nz-nz.mean())/nz.std(); n2=cv2.GaussianBlur(g.random((H8,W8)).astype('f'),(0,0),1.5); n2=(n2-n2.mean())/n2.std()
P_=np.clip(ss(up(PIS)+.10*nz,.42,.62),0,1); F_=np.clip(ss(up(FELS)+.12*nz+.10*n2,.42,.60),0,1); q1=cv2.GaussianBlur(g.random((H8,W8)).astype('f'),(0,0),sigmaX=26,sigmaY=11); q1=(q1-q1.mean())/q1.std(); q2=cv2.GaussianBlur(g.random((H8,W8)).astype('f'),(0,0),sigmaX=9,sigmaY=4); q2=(q2-q2.mean())/q2.std(); F_=F_*np.clip(ss(.75*q1+.55*q2+.25*n2,-.75,-.05),0,1); E_=np.clip(ss(up(EISM)+.14*nz,.40,.72),0,1); M=np.stack([P_,F_,E_],-1); cv2.imwrite('out/maske.png',(M*255+.5).astype(np.uint8)[...,::-1]); C=np.array([.88,.91,.95])*(1-F_[...,None])+np.array([.33,.345,.38])*(1+.16*np.clip(q2+n2,-2,2))[...,None]*F_[...,None]; C=C*(1-E_[...,None]*.8)+np.array([.35,.55,.68])*E_[...,None]*.8; os.makedirs(f'{T}wx_gelaende/1k',exist_ok=True); cv2.imwrite(f'{T}wx_gelaende/1k/wx_gelaende_diff_1k.jpg',(C[::-1]*255).astype(np.uint8)[...,::-1],[1,95])
import glob; S=[cv2.resize(cv2.imread(f),(300,300)) for f in sorted(glob.glob(T+'wx_*/1k/*diff*'))]; S+=[S[0]*0]*((-len(S))%6); cv2.imwrite('s.jpg',np.vstack([np.hstack(S[i:i+6]) for i in range(0,len(S),6)]))
