# Texturen der Stadt: Lagen für zwei Textur-Arrays. a = Farbe + Glasmaske, n = Normale xy, Rauheit, Leuchtmaske
import cv2,numpy as np,os,json,math
T='/home/claude/dl/tex/'; N=512; LAG=[]
def tex(n,rep=1,size=N):
    a=cv2.imread(f'{T}{n}/1k/{n}_diff_1k.jpg'); r=cv2.imread(f'{T}{n}/1k/{n}_rough_1k.jpg',0); g=cv2.imread(f'{T}{n}/1k/{n}_nor_gl_1k.jpg')
    k=size//rep; f=lambda x:np.tile(cv2.resize(x,(k,k),interpolation=cv2.INTER_AREA),(rep,rep)+(1,)*(x.ndim-2)); return f(a)[...,::-1].astype('f')/255,f(r).astype('f')/255,f(g)[...,::-1].astype('f')/255
def grund(n,col=None,rep=1,sat=1.,gain=1.,ziel=None):
    a,r,g=tex(n,rep); a=a**2.2; l=a.mean(2,keepdims=True); a=l+(a-l)*sat
    if ziel is not None: a=a/a.mean((0,1))*np.array(ziel,'f')
    if col is not None: a=a*np.array(col,'f')
    return dict(a=np.clip(a*gain,0,1),r=r,n=g[...,:2]*2-1,m=np.zeros((N,N),'f'),e=np.zeros((N,N),'f'))
def noise(cells,seed,octs=4):
    r=np.random.default_rng(seed); y=np.zeros((N,N),'f'); w=0
    for o in range(octs):
        c=cells*2**o
        if c>N: break
        g=r.random((c,c)).astype('f'); g=np.pad(g,((0,2),(0,2)),'wrap'); x=np.arange(N)*c/N; i=x.astype(int); f=(x-i); f=f*f*(3-2*f); A=g[i][:,i]*(1-f)[None]+g[i][:,i+1]*f[None]; B=g[i+1][:,i]*(1-f)[None]+g[i+1][:,i+1]*f[None]; y+=(A*(1-f)[:,None]+B*f[:,None])*.5**o; w+=.5**o
    return y/w
def normal(h,k): gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; l=np.sqrt(gx*gx+gy*gy+1); return np.stack([-gx/l,gy/l],2)
def lage(name,d,schmutz=0.): 
    if schmutz: q=noise(4,len(LAG)+9)[...,None]; d['a']=d['a']*(1-schmutz*.55*np.clip(q*1.6-.4,0,1))
    LAG.append(name); a=np.dstack([np.clip(d['a'],0,1)**(1/2.2),d['m']]); n=np.dstack([np.clip(d['n']*.5+.5,0,1),np.clip(d['r'],0,1),d['e']]); cv2.imwrite(f'tex/{name}_a.png',(a[...,[2,1,0,3]]*255+.5).astype(np.uint8)); cv2.imwrite(f'tex/{name}_n.png',(cv2.resize(n.astype('f'),(256,256),interpolation=cv2.INTER_AREA)[...,[2,1,0,3]]*255+.5).astype(np.uint8))
def rect(im,x0,y0,x1,y1,v,k=None):   # Koordinaten 0..1, y von oben
    a,b,c,d=[int(round(q*N)) for q in(x0,y0,x1,y1)]
    if k is None: im[b:d,a:c]=v
    else: im[b:d,a:c]=im[b:d,a:c]*(1-k)+np.array(v)*k
