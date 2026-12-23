# Spielobjekte aller fünf Ebenen (+ Hof)
def ln(a,b,n): a=np.array(a,float);b=np.array(b,float); return [[round(float(v),2) for v in a+(b-a)*i/(n-1)] for i in range(n)]
def arc(a,b,h,n): return [[p[0],round(p[1]+h*4*t*(1-t),2),p[2]] for p,t in zip(ln(a,b,n),np.linspace(0,1,n))]
game['letters']=[['D',[-5.,CY+1.7,0.]],['E',[0,3.1,0]],['P',[11.8,GY+1.5,-3.]],['O',[1.,AY+1.8,-4.4]],['T',[11.,RY+1.6,-1.1]]]
game.pop('tape')
game['tapes']=[[-28.6,CY+1.0,-16.4],[-31.1,4.1,17.6],[12.6,GY+1.,18.0],[9.6,9.2,10.4],[tx_,TT+1.,tz_],[53,4.7,17.6]]
game['wheels']=[[-30.4,CY+3.1,0.],[-6.0,6.1,14.],[-11.8,GY+2.4,17.2],[34.6,9.3,-1.2],[-30.9,RY+4.6,0.],[59.6,2.7,-7.]]
game['cans']=[[-29.6,CY+.9,-14.4],[27.,CY+.9,-15.8],[36.5,CY+1.,-16.8],[23.4,CY+.9,11.6], [30.,.9,-1.8],[-9.4,.9,-3.], [-31.1,GY+.9,-17.4],[29.4,GY+.9,-17.4], [-30.8,AY+2.6,-2.2],[15.5,AY+.9,3.4], [28.,yr(13.)+1.,13.],[31.3,yr(15.)+1.,-15.], [70.4,.9,-19.6],[34.,.9,20.6]]
game['clocks']=[[24.,CY+1.,1.5],[8.6,.9,16.],[-29.,.9,3.2],[-4.,GY+1.,-16.8],[21.,AY+1.,-.6],[20.,RY+1.,-.8],[65.,1.,2.]]
game['tokens']=[['X2',[2.,CY+ph+1.,16.6]],['Turbo',[-20.,CY+1.,-4.7]],['Turbo',[-22.,.95,0.]],['Balance',[8.6,.95,-12.8]],['Jump',[0,1.1,14.]],['X2',[-11.8,GY+1.,-12.6]],['Balance',[-27.,GY+1.,-17.]],['Jump',[-24.6,AY+1.,-4.4]],['X2',[29.4,AY+1.,-3.]],['Jump',[-2.,RY+1.,-.9]],['Turbo',[27.,RY+1.,0.8]],['X2',[62.,1.,-7.]],['Turbo',[38.,1.,4.]]]
C=game['cash']; C[:]=[c for c in C if c not in([-29.8,4.6,11],)]
C+=ln((-21,CY+1.55,-6.4),(-3,CY+1.55,-6.4),5)+ln((-1,CY+1.55,6.4),(17,CY+1.55,6.4),5)+arc((-14,CY+.9,-3.6),(-14,CY+.9,3.6),1.2,3)+[[-16,CY+.8,-16.],[-28,CY+.9,-15.],[-29.9,CY+.9,-17.6],[29.9,CY+3.2,6.],[18.,CY+1.4,-.95],[33.,CY+1.,-16.8],[45.,-3.1,-16.8]]
C+=ln((-13,GY+.9,-17.3),(-20,GY+.9,-17.3),3)+ln((8,GY+1.4,-18.3),(16,GY+1.4,-18.3),3)+ln((-11.8,GY+1.4,-6),(-11.8,GY+1.4,6),4)+[[11.8,GY+.9,8.],[20.4,3.6,17.65],[24.,GY+.9,-17.3]]
C+=ln((-4,AY+1.5,0),(6,AY+1.7,0),4)+ln((-16,AY+1.4,-4.7),(-9,AY+1.4,-4.7),3)+[[23,AY+1.2,-2.9],[8,9.2,4.5],[8,9.2,7.],[-20,6.9,-10.5],[20,6.9,-10.5]]
C+=ln((-3,RY+1.4,0),(7,RY+1.4,0),4)+arc((-9.4,RY+.9,.6),(-4.6,RY+.9,.6),.9,3)+[[-20,yr(18.)+2.6,19.],[-6,yr(18.)+2.6,19.],[10,yr(18.)+2.6,19.],[24,yr(18.)+2.6,19.],[-24,yr(18.)+2.6,-19.],[18,yr(18.)+2.6,-19.],[12.5,yr(12.)+1.3,-12.],[-24,yr(13.2)+2.,13.2]]
C+=arc((33.6,8.6,-1.2),(41.,2.4,-2.2),1.2,4)
C[:]=[[round(float(v),2) for v in c] for c in C]
game['crates']+=[[-14.8,CY,16.4],[-24.2,CY,-9.8],[21.,CY,1.4],[12.8,CY,-15.2],[28.6,GY,-18.2],[-19.4,GY,-18.2],[-23.2,AY,.6],[27.2,AY,.5],[6.6,AY,-5.2],[-21,yr(14.)-.1,14.],[4.8 if False else 14.,yr(13.)-.1,13.],[66.4,0,-12.]]
game['boards']=[dict(p=[-26.9,CY,sz-.12],w=3.,h=2.6)]
game['vents']=[v for v in V if v['name']]
game['lift']=dict(x=(HLI[0]+HLI[1])/2,z=(HLI[2]+HLI[3])/2,w=HLI[1]-HLI[0]-.12,d=HLI[3]-HLI[2]-.12,stops=[CY,0,GY,round(yr(15.1),3)],names=['KELLER','HALLE','GALERIE','DACH'])
game['secrets']=[dict(name='Schmugglerkammer',b=B(-31,CY-.1,-18.5,-22.5,CC,-13.5)),dict(name='Versorgungstunnel',b=B(31.5,CY-.1,-18.4,38.4,-2,-15.2)),dict(name='Hinter den Kesseln',b=B(22,CY-.1,-13.,27.,CY+2,-7.)),dict(name='Vogelnest',b=B(6.2,8.,8.4,10.6,10.4,11.4)),
 dict(name='Wassertank',b=B(tx_-2.2,TT-.1,tz_-2.2,tx_+2.2,TT+1.5,tz_+2.2)),dict(name='Zugdach',b=B(43,2.8,16,63,5,19)),dict(name='Podest Südost',b=B(9.2,GY-.1,14,13.6,GY+1.5,19)),dict(name='Hallendach West',b=B(-32,9,-19.9,-27,15,19.9))]
