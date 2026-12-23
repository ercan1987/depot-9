from scene_p import *
VW={'start':((0,6.4,42),(0,3,0),16),'platz':((14,7,28),(-14,1,-12),18),'nord':((10,9,-2),(-14,6,-36),17),'ost':((22,9,26),(50,8,-20),16),'pool':((10,8,8),(32,0,-10),18),'geist':((-14,5,10),(-30,4,2),18),'gang':((-29.5,2.2,4),(-44,1.5,3),14),'oben':((-29.,7.4,-6),(-40,6,8),14),'tunnel':((-9,-2.6,2),(12,-4.6,11),14),'gang2':((15,-2.6,5.8),(40,-4,5.6),14),'luft':((-60,46,60),(0,0,-4),24),'buden':((22,3.4,20),(38,1.6,29),18),'rad':((-14,6,-8),(-36,8,-24),16),'scoot':((-12,4,24),(-30,2.4,27),16),'gipfel':((44,26.6,-34.6),(10,3,0),15),'bahnhof':((44,3.4,28),(52,2,4),16),'kulisse':((-31,-2.8,3),(-45,-4,12),14)}
if __name__=='__main__':
    a=sys.argv[1:]; pr='-props' in a; a=[x for x in a if x[0]!='-']; setup(); level(True,which='level'); level(True,which='decal'); proxy_p().visible_camera=False; cards_p()
    if pr: props_p()
    sky_p(); sun_p(); lamps_p(1.); S=bpy.context.scene; S.view_settings.exposure=.5; S.render.image_settings.file_format='JPEG'; S.cycles.max_bounces=4; S.cycles.diffuse_bounces=3
    for k in(a or VW): p,t,l=VW[k]; cam(f'lvl/pv_{k}.jpg',p,t,l,(800,450),10)