# ---- Fassadenkachel: 2 Achsen x 2 Geschosse (6,4 x 6,8 m)
def fassade(name,wand,w=.36,h=.56,y=.20,rahmen=(.85,.84,.80),sturz=(.75,.70,.62),bank=(.75,.70,.62),teil=(1,1),bogen=False,gurt=None,tief=.55,seed=1,vorh=True,lis=0.,klima=.0):
    d=wand; H=np.full((N,N),.8,'f'); r=np.random.default_rng(seed)
    a,m,e,ro=d['a'].copy(),d['m'],d['e'],d['r'].copy()
    if gurt is not None:
        for f in(0,1): rect(a,0,f*.5+.455,1,f*.5+.5,gurt); rect(H,0,f*.5+.455,1,f*.5+.5,1.)
    if lis:
        for x in(0.,.5): rect(a,x,0,x+lis,1,np.array(sturz)); rect(a,x+.5-lis,0,x+.5,1,np.array(sturz)); rect(H,x,0,x+lis,1,1.); rect(H,x+.5-lis,0,x+.5,1,1.)
    for by in(0,1):
        for bx in(0,1):
            cx=bx*.5+.25; x0,x1=cx-w*.25,cx+w*.25; y1=by*.5+.5*(1-y); y0=y1-h*.5; o=.012
            if sturz is not None: rect(a,x0-.025,y0-.035,x1+.025,y0,np.array(sturz)); rect(H,x0-.025,y0-.035,x1+.025,y0,.95)
            if bank is not None: rect(a,x0-.022,y1,x1+.022,y1+.022,np.array(bank)*1.05); rect(H,x0-.022,y1,x1+.022,y1+.022,1.)
            rect(H,x0,y0,x1,y1,.8-tief); rect(a,x0,y0,x1,y1,np.array(rahmen)); rect(ro,x0,y0,x1,y1,.6)
            nx,ny=teil; gw=(x1-x0-o*(nx+1))/nx; gh=(y1-y0-o*(ny+1))/ny
            for i in range(nx):
                for j in range(ny):
                    gx0=x0+o+i*(gw+o); gy0=y0+o+j*(gh+o); rect(a,gx0,gy0,gx0+gw,gy0+gh,(.045,.055,.065)); rect(m,gx0,gy0,gx0+gw,gy0+gh,1.); rect(H,gx0,gy0,gx0+gw,gy0+gh,.8-tief-.06); rect(ro,gx0,gy0,gx0+gw,gy0+gh,.08)
            if vorh and r.random()<.7:   # Rollo
                q=r.uniform(.15,.55)*(y1-y0); c=np.array([.62,.58,.50])*r.uniform(.7,1.1); rect(a,x0+o,y0+o,x1-o,y0+o+q,c,.8); rect(m,x0+o,y0+o,x1-o,y0+o+q,.35)
            if klima and r.random()<klima: rect(a,cx-.05,y1-.055,cx+.05,y1+.005,(.62,.62,.60)); rect(m,cx-.05,y1-.055,cx+.05,y1+.005,0.); rect(H,cx-.05,y1-.055,cx+.05,y1+.005,1.1); [rect(a,cx-.045,y1-.05+.012*k,cx+.045,y1-.045+.012*k,(.35,.35,.35)) for k in range(4)]
            # Laibungsschatten oben und an den Seiten
            sh=np.zeros((N,N),'f'); rect(sh,x0,y0,x1,y0+.03,1.); rect(sh,x0,y0,x0+.012,y1,.7); sh=cv2.GaussianBlur(sh,(9,9),3); a*=(1-.55*sh)[...,None]
            # Schmutzfahne unter der Bank
            f=np.zeros((N,N),'f'); rect(f,x0,y1+.022,x1,y1+.10,1.); f=cv2.GaussianBlur(f,(1,41),12)*noise(32,seed+bx+2*by,2); a*=(1-.35*f)[...,None]
    n=normal(cv2.GaussianBlur(H,(3,3),.8),5.); g=np.clip(d['n']*(1-m)[...,None]*.8+n,-1,1); d.update(a=a,n=g,r=ro); lage(name,d)
