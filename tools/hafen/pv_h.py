from scene_h import *
VW={'luft':((78,62,92),(-6,0,-2),26),'luft2':((-70,48,60),(0,0,-4),24),'dock':((-44,1.8,9),(10,-7,-6),16),'dockboden':((-34,-6.4,1),(8,-5.6,-3),16),'schiff':((-30,3.4,15.4),(12,7,26),16),'deck':((-1,8.6,24),(-40,7,31),16),'laderaum':((-6.4,5.8,23),(-20,0,32),15),'back':((-6,6.6,34),(14,7.4,28),16),'yard':((-44,9.8,-39.8),(-8,3,-24),17),'gasse':((-22,1.7,-29),(8,2,-29.4),16),'markt':((56,3.6,-29),(38,1.4,-12),16),'pipe':((52,2.4,10),(40,1.6,-6),16),'turm':((47,2.2,13),(51,9,41),16),'kran':((-3.3,26.8,-30),(-7,24,30),16),'pumpe':((-10,-6.2,-20),(-12,-6,-46),14),'frachtraum':((-34,1.8,21.4),(-43,1.6,34),14),'ponton':((-2,2.4,56),(-24,1,38),16),'bruecke':((-44.8,12.6,37),(-56,14,27),15)}
if __name__=='__main__':
    a=sys.argv[1:]; pr='-props' in a; a=[x for x in a if x[0]!='-']; setup(); level(True,which='level'); level(True,which='decal'); cards_p(); wasser_h()
    if pr: props_h()
    sky_h(); sun_p(); lamps_h(); S=bpy.context.scene; S.view_settings.exposure=.15; S.render.image_settings.file_format='JPEG'; S.cycles.max_bounces=4; S.cycles.diffuse_bounces=3
    for k in(a or VW): p,t,l=VW[k]; cam(f'lvl/pv_{k}.jpg',p,t,l,(800,450),10)
