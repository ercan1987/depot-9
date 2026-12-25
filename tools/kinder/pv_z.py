from scene_z import *
VW={'raum':((44,34,46),(-14,6,-14),16),'raum2':((-30,30,46),(16,8,-30),15),'raum3':((30,5,30),(-20,8,-20),17),'tepp':((14,4,30),(-10,1,0),17),'burg':((40,6,20),(24,4,-2),20),'bett':((-38,18,18),(-54,11,-30),17),'bett2':((-60,14,-20),(-44,14,-46),20),'unter':((-38,3,12),(-58,2,-30),16),'haus':((-4,8,-8),(-4,8,-36),17),'haus2':((-20,3,-29),(4,2,-38),14),'tisch':((42,24,6),(56,17,-28),16),'tisch2':((44,19,-52),(56,18,-10),16),'regal':((-14,20,18),(-40,18,48),15),'regal2':((-58,38,43),(-20,35,50),16),'schrank':((26,44,28),(60,38,50),16),'schrank2':((30,4,22),(35,8,46),16),'maus':((57,-7,16),(4,-10,44),14),'maus2':((-4,-7,50),(30,-11,20),14),'krak':((-22,-53,-15),(10,-58,8),14),'krak2':((22,-55,14),(-10,-57,-10),14),'fenst':((30,26,-30),(-10,22,-52),17),'murm':((20,12,40),(-20,18,0),17)}
if __name__=='__main__':
    a=sys.argv[1:]; pr='-props' in a; a=[x for x in a if x[0]!='-']; setup(); level(True,which='level'); level(True,which='decal'); boden_s()
    if pr: props_s()
    sky_s(); sun_p(); lamps_s(); S=bpy.context.scene; S.view_settings.exposure=float(__import__('os').environ.get('EX','1.0')); S.render.image_settings.file_format='JPEG'; S.cycles.max_bounces=4; S.cycles.diffuse_bounces=3; S.cycles.use_light_tree=True
    for k in(a or VW): p,t,l=VW[k]; cam(f'lvl/pv_{k}.jpg',p,t,l,(800,450),14)