def glasfront(name,ton,rast=(4,2),spro=(.30,.32,.34),brust=None,seed=3,bl=.10):   # Vorhangfassade
    a=np.ones((N,N,3),'f')*np.array(ton,'f'); m=np.ones((N,N),'f'); H=np.full((N,N),.5,'f'); r=np.random.default_rng(seed); nx,ny=rast; ro=np.full((N,N),.06,'f')
    for i in range(nx):
        for j in range(ny): rect(a,i/nx,j/ny,(i+1)/nx,(j+1)/ny,np.array(ton)*r.uniform(.75,1.25))
    if brust is not None:
        for j in range(ny): rect(a,0,(j+1)/ny-brust[0],1,(j+1)/ny,np.array(brust[1])); rect(m,0,(j+1)/ny-brust[0],1,(j+1)/ny,0.); rect(ro,0,(j+1)/ny-brust[0],1,(j+1)/ny,.45)
    for i in range(nx): x=i/nx; rect(a,x,0,x+.014,1,spro); rect(m,x,0,x+.014,1,0.); rect(H,x,0,x+.014,1,1.); rect(ro,x,0,x+.014,1,.35)
    for j in range(ny): y=j/ny; rect(a,0,y,1,y+.012,spro); rect(m,0,y,1,y+.012,0.); rect(H,0,y,1,y+.012,.9); rect(ro,0,y,1,y+.012,.35)
    lage(name,dict(a=a,m=m,e=np.zeros((N,N),'f'),r=ro,n=normal(cv2.GaussianBlur(H,(3,3),.7),3.)))
def laden(name,wand,rahm,glas=.62,sockel=(.10,.10,.11),seed=5,tuer=True,rollo=0.):   # Ladenfront 6,4 x 4,5 m: Schaufenster, Tür, Schildband
    d=wand; a,m,ro=d['a'].copy(),d['m'],d['r'].copy(); H=np.full((N,N),.7,'f'); r=np.random.default_rng(seed); e=d['e']
    rect(a,.02,.05,.98,.24,rahm); rect(H,.02,.05,.98,.24,1.); rect(a,.04,.24,.96,1,np.array(rahm)*.8)
    q=[(.06,.40),(.60,.94)] if tuer else [(.06,.49),(.51,.94)]
    for x0,x1 in q: rect(a,x0,.27,x1,.86,(.06,.07,.08)); rect(m,x0,.27,x1,.86,1.); rect(H,x0,.27,x1,.86,.4); rect(ro,x0,.27,x1,.86,.05); rect(a,x0,.86,x1,1.,sockel); [rect(a,x0+(x1-x0)*r.uniform(.05,.8),(z:=r.uniform(.55,.75)),x0+(x1-x0)*r.uniform(.2,1),.86,r.uniform(.15,.7,3),.55) for _ in range(5)]
    if tuer: rect(a,.43,.27,.57,1.,np.array(rahm)*.55); rect(a,.45,.36,.55,.94,(.05,.06,.07)); rect(m,.45,.36,.55,.94,1.); rect(ro,.45,.36,.55,.94,.05); rect(H,.43,.27,.57,1.,.3); rect(a,.535,.62,.545,.72,(.8,.75,.6))
    if rollo:
        y1=.27+.73*rollo; rect(a,.05,.27,.95,y1,(.42,.43,.45)); rect(m,.05,.27,.95,y1,0.); rect(ro,.05,.27,.95,y1,.45); k=np.arange(N)*24./N%1.; H[int(.27*N):int(y1*N),int(.05*N):int(.95*N)]=(.6+.3*np.abs(k-.5))[int(.27*N):int(y1*N),None]
    lage(name,dict(a=a,m=m,e=e,r=ro,n=np.clip(d['n']*(1-m)[...,None]*.5+normal(cv2.GaussianBlur(H,(3,3),.8),4.),-1,1)))
