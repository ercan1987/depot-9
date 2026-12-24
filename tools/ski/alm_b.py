# ================= Alm: Berggasthof mit Dachabfahrt, Sonnenterrasse, Bergstation-Zwischenhalt
Zn('Alm'); AY=24.; AH=(4.,18.,-81.,-70.)
yf=haus(*AH,AY,3.6,3.2,'x',tueren=(('s',4.),('s',10.)),nm='Almdach',ov=1.3); print('Almfirst',yf)
# Schneebrücke vom Hang auf das Dach (Nordtraufe) und Auslauf vom Dach zur Terrasse
te=(AH[2]-1.3); hbh=(AH[3]-AH[2])/2; ytr=AY+3.6+3.2+.38-(hbh+1.3-.35)*3.2/hbh; T=np.linspace(0,1,12); zb0=-95.5
xs_=np.linspace(AH[0]+.5,AH[1]-.5,6)
def bry(x,t): z=zb0+(te+.35-zb0)*t; a=hh(x,zb0); s=t*t*(3-2*t); return max(a+(ytr-a)*(.35*t+.65*s)+.03,hh(x,z)+.02),z
L.patch(orient([[(x,)+bry(x,t) for x in xs_] for t in T],UP),'schnee',dens=6,surf='snow')
for x,s in((xs_[0],-1),(xs_[-1],1)):
    P=[]
    for t in T: y,z=bry(x,t); o=max(y-hh(x+s*.5,z),0)*.6; P.append([(x,y,z),(x+s*(o+.05),min(y-.0,hh(x+s*(o+.05),z))-.04,z)])
    L.patch(orient(P,lambda p:(s,.6,0)),'schnee',dens=5,surf='snow')
yl,zl=bry(9.,1.); L.patch(orient([[(x,yl,te+.35),(x,AY-.1,te+.6)] for x in xs_],lambda p:(0,0,1)),'schneeb',dens=5)
# Terrasse: Planken, Geländer an der Talkante mit Lücken, Theke, Bänke
K.floor(-22.,24.,-69.,-62.6,AY+.05,'planks',dens=8,split=12); 
for a,b in((-22.,-17.),(-7.,3.),(17.,19.)): handrail([(a,AY+.95,-62.7),(b,AY+.95,-62.7)],'Terrassengeländer',[((x,AY+.95,-62.7),AY) for x in np.linspace(a+.1,b-.1,max(2,int((b-a)/2)+1))],r=.045,mat='brett')
pult(-20.,-15.6,-81.,-80.1,AY,1.1,'Schneebar','gletscher','eis'); pult(-20.,-19.1,-80.1,-76.6,AY,1.1,'Schneebar','gletscher','eis',ax='z')
for x,z in((1.6,-66.),(-20.4,-66.5)): pult(x-1.2,x+1.2,z-.35,z+.35,AY+.05,.5,'Terrassenbank','brett','planks')
pult(.6,2.2,-80.,-73.,AY,.55,'Holzstapel','brett','planks',ax='z')
handrail([(27.6-.0,AY+.6,-79.),(33.,AY+.6,-79.),(37.,AY+.35,-79.)],'Alm-Rail',[((28.,AY+.6,-79.),AY),((32.6,AY+.6,-79.),AY),((36.6,AY+.37,-79.),AY)],r=.05,mat='frot')
pyr=lambda PX_,PZ_,a,b,h:None
kicker((31.5,AY,-70.),(1,0),3.6,4.,1.0,'schnee','schneeb'); kicker((41.,AY,-70.),(-1,0),3.6,4.,1.0,'schnee','schneeb')
