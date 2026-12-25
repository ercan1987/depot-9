# ================= Außenseite der Ringmauer, unsichtbare Grenze über den Zinnen
Zn('Fern')
for a,b,n in(((KX0,KZ0),(KX1,KZ0),(0,-1)),((KX0,KZ1),(KX1,KZ1),(0,1)),((KX0,KZ0),(KX0,KZ1),(-1,0)),((KX1,KZ0),(KX1,KZ1),(1,0))): wandl(a,b,-9.,GY,n,'mauer',dens=3,split=30,solid=False)
BORD=[[0,26.,KZ0-.3,130,60,.6],[0,26.,KZ1+.3,130,60,.6],[KX0-.3,26.,0.,.6,60,122],[KX1+.3,26.,0.,.6,60,122]]