def flach(name,c,rough=.7,k=.08,seed=1,korn=16): n=noise(korn,seed,5); lage(name,dict(a=np.ones((N,N,3),'f')*np.array(c,'f')*(1+k*(n-.5)*2)[...,None],m=np.zeros((N,N),'f'),e=np.zeros((N,N),'f'),r=np.full((N,N),rough,'f')*(.85+.3*n),n=normal(n,1.2)))
os.system('rm -f tex/*.png')
# Boden
lage('asphalt',grund('asphalt_04',rep=1,ziel=(.075,.076,.08),sat=.3),.5); lage('asphalt2',grund('asphalt_02',rep=1,ziel=(.10,.10,.102),sat=.3),.4)
d=grund('concrete_floor_worn_001',ziel=(.27,.262,.25),sat=.5); H=np.ones((N,N),'f'); [rect(H,0,i/4,1,i/4+.006,0.) or rect(H,i/4,0,i/4+.006,1,0.) for i in range(4)]; d['a']*=(.62+.38*cv2.GaussianBlur(H,(3,3),.8))[...,None]; d['n']=np.clip(d['n']*.6+normal(cv2.GaussianBlur(H,(3,3),.7),2.),-1,1); lage('gehweg',d,.45)
lage('granit',grund('granite_tile',ziel=(.33,.32,.31),sat=.4)); lage('beton',grund('concrete_wall_008',ziel=(.30,.29,.275),sat=.5),.3); lage('kopfstein',grund('cobblestone_floor_04',ziel=(.20,.19,.18)),.3); lage('pflaster',grund('patterned_paving',ziel=(.27,.225,.19))); lage('gras',grund('leafy_grass',ziel=(.075,.12,.03),rep=2)); lage('erde',grund('brown_mud_leaves_01',ziel=(.19,.145,.095))); flach('farbe',(.74,.74,.71),.6,.16,3); flach('gelb',(.78,.52,.06),.6,.16,4)
lage('dachpappe',grund('asphalt_04',ziel=(.17,.165,.16),sat=.2),.7); lage('kies',grund('asphalt_02',ziel=(.36,.34,.31),sat=.3),.4); lage('holz',grund('wooden_planks',ziel=(.30,.21,.135))); lage('metall',grund('painted_concrete',ziel=(.30,.31,.32),sat=.1)); flach('schwarz',(.035,.036,.04),.45,.1,6); flach('rot',(.52,.055,.045),.45,.08,7); flach('blau',(.05,.16,.42),.45,.08,8); flach('weiss',(.78,.77,.74),.55,.06,9); flach('gruen',(.045,.20,.11),.5,.08,10); lage('rost',grund('rusty_metal_02',ziel=(.27,.15,.085)))
lage('ziegel',grund('red_brick',rep=2,ziel=(.33,.135,.085)),.35); lage('ziegelb',grund('large_red_bricks',rep=2,ziel=(.30,.19,.13)),.3); lage('kalk',grund('beige_wall_001',ziel=(.58,.53,.44)),.3); lage('fliesen',grund('long_white_tiles',ziel=(.70,.70,.66)),.35)
# Fassaden
R=lambda z=(.33,.135,.085),n='red_brick':grund(n,ziel=z,rep=2)
fassade('f_ziegel1',R(),.36,.58,.18,(.80,.78,.72),(.62,.56,.46),(.62,.56,.46),(1,2),seed=1,klima=.35)
fassade('f_ziegel2',R((.24,.115,.08),'large_red_bricks'),.42,.60,.17,(.10,.12,.11),(.50,.46,.40),(.50,.46,.40),(2,2),gurt=(.48,.43,.36),seed=2,klima=.2)
fassade('f_ziegel3',R((.42,.30,.20),'brick_wall_09'),.38,.56,.19,(.16,.22,.20),(.66,.60,.50),(.66,.60,.50),(1,2),seed=3,klima=.3)
fassade('f_ziegel4',R((.46,.40,.33),'red_brick'),.50,.52,.20,(.12,.12,.13),None,(.45,.42,.38),(3,2),seed=4)
fassade('f_brown',grund('beige_wall_001',ziel=(.235,.135,.095)),.38,.62,.16,(.12,.10,.09),(.21,.12,.085),(.21,.12,.085),(1,2),gurt=(.20,.115,.08),seed=5)
fassade('f_kalk',grund('beige_wall_001',ziel=(.56,.51,.42)),.40,.62,.15,(.18,.17,.15),(.60,.55,.46),(.60,.55,.46),(2,2),gurt=(.60,.55,.46),lis=.045,seed=6)
fassade('f_deko',grund('beige_wall_001',ziel=(.50,.47,.42)),.46,.80,.08,(.14,.14,.14),(.30,.28,.26),(.22,.21,.20),(2,3),lis=.075,seed=7,vorh=True)
fassade('f_beton',grund('concrete_wall_008',ziel=(.40,.39,.37),sat=.4),.74,.50,.24,(.20,.20,.21),None,None,(3,1),gurt=(.36,.35,.33),seed=8)
fassade('f_putz',grund('white_plaster_02',ziel=(.60,.45,.32)),.36,.56,.19,(.82,.80,.74),(.80,.77,.70),(.80,.77,.70),(2,2),seed=9,klima=.4)
fassade('f_lager',R((.29,.15,.10)),.74,.62,.15,(.10,.16,.15),(.42,.37,.30),(.42,.37,.30),(5,4),seed=10,vorh=False)
fassade('f_blech',grund('box_profile_metal_sheet',ziel=(.36,.38,.39),sat=.3),.0001,.0001,.2,(.3,.3,.3),None,None,(1,1),seed=11,vorh=False)
glasfront('g_blau',(.060,.095,.125),(4,2),(.36,.38,.40),(.14,(.10,.13,.16)),3); glasfront('g_gruen',(.050,.085,.080),(5,2),(.16,.17,.17),None,4); glasfront('g_bronze',(.105,.075,.050),(4,2),(.13,.10,.075),(.18,(.09,.065,.045)),5); glasfront('g_hell',(.085,.10,.11),(6,2),(.62,.63,.63),(.22,(.55,.56,.56)),6)
# Erdgeschosse
for i,(c,ro,t) in enumerate((((.45,.06,.05),0,True),((.05,.20,.13),0,True),((.07,.12,.28),0,True),((.42,.28,.05),0,True),((.09,.09,.10),0,True),((.55,.53,.48),0,False),((.30,.30,.31),1.,False),((.11,.035,.09),.0,True))): laden('l_%d'%i,R() if i%2 else grund('beige_wall_001',ziel=(.44,.40,.34)),c,seed=20+i,tuer=t,rollo=ro)
d=grund('beige_wall_001',ziel=(.235,.135,.095)); fassade('l_haus',d,.40,.60,.22,(.12,.09,.08),(.20,.115,.08),(.20,.115,.08),(1,2),gurt=(.19,.11,.075),seed=31)
d=grund('granite_tile_03',ziel=(.20,.19,.19)); laden('l_lobby',d,(.24,.20,.13),seed=33,tuer=True)
json.dump(LAG,open('tex/lagen.json','w')); print(len(LAG),LAG)

