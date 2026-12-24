# ================= Kapellenruine: Kirchenschiff als Halfpipe unter freiem Himmel, Rosenfenster, Orgel
Zn('Kapelle'); kx0,kx1=20.6,45.4; kz=38.; KF=1.7; KR_,KH_=3.4,3.4; KD=3.5; kz0,kz1=28.2,47.8; HPX=(23.4,42.4)
K.floor(kx0,kx1,kz0,kz1,0,'gruftb',[(HPX[0],HPX[1],kz0,kz1)],dens=7,split=13); K.floor(HPX[0],HPX[1],kz-KF,kz+KF,0,'glattm',dens=9,split=12)
for s in(-1,1):
    L.quarter((HPX[0],0,kz+s*KF),(HPX[1],0,kz+s*KF),(0,0,s),KR_,KH_,.0 if False else 9.8-KF-KR_,'glatt',name='Kirchenschiff',dmat='gruftb',side_mat='quader',dens=9,back=False,cop='eisen')
yD=KH_
# Seitenwände: Ruine mit abgebrochener Oberkante und Spitzbogenöffnungen
def ruine(z,n,seed):
    r=np.random.default_rng(seed); X=np.linspace(kx0,kx1,9); T=[(X[i]+X[i+1])/2 for i in range(8)]; tops=[float(r.uniform(6.,12.)) for _ in T]; t=.7; za,zb=(z,z+t*n) 
    for i in range(8):
        a,b=X[i],X[i+1]; op=(a+.75,b-.75,yD+1.0,yD+1.0+2.7) if tops[i]>8.4 else None
        for q,nn in((za,-n),(zb,n)): wandl((a,q),(b,q),0,tops[i],(0,nn),'bruch',[(op[0]-a,op[1]-a,op[2],op[3])] if op else [],dens=5)
        L.flat(a,b,min(za,zb),max(za,zb),tops[i],'quader',dens=4); o=(tops[i-1] if i else 0.),(tops[i+1] if i<7 else 0.)
        for x,h,m in((a,o[0],-1),(b,o[1],1)):
            if tops[i]>h: K.wall((x,min(za,zb)),(x,max(za,zb)),h,tops[i],(m,0),'bruch',dens=4)
        if op: tor2('x',op[0],op[1],min(za,zb),max(za,zb),op[2],op[3]); spitz('x',op[0],op[1],op[3],[(za,-n),(zb,n)],r=.12,y0=op[2])
        if i in(1,4,6) and tops[i]>7: L.box((a+b)/2-.5,(a+b)/2+.5,0,5.,min(zb,zb+n*1.),max(zb,zb+n*1.),'quader',skip='b',dens=4)
ruine(kz0,-1,3); ruine(kz1,1,8)
# Säulen des Schiffs auf den Emporen, Kapitelle und stehengebliebene Bögen
for x in(26.,31.,36.,41.):
    for s in(-1,1): saeule(x,kz+s*7.0,yD,yD+(5.2 if (x+s)%2<1 else 3.4+x%3),.34,'quader')
for x in(31.,41.): A_=np.linspace(0,math.pi,17); L.tube([(x,yD+5.+5.4*math.sin(a),kz-7.*math.cos(a)) for a in A_],.24,'quader',seg=8,dens=5,solid=True); L.rail('Gewölberippe',[(x,yD+5.26+5.4*math.sin(a),kz-7.*math.cos(a)) for a in A_[4:13]],'metal',group='Rippe%.0f'%x)
# Westportal: zwei Pfeiler, dazwischen offen
for s in(-1,1): L.box(kx0,kx0+.9,0,8.4 if s>0 else 5.2,kz+s*6.2-.9,kz+s*6.2+.9,'quader',skip='b',dens=5)
# Ostgiebel mit Rosenfenster: Wand mit rundem Loch
RO_=(kx1,9.2,kz,3.3); gx=[(kx1-.7,-1),(kx1,1)]
def giebelring(xq,n):
    A=np.linspace(0,2*math.pi,49); o=[]
    for a in A:
        d=np.array([math.cos(a),math.sin(a)]); c=[]   # Strahl bis zum Umriss: z ±7, y 0..13 mit Schrägen zur Spitze 16.4
        for nx,ny,dd in((1,0,7.),(-1,0,7.),(0,-1,RO_[1]),(.4,1.,(16.4-RO_[1])),(-.4,1.,(16.4-RO_[1]))):
            q=d@np.array([nx,ny]);  c.append(dd/q if q>1e-6 else 1e9)
        o.append(min(c))
    for i in range(0,48,8): L.patch(orient([[(xq,RO_[1]+math.sin(A[j])*r,kz+math.cos(A[j])*r) for r in np.linspace(RO_[3],o[j],3)] for j in range(i,i+9)],lambda p:(n,0,0)),'bruch',dens=5)
    return A,o
