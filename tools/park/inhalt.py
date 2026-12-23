# ================= Spielinhalte des Parks
B=lambda *a:[list(a[:3]),list(a[3:])]
def ln(a,b,n): a=np.array(a,float);b=np.array(b,float); return [[round(float(v),2) for v in a+(b-a)*i/max(n-1,1)] for i in range(n)]
def arc(a,b,h,n): return [[p[0],round(p[1]+h*4*t*(1-t),2),p[2]] for p,t in zip(ln(a,b,n),np.linspace(0,1,n))]
def auf(q,h=1.25,ds=2.2,n=6):   # Kette über dem Gleis (nur bei der Fahrt erreichbar)
    i0=nl(q); st=int(round(ds/DSr)); return [[round(float(v),2) for v in TC[(i0+k*st)%NT]+TU_[(i0+k*st)%NT]*h] for k in range(n)]
rc=lambda i,h=1.:[round(float(v),2) for v in RC[i]+RU[i]*h]
game=dict(name='park',word='KIRMES',start=dict(pos=[0,SH,38.4],dir=[0,0,-1]),yard_start=dict(pos=[0,0,22],dir=[0,0,-1]),
 letters=[['K',[2.,CY+1.6,13.6]],['I',[0.,2.4,-7.]],['R',[4.,SY+2.0,-19.]],['M',[-34.,SY+1.4,9.]],['E',[24.6,TY+1.6,-19.]],['S',[48.6,GI+1.5,-33.6]]],
 tickets=[[-45.,CY+1.,12.6],[-47.,.95,13.],[-19.7,SY+1.8,12.2],[25.8,TY+3.9 if False else TY+1.,-22.],[-36.8,AH+2.6,26.5],[44.2,GI+1.,-34.2],[53.8,BY+1.,14.],[-55.8,.95,-40.6]],
 teddys=[[-29.4,SY+1.,12.8],[13.2,CY+1.,-1.8],[-29.,GH+1.6,-7.],[1.2,1.9,-40.5 if False else -36.6],[-33.,25.8,-20.9],[34.4,.95,37.6]],
 apples=[[-35.,GF+1.,-6.3],[-46.8,GF+1.,7.6],[-31.6,GF+1.2,12.4],[-39.8,SY+1.,-1.6],[-28.8,GH+1.,12.6],[-20.,SY+1.,-19.],[9.6,SY+1.,-19.],[47.6,SY+1.,-13.],[-14.,CY+1.,5.4],[36.,CY+1.,5.4],[43.7,CY+1.6,14.5],[5.8,CY+1.,18.2],[-22.4,.95,-28.6 if False else -29.4],[56.,.95,-24.],[26.7,1.9,29.4 if False else 24.4],[-52.6,.95,30.],[12.6,.95,-31.],[-14.5,3.9,20.6]],
 clocks=[[-8.4,CY+1.,8.],[-34.8,GF+1.,2.6],[-12.,1.,12.4],[-8.,SY+1.,-19.],[38.6,SY+1.,-17.9],[28.8,GH*0+1.,20.],[-24.,AH+1.,23.],[-48.6 if False else -50.,1.,-14.],[22.6,.95,-28.6]],
 tokens=[['X2',[0.,CY+1.,17.6 if False else 1.6+1.]],['Turbo',[-20.,CY+1.,6.7]],['Turbo',[0.,1.,29.6 if False else 24.]],['Turbo',[24.,.95,7.4]],['Balance',[-4.4,SY+1.,-19.]],['Balance',[24.,CY+1.,5.7]],['Jump',[16.,1.1,26.6]],['Jump',[-30.4,SY+1.,-5. if False else -3.]],['X2',[-34.,GH+1.,-5.2]],['X2',[22.6,TY+1.,-17.2]],['Jump',[46.,GI+1.,-30.4]],['X2',[30.,-1.6,-5.]],['Balance',[36.,1.,24.2]],['Turbo',[-33.,1.9,-28.]],['Balance',[-27.,1.,17.]]],
 rails=None)
