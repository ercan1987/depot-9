def wall_d(name,a,b,y,h,off,dens=10):   # a,b=(x,z) links->rechts aus Sicht des Betrachters
    decal(name,(a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+h,b[1]),(a[0],y+h,a[1]),dens=dens)
wall_d('keller',(-6,-KZ+.02),(1.0-7+8,-KZ+.02),CY+1.0,2.0,0); wall_d('graf6',(20,KZ-.02),(13.5,KZ-.02),CY+.9,2.1,0) ; wall_d('graf1',(-22,KZ-.02+.0),(-27,KZ-.02),CY+.9,2.0,0)
wall_d('ratte',(-30.6,-KZ+.02),(-25.6,-KZ+.02),CY+.7,2.4,0); wall_d('graf2',(-KX+.02,-12.),(-KX+.02,-12.9),CY+.9,.4,0)
wall_d('graf5',(33.,-18.28),(38.,-18.28),CY+.8,1.5,0); wall_d('pfeilk',(38.,-15.32),(35.4,-15.32),CY+1.0,1.3,0)
wall_d('depot',(-30.76,4.4),(-30.76,-4.4),RY+.95,2.6,0,8); wall_d('depot',(-31.04,-4.4),(-31.04,4.4),RY+.95,2.6,0,6)
fl('pfeil',-29,-25.6,-.9+16.6,.9+16.6,.006); fl('haz',-25.1,-24.6,14.9,18.3,.006); fl('haz',1.05,1.45,-12.4,-9.2,.006); fl('haz',6.55,6.95,-12.4,-9.2,.006)
L.grp=0
wall_d('graf6',(6.6,-Z+.02),(12.,-Z+.02),GY+.45,1.9,0) if False else None
wall_d('hoch',(-31.98,-1.),(-31.98,-4.4),AY+1.9,1.1,0) if False else None
L.grp=1