for xq,n in gx: _A,_o=giebelring(xq,n)
for i in range(0,48,8): L.patch(orient([[(x,RO_[1]+math.sin(a)*RO_[3],kz+math.cos(a)*RO_[3]) for x in(kx1-.7,kx1)] for a in _A[i:i+9]],lambda p:(0,RO_[1]-p[1],kz-p[2])),'quader',dens=5); L.patch(orient([[(x,RO_[1]+math.sin(_A[j])*_o[j],kz+math.cos(_A[j])*_o[j]) for x in(kx1-.7,kx1)] for j in range(i,i+9)],lambda p:(0,p[1]-RO_[1]+.01,p[2]-kz)),'quader',dens=4)
for x in(kx1-.85,kx1+.15): L.tube([(x,RO_[1]+math.sin(a)*(RO_[3]+.12),kz+math.cos(a)*(RO_[3]+.12)) for a in _A[:-1]],.2,'quader',seg=8,dens=5,closed=True)
# Orgel vor dem Giebel: Kasten, Spieltisch, Pfeifen (die Pfeifen klingen im Spiel)
ORG=(43.9,0.,kz); L.box(43.3,44.7,0,2.2,kz-3.4,kz+3.4,'eiche',skip='be',dens=7); L.box(42.7,43.3,0,.85,kz-1.1,kz+1.1,'eiche',skip='be',dens=7); PFE=[]
for i in range(15): z=kz-3.05+i*.436; h=1.4+2.1*abs(math.cos(i/14*math.pi))+.25*(i%2); L.tube([(44.0,2.2,z),(44.0,2.2+h,z)],.17,'gold',seg=10,dens=6,solid=True); L.tube([(44.0,2.2+h-.02,z),(44.0,2.2+h,z)],.13,'schwarz',seg=8,dens=3) ; PFE.append([44.,round(2.2+h,2),round(z,2)])
# Aufgänge auf die Emporen, Grabplatten vor dem Portal
for z in(30.6,45.4): auf((12.4,0,z),(23.4,KD-.1,z),3.2,'Kapellenrampe','gruftb',0,(-1,1),.5) if False else auf((13.,0,z),(HPX[0],yD,z),3.2,'Kapellenrampe','gruftb',0,(1 if z>40 else -1,),.5)
for s in(-1,1): K.wall((HPX[1],kz+s*(KF+KR_)),(HPX[1],kz+s*9.8),0,yD,(1,0),'quader',dens=5)
pult(24.6,28.8,kz-9.2,kz-8.4,yD,.5,'Kirchenbank','eiche','eiche') ; pult(33.6,39.4,kz-9.2,kz-8.4,yD,.5,'Kirchenbank','eiche','eiche'); pult(27.4,33.4,kz+8.4,kz+9.2,yD,.5,'Kirchenbank','eiche','eiche')
for z in(kz-9.4,kz+9.4): pass
gel((HPX[1],kz-9.7),(HPX[1],kz-KF-KR_-.2),yD,'Empore'); gel((HPX[1],kz+KF+KR_+.2),(HPX[1],kz+9.7),yD,'Empore')
