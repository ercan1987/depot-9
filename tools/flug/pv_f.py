from scene_f import *
VW={'luft':((78,62,92),(-4,0,0),26),'luft2':((-76,48,70),(0,0,-4),24),'halle':((-53,2,-22),(-20,5,-38),14),'halle2':((-12,1.8,-26),(-44,6,-36),14),'gate':((-12,7.8,-41),(-50,7,-45),15),'gate2':((4,8,-46),(-4,7,-20),14),'keller':((-46,-5.6,-10),(-14,-7,-30),14),'keller2':((4,-5.8,-20),(-30,-7,-26),14),'dach':((2,19,-22),(-40,15,-40),15),'welle':((-24,2,10),(-42,9,-14),16),'jumbo':((30,3,38),(-6,7,14),18),'fluegel':((-19,7.2,34),(-8,6,12),15),'kabine':((-31,6.2,16),(8,5.6,16),13),'tower':((34,3,-2),(17,17,-35),15),'towero':((18,31.8,-31),(-20,12,10),15),'hangar':((40,3,-4),(44,5,-40),16),'hangari':((55,2.6,-20),(36,2,-44),14),'teich':((56,3.4,34),(40,-1,22),15),'piste':((56,3,54),(0,2,46),17),'schutz':((-24,3,38),(-44,2,26),16),'bus':((-2,2.4,-4),(-22,2,-16),15),'rampe':((34,2.6,-4),(8,-6,-11),15)}
if __name__=='__main__':
    a=sys.argv[1:]; pr='-props' in a; a=[x for x in a if x[0]!='-']; setup(); level(True,which='level'); level(True,which='decal'); cards_p(); rasen_f()
    if pr: props_f()
    sky_f(); sun_p(); lamps_f(); S=bpy.context.scene; S.view_settings.exposure=.25; S.render.image_settings.file_format='JPEG'; S.cycles.max_bounces=4; S.cycles.diffuse_bounces=3
    for k in(a or VW): p,t,l=VW[k]; cam(f'lvl/pv_{k}.jpg',p,t,l,(800,450),10)
