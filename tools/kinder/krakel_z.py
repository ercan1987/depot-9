# ================= Krakelland: eine mit Wachsmalstiften gemalte Welt, erreichbar durch Zeichnungen an der Wand
Zn('Krakel'); kh=20.; ka=(-14.4,-9.2); kb=(-2.6,2.6)   # Rahmen in der Nordwand (b) und Südwand (a)
K.floor(-KX,KX,-KZ,KZ,FR,'kr_g',dens=8,split=13)
P0=(PA[0]+PA[1])/2; KN=(-14.4,-9.2,0.,5.); KS=(9.4,14.6,0.,5.)
wandl((-KX,-KZ),(KX,-KZ),FR,FR+kh,(0,1),'kr_p',[(KN[0]+KX,KN[1]+KX,FR,FR+5.)],dens=3); wandl((-KX,KZ),(KX,KZ),FR,FR+kh,(0,-1),'kr_p',[(KS[0]+KX,KS[1]+KX,FR,FR+5.)],dens=3)
K.wall((-KX,-KZ),(-KX,KZ),FR,FR+kh,(1,0),'kr_p',dens=3); K.wall((KX,-KZ),(KX,KZ),FR,FR+kh,(-1,0),'kr_p',dens=3); K.floor(-KX,KX,-KZ,KZ,FR+kh,'kr_p',up=False,dens=2,split=16)
rahmen((KN[0]+KN[1])/2,FR,-KZ,1,5.2,5.,'kr_r'); nische((KN[0]+KN[1])/2,FR,-KZ,1,5.2,5.,1.2,'kr_p'); rahmen((KS[0]+KS[1])/2,FR,KZ,-1,5.2,5.,'kr_r'); nische((KS[0]+KS[1])/2,FR,KZ,-1,5.2,5.,1.2,'kr_p')
# gemalte Kulissen: Sonne, Wolken, Berge, Bäume, Haus, Familie
def bildk(n,k,u,y,w,h,off=.04):   # auf die Wand gemalt: k = n s w e
    c=dict(n=-KZ+off,s=KZ-off,w=-KX+off,e=KX-off)[k]; F=dict(n=lambda a,b:(u+a,y+b,c),s=lambda a,b:(u-a,y+b,c),w=lambda a,b:(c,y+b,u-a),e=lambda a,b:(c,y+b,u+a))[k]; L.quad(F(-w/2,0),F(w/2,0),F(w/2,h),F(-w/2,h),'decal_'+n,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=5)
for q in(('m_sonne','n',17.,FR+10.,8.,8.),('m_wolke','n',2.,FR+13.,9.,4.5),('m_berge','n',6.,FR+.2,28.,9.),('m_wolke','s',-14.,FR+12.6,10.,5.),('m_wolke','e',4.,FR+13.,9.,4.5),('m_familie','s',-6.,FR+.3,13.,6.5),('m_haus','w',2.,FR+3.6,13.,13.),('m_wolke','w',-11.,FR+13.6,8.,4.),('m_drache','e',-6.,FR+4.6,14.,9.),('m_wolke','s',18. if False else 2.,FR+14.,8.,4.)): bildk(*q)
# Aufsteller zum Umfahren
def aufst(n,x,z,w,h,a=0):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
    for sg in(-1,1): f=lambda u,v:(x+u*c*sg+s*.05*sg,FR+v,z-u*s*sg+c*.05*sg); L.quad(f(-w/2,0),f(w/2,0),f(w/2,h),f(-w/2,h),'decal_'+n,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=6)
    L.patch(np.array([[(x-w*.16*c,FR,z+w*.16*s),(x-w*.16*c,FR+h*.8,z+w*.16*s)],[(x+w*.16*c,FR,z-w*.16*s),(x+w*.16*c,FR+h*.8,z-w*.16*s)]]),'kr_p',vis=False); L.patch(L.p[-1]['P'][::-1],'kr_p',vis=False)
for q in(('m_baum',-22.,14.,5.,6.5,20),('m_baum',22.6,-14.6,5.,6.5,-15),('m_blume',20.,14.6,2.4,3.4,0),('m_blume',-20.,-12.8,2.4,3.4,30),('m_blume',-3.4 if False else 3.,-16.2,2.,2.8,0)): aufst(*q)
# Wellen-Halfpipe quer durchs Bild
for x,n in((-14.6,-1),(14.6,1)): L.quarter((x,FR,-9.),(x,FR,9.),(n,0,0),2.9,2.6,2.2,'kr_b',name='Buntstift-Welle',dmat='kr_b',side_mat='kr_b',dens=9,cop='kr_y',back=True)
# Regenbogen: begehbarer Bogen, Farbstreifen als Schienen
rb=(0.,5.2); Rb=9.; n_=17; hb=lambda t:FR+3.0*math.sin(math.pi*t)**1.0
Pb=[[(-8.+16.*t,hb(t),rb[1]+w) for w in(-1.7,1.7)] for t in np.linspace(0,1,n_)]; L.patch(orient(Pb,UP),'decal_m_bogen' if False else 'kr_y',dens=9,surf='ramp_wood')
for s in(-1,1):
    L.patch(orient([[(a[0],FR,rb[1]+s*1.7),(a[0],a[1],rb[1]+s*1.7)] for (a,_) in Pb],lambda p:(0,0,s)),'kr_r',dens=6); e=[(a[0],a[1]+.12,rb[1]+s*1.7) for (a,_) in Pb]; L.tube(e,.12,'kr_r' if s<0 else 'kr_b',seg=8,dens=5); L.rail('Regenbogen',[(p[0],p[1]+.13,p[2]) for p in e],'ledge',group='RGB%d'%s)
kicker((-1.2,FR,-5.),(1,0),3.,4.,1.1,'kr_r','kr_r') if False else None
klotz(-3.,3.,-7.4,-5.6,FR,.8,'kr_b','Krakelkiste'); K.ramp((-7.6,FR,-6.5),(-3.,FR+.8,-6.5),1.8,'kr_y',b=.3,base=FR,side='kr_y',dens=8); K.ramp((7.6,FR,-6.5),(3.,FR+.8,-6.5),1.8,'kr_y',b=.3,base=FR,side='kr_y',dens=8)
# Rahmen im Zimmer
Zn('Raum'); px=(PA[0]+PA[1])/2; rahmen(px,0,RZ,-1,5.2,5.,'gelb'); nische(px,0,RZ,-1,5.2,5.,.5,'kr_p'); px=(PB[0]+PB[1])/2; rahmen(px,0,-RZ,1,5.2,5.,'gelb'); nische(px,0,-RZ,1,5.2,5.,.5,'kr_p')
