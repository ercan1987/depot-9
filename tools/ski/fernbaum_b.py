# Bild einer verschneiten Tanne für die fernen Hänge (Mondlicht von links, durchsichtiger Grund)
from scene_b import *; import cv2
setup(); s=bpy.context.scene; DK['baum']=[[0.,0.,0.,10.,.4]]; o,_=cards_p()[0]
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.34,.50,.80,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
l=bpy.data.objects.new('l',bpy.data.lights.new('l','SUN')); l.data.energy=2.6; l.data.color=(.75,.86,1); l.rotation_euler=(.95,-.75,0); s.collection.objects.link(l)
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(c); c.data.type='ORTHO'; c.data.ortho_scale=10.6; c.location=(0,-20,5.05); c.rotation_euler=(math.pi/2,0,0); s.camera=c
s.render.film_transparent=True; s.render.engine='CYCLES'; s.cycles.samples=48; s.cycles.use_denoising=False; s.render.resolution_x=256; s.render.resolution_y=512; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.view_settings.view_transform='Standard'; s.render.filepath=os.path.abspath('cards/fernbaum.png'); bpy.ops.render.render(write_still=True)
a=cv2.imread('cards/fernbaum.png',-1).astype('f'); al=a[...,3:]/255; k=cv2.GaussianBlur(a[...,:3]*al,(0,0),6)/np.maximum(cv2.GaussianBlur(al[...,0],(0,0),6),1e-3)[...,None]; a[...,:3]=np.where(al>.6,a[...,:3],k); a[...,3]=np.clip(a[...,3]*1.2,0,255); cv2.imwrite('cards/fernbaum.png',a.clip(0,255).astype(np.uint8)); cv2.imwrite('s.jpg',(a[...,:3]*al+90*(1-al)).astype(np.uint8))