game['gaps']+=[dict(name='Sturz in die Grube',pts=500,a=B(-1,-.1,-15,9,3,-6.5),b=B(-3,CY-.1,-18,11,CY+1.2,-3),both=False),
 dict(name='Kanalsprung',pts=700,a=B(-22,CY-.1,-8,12,CY+3,-2.8),b=B(-22,CY-.1,2.8,12,CY+3,8),both=True),
 dict(name='Abgrundsprung',pts=1500,a=B(-9.5,AY-.1,-6,-2.5,AY+3,1.7),b=B(4.7,AY-.1,-6,12,AY+2,1.7),both=True),
 dict(name='Fenstersprung',pts=2500,a=B(25,AY-.1,-4,32.4,AY+2.5,1.7),b=B(33,-3,-21,72,2,21),both=False),
 dict(name='Vom Fenster in den Pool',pts=4000,a=B(25,AY-.1,-4,32.4,AY+2.5,1.7),b=B(41,-3,-13,59,-.35,-1),both=False),
 dict(name='Vom First in den Hof',pts=3500,a=B(22,12.0,-5,33.5,18,5),b=B(33,-3,-21,72,3,21),both=False),
 dict(name='Durch die Dachluke',pts=1800,a=B(12,10.8,2.5,19,14.5,9.5),b=B(6,-1.3,-8,26,1.2,16),both=False),
 dict(name='Dachspalt West',pts=700,a=B(-15,RY-.4,-2,-8.7,RY+3,2),b=B(-5.3,RY-.4,-2,2,RY+3,2),both=True),
 dict(name='Dachspalt Ost',pts=700,a=B(3,RY-.4,-2,9.3,RY+3,2),b=B(12.7,RY-.4,-2,20,RY+3,2),both=True),
 dict(name='Galerie auf Flachwagen',pts=600,a=B(9,GY-.2,-19,25,GY+3,-14.8),b=B(10.4,1,-17.3,23.8,1.7,-13.9),both=False),
 dict(name='Galerie in die Halfpipe',pts=1200,a=B(7,GY-.2,12,14,GY+3,19),b=B(-7.2,-.1,10,7.2,3.4,18),both=False),
 dict(name='Tunnelausfahrt',pts=500,a=B(47,-1.6,-18.5,54,2,-15),b=B(55,-.1,-21,67,1,-11),both=False),
 dict(name='Tanksprung',pts=1500,a=B(tx_-3,TT-.4,tz_-3,tx_+3,TT+3,tz_+3),b=B(-31,8,-20,2,TT-1.2,-3),both=False),
 dict(name='Dachkante bis Dachkante',pts=900,a=B(-32,8,16.8,32,16,20),b=B(-32,8,-20,32,16,-16.8),both=True),
 dict(name='Vom Dachboden in die Halle',pts=800,a=B(-32,AY-.2,-7,32,AY+3,3),b=B(-30,-1.3,-16,30,1.6,16),both=False)]
game['pipes']=[]