C=[]
C+=ln((0,3.2,31.4),(0,1.1,26.4),3)+[[4.7*math.cos(a),.0,8+4.7*math.sin(a)] for a in np.radians([45,135,225,315])]+ln((-9.2,1.5,18.6),(-9.2,1.5,24),3)+ln((-17,SY+1.3,-7),(-9,1.4,-7),4)
C+=ln((11,1.4,-15.75),(-6,SY+.8,-15.75),4)+arc((.8,SY+1.,-19),(7.2,SY+1.,-19),1.1,3)+ln((-20.,SY+1.,-13),(-20.,SY+1.,2),4)+arc((-19.7,SY+2.,12.6),(-21.5,AH+1.6,20.),1.3,4)
C+=[rc(i) for i in range(6,len(RC)-6,8)]+[[float(wX[k]),float(wy[k])+1.,-21.6] for k in(6,14,22,30,38)]+arc((29.4,1.,-13.4),(29.4,.4,-9.),1.4,3)
C+=ln((-44,SY*0+AH+1.,30.8) if False else (-36,AH+1.,31.6),(-24,AH+1.,31.6),4)+ln((25.4,4.1,28.8),(40.2,4.1,28.8),6)+ln((26.,1.8,26.6),(27.6,1.8,26.6),2)+ln((38.4,1.8,26.6),(40.4,1.8,26.6),2)
C+=ln((-28.,CY+1.7,8.5),(-13,CY+1.7,8.5),4)+ln((-3.,CY+2.,5.2),(7.,CY+2.,5.2),4)+ln((18,CY+1.7,4.),(38,CY+1.7,4.),5)+ln((-32,-.4,12.4),(-42,-3.6,12.4),4)+ln((43.7,-3.4,11.),(43.7,-.2,23.),3)
C+=[[-35.2,GF+1.5,-1.4],[-39.4,GF+1.5,1.6],[-30.4,GF+1.,3.6],[-46.4,2.4,4.],[-31.2,SY+1.5,1.8],[-34.,SY+1.5,12.6],[-39.2,SY+1.5,6.8]]+ln((-40.5,1.6,-6.3),(-32,SY+.7,-6.3),3)+ln((-46,GH+1.4,13.8),(-36,GH+1.4,13.8),3)+ln((-28.2,GH+1.4,-2),(-28.2,GH+1.4,8),3)
C+=ln((49.75,18.6,-20.6),(49.75,5.,-3.),5)+ln((47.4,2.,4.),(47.4,2.,22.),4)+ln((51.5,7.2,8.),(51.5,7.2,22.),4)+ln((30.,SY+1.,-17.9),(41.,SY+1.,-17.9),3)+[[-3.,3.6,-24.4],[10.9,3.9,26.6],[21.1,3.9,26.6]]+ln((-13.,1.9,-24.75),(0.,3.4,-24.75),4)+ln((-41,3.6,-27.6),(-25,3.6,-27.6),4)+ln((12.4,3.4,14.),(23.6,3.4,14.),2)
ride=auf((SX,13.4,-15.4),n=4)+auf((35.6,21.6,-40.4),n=6)+auf(LP[2],n=7,ds=2.6,h=1.3)+auf((-23.5,11,-34.9),n=4)+auf((-44.5,5.2,1),n=4)+auf(hx[3],n=5)+auf((0,10.7,37.4),n=4)
game['cash']=[[round(float(v),2) for v in c] for c in C]; ncash=len(C); game['ridecash']=ride
game['crates']=[[-41.6 if False else -43.4,CY,4.4],[-32.4,CY,3.],[12.4,CY,4.],[31.6,CY,6.9],[-21.8,CY,8.],[27.4,0,31.4 if False else 24.2],[-17.6,0,31.6],[17.6,0,-10.6],[-25.4,0,-17.4],[53.8 if False else 56.,0,-12.],[-26.4,GH,-4.] if False else [-30.4,GH,-6.6],[-46.4,GH,5.],[-21.8,AH,21.4],[21.4,TY,-17.] if False else [26.6,SY,-16.9],[8.6,0,-30.6],[44.4,SY,-18.6]]
game['ghosts']=[[-30.4,GF,-1.2],[-34.6,GF,1.4],[-40.,GF,4.4],[-44.,GF,-3.6],[-38.4,GF,12.0 if False else 8.6],[-46.4,GF,10.6],[-30.4,SY,4.2],[-38.6,SY,1.2],[-33.6,SY,4.8],[-39.4,SY,9.4],[-29.8,SY,8.2],[-40.,GH,2.],[-44.,CY,6.8],[-34.,CY,6.8],[11.8,CY,9.4]]
game['boards']=[]; game['vents']=V
game['secrets']=[dict(name='Kulissenlager',b=B(-46,CY-.1,2,-30,CC,14.2)),dict(name='Maschinenraum',b=B(-10,CY-.1,-3,14,CC,19)),dict(name='Unter der Orgel',b=B(-41.,SY-.1,8.,-36.4,SY+2.,13.7)),dict(name='Teufelsdach',b=B(-48,GH-.1,-8,-28,GH+4,14)),dict(name='Riesenrad-Gipfel',b=B(-40,20.,-24,-26,30,-20)),dict(name='Gipfelplattform',b=B(GX0,GI-.1,GZ0,GX1,GI+3,GZ1)),dict(name='Hinter dem Looping',b=B(-6,-.1,-44,12,2,-40.6)),dict(name='Gleisbett',b=B(51.1,-.1,-.5,53.1,1.0,25)),dict(name='Turmspitze',b=B(TX0,TY-.1,TZ0,TX1,TY+3,TZ1)),dict(name='Budendächer',b=B(24.6,2.9,27,41,4.4,30.6))]
Bk=(20,-3,-11.5,40,-.3,1.6)
game['gaps']=[dict(name='Steg-Gap',pts=600,a=B(-21.5,SY-.2,-21,2.8,SY+3,-17),b=B(5.2,SY-.2,-21,20.6,SY+3,-17),both=True),
 dict(name='Steg aufs Scooterdach',pts=1000,a=B(-21.6,SY-.2,4,-17.8,SY+3,13.6),b=B(-38.8,AH-.2,19.3,-19.2,AH+3,33.8),both=False),
 dict(name='Große Treppe',pts=800,a=B(-19,SY-1,-9.6,-16.4,SY+3,-4.4),b=B(-10.6,-.1,-9.6,-3,2.,-4.4),both=False),
 dict(name='Über die Manege',pts=500,a=B(-9,-.1,-14,-3.2,2.4,0),b=B(3.2,-.1,-14,10,2.4,0),both=True),
 dict(name='Brunnensprung',pts=500,a=B(-9,-1.3,-.8,-4.,2.,17),b=B(4.,-1.3,-.8,9.,2.,17),both=True),
 dict(name='In den Abfluss',pts=700,a=B(-8,-1.3,0,8,4,16),b=B(-4,CY-.1,3,4,CY+1,13),both=False),
 dict(name='Bude zu Bude',pts=600,a=B(24.4,2.9,26.8,29,4.8,30.8),b=B(31,2.9,26.8,35.6,4.8,30.8),both=True),
 dict(name='Pommes-Express',pts=600,a=B(31,2.9,26.8,35.6,4.8,30.8),b=B(37.6,2.9,26.8,41.2,4.8,30.8),both=True),
 dict(name='Halfpipe auf Bude',pts=900,a=B(18.6,1,22.4,23.4,6,30.8),b=B(24.4,2.9,26.8,29,4.8,30.8),both=False),
 dict(name='Durchs Dachfenster',pts=1500,a=B(-48,GH-.1,-8,-28,GH+4,14),b=B(-37,GF-.1,6,-31,GF+1,12),both=False),
 dict(name='Rutsche in den Pool',pts=500,a=B(18.4,.2,-6.4,21.4,2.6,-1),b=B(*Bk),both=False),
 dict(name='Turm-Köpper',pts=2500,a=B(TX0-.2,TY-.2,TZ0,TX1+.2,TY+4,TZ1+.4),b=B(*Bk),both=False),
 dict(name='Gipfel-Köpper',pts=5000,a=B(GX0-.3,GI-.3,GZ0,GX1+.3,GI+4,GZ1+.5),b=B(*Bk),both=False),
 dict(name='Gipfel auf Turm',pts=4000,a=B(GX0-.3,GI-.3,GZ0,GX1+.3,GI+4,GZ1+.5),b=B(TX0,TY-.1,TZ0,TX1,TY+3,TZ1),both=False),
 dict(name='Vom Riesenrad gesprungen',pts=2000,a=B(-47,10,-25,-19,30,-19),b=B(-58,-1.4,-44,58,9.2,44),both=False),
 dict(name='Riesenrad aufs Teufelsdach',pts=1800,a=B(-47,8,-25,-19,30,-19),b=B(-48,GH-.1,-8,-28,GH+3,14),both=False),
 dict(name='Seeteufel-Freiflug',pts=1200,a=B(-13,2.6,-30.5,7,12,-25),b=B(-21.5,SY-.2,-21,20.6,SY+3,-17),both=False),
 dict(name='Karussell-Schleuder',pts=700,a=B(11,.2,7,25,3,21),b=B(-20,-1.4,-14,58,3.2,44),both=False),
 dict(name='Abgesprungen!',pts=2500,a=B(-58,2.9,-44,58,30,44),b=B(-58,-6,-44,58,30,44),both=False,ride=True),
 dict(name='Achterbahn auf Dach',pts=3000,a=B(-58,2.9,-44,58,30,44),b=B(-48,GH-.1,-8,-28,GH+3,14),both=False,ride=True),
 dict(name='Übers Drehkreuz',pts=600,a=B(-5.2,2.,34,5.2,6.5,40.7),b=B(-14,-.1,20,14,1.,31.5),both=False),
 dict(name='Tunnelausfahrt',pts=400,a=B(41.9,-3,14,45.5,1.5,27),b=B(38,-.1,26.4,50,1,42),both=False),
 dict(name='Bahnsteig-Flucht',pts=500,a=B(47.2,1.,0,51.2,3.6,25),b=B(30,-.1,-2,46.9,1,30),both=False),
 dict(name='Scooterdach auf Platz',pts=500,a=B(-39,AH-.1,19,-19,AH+3.4,34),b=B(-19,-.1,10,8,1,34),both=False),
 dict(name='Teufelsdach auf Hochsteg',pts=900,a=B(-48,GH-.1,-8,-28,GH+4,14),b=B(-28.2,SY-.1,-21,-17.8,SY+3,13.2),both=False),
 dict(name='Ostblick zum Quarter',pts=600,a=B(42.8,SY-.1,-19.8,49.6,SY+3,-11.6),b=B(36,-.1,-26,48,3.4,3),both=False),
 dict(name='Loopingkönig',pts=3000,a=B(0,0,0,0,0,0),b=B(0,0,0,0,0,0),both=False,special=True),
 dict(name='Maulsprung',pts=500,a=B(-27.9,-.1,-1,-18.2,3,9),b=B(-34,-.1,0,-28.2,1.,8),both=False)]
