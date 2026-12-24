# ================= Rand der Plattform: Bordwand mit Pfosten für das Schutzfeld, darunter die Flanken der Station
Zn('Fern'); PFO=[]
def rand_(a,b,n):
    a=np.array(a,float);b=np.array(b,float); q=np.array(n,float); x0,x1=sorted((a[0],b[0])); z0,z1=sorted((a[1],b[1]))
    if n[0]: x0,x1=sorted((a[0],a[0]-n[0]*.5))
    else: z0,z1=sorted((a[1],a[1]-n[1]*.5))
    L.box(x0,x1,0,.8,z0,z1,'zebra',skip='b',dens=18); m=(a+b)/2-q*.0; L.rail('Bordwand',[(a[0]-q[0]*.0,.82,a[1]-q[1]*.0),(b[0],.82,b[1])],'ledge',group='Bordwand%.0f%.0f'%(m[0],m[1])); L.beam((a[0],.8,a[1]),(b[0],.8,b[1]),.05,.05,'steel',solid=False,dens=8,caps=True)
    k=round(math.dist(a,b)/6.2)
    for i in range(k+1):
        p=a+(b-a)*i/k-q*.25; L.tube([(p[0],.8,p[1]),(p[0],4.4,p[1])],.11,'oranger',seg=8,dens=12,solid=True); L.box(p[0]-.2,p[0]+.2,4.4,4.75,p[1]-.2,p[1]+.2,'weissr',dens=12); PFO.append([round(float(p[0]),3),round(float(p[1]),3)])
    o=-q*.5; wandl(tuple(a+o),tuple(b+o),-9.,0.,(-n[0],-n[1]),'huelle',dens=5,split=20,solid=False)
rand_((KX0,KZ0),(KX1,KZ0),(0,1)); rand_((KX0,KZ1),(KX1,KZ1),(0,-1)); rand_((KX0,KZ0),(KX0,KZ1),(1,0)); rand_((KX1,KZ0),(KX1,KZ1),(-1,0))
K.floor(KX0-.5,KX1+.5,KZ0-.5,KZ1+.5,-9.,'dunkel',up=False,dens=2,split=30,solid=False)
BORD=[[0,18.,KZ0-.5,130,60,.6],[0,18.,KZ1+.5,130,60,.6],[KX0-.5,18.,0.,.6,60,122],[KX1+.5,18.,0.,.6,60,122]]