# Blattbüschel: vier Varianten, Alpha-Maske
def laub():
    im=np.zeros((512,512,4),'f4'); r=np.random.default_rng(8)
    for k in range(4):
        ox,oy=(k%2)*256,(k//2)*256; t=np.zeros((256,256,4),'f4')
        for i in range(230):
            a=r.uniform(0,math.tau); d=104*r.random()**.6; x,y=128+d*math.cos(a),128+d*math.sin(a); w=r.uniform(0,180); s=r.uniform(8,14); c=r.uniform(.55,1.)*(1-.25*(i<90)); m=np.zeros((256,256),'f4'); cv2.ellipse(m,((x,y),(s*.95,s*2.1),w),1.,-1,cv2.LINE_AA); col=np.array([c*r.uniform(.88,1.),c,c*r.uniform(.75,.95)]); t[...,:3]=t[...,:3]*(1-m[...,None])+col*m[...,None]; t[...,3]=np.maximum(t[...,3],m)
        im[oy:oy+256,ox:ox+256]=t
    m=im[...,3:]; f=im[...,:3]*m; b=cv2.GaussianBlur(np.dstack([f,m]),(0,0),6); col=np.where(m>.02,im[...,:3],b[...,:3]/np.maximum(b[...,3:],1e-3)); cv2.imwrite('tex/laub.png',(np.clip(np.dstack([col[...,::-1],m]),0,1)*255+.5).astype(np.uint8))
laub()