for c_ in game['cash']:
    if abs(c_[0]+32)<.3 and abs(c_[2]-12.4)<.1 and c_[1]<0: c_[1]+=.7
game['halfpipes']=[dict(c=[HX,0,(HZ0+HZ1)/2],h=[7.1,(HZ1-HZ0)/2+.2],top=8.2)]
game['guides']=[dict(p=[[HX,0,(HZ0+HZ1)/2],[5.6,4.3]],d=[1,0,0],w=3.2)]
TRK=dict(pts=[[round(float(v),3) for v in p] for p in TC],ups=[[round(float(v),3) for v in p] for p in TU_],ds=round(float(DSr),5),dock=int(nl((SX,SYT,12.5))),lift=[int(nl((SX,2.4,-1.))),int(nl((50.6,25.5,-35)))],brake=int(nl((50,2.7,33))),loop=[int(i_l0),int(i_l1)],drop=int(nl((30,14,-40.3))))
game['track']=TRK
game['rides']=dict(wheel=dict(c=list(WC),r=WR,n=10,w=.20),carousel=dict(c=[18.,.30,14.],r=6.05),ship=dict(c=list(SHC),l=7.3,amp=.98),bumper=dict(x=[AX0+.9,AX1-.9],z=[AZ0+.9,AZ1-.9],y=.03,n=6))
print('Geld',ncash,'+',len(ride),'Tickets',len(game['tickets']),'Teddys',len(game['teddys']),'Äpfel',len(game['apples']),'Gaps',len(game['gaps']),'Geheim',len(game['secrets']),'Karten',len(CARDS),'Requisiten',len(PROPL))
