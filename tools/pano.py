# Spiegelungs-Panoramen aus der Mitte von Halle und Hof
import sys; from scene import *; import cv2
SP=int(sys.argv[1]) if len(sys.argv)>1 else 24
bpy.ops.wm.open_mainfile(filepath=os.path.abspath('lvl/baked.blend')); s=bpy.context.scene
for o in bpy.data.objects:
    if o.type=='LIGHT': o.hide_render=False
s.world.node_tree.nodes['Background'].inputs[1].default_value=1.0
s.render.engine='CYCLES'; s.cycles.samples=SP; s.cycles.use_denoising=True; s.render.resolution_x=1024; s.render.resolution_y=512; s.render.image_settings.file_format='OPEN_EXR'
c=bpy.data.cameras.new('p'); o=bpy.data.objects.new('p',c); s.collection.objects.link(o); s.camera=o; c.type='PANO'; c.panorama_type='EQUIRECTANGULAR'; o.rotation_euler=(math.pi/2,0,0)
for n,p,g in(('hall',(0,3,5.6),4.),('yard',(50,1.6,-2),8.),('cellar',(-4,-5.4,0),2.),('roof',(11,15.2,0),8.)):
    o.location=gb(p); s.render.filepath=os.path.abspath(f'lvl/pano_{n}.exr'); bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(s.render.filepath); a=np.empty(1024*512*4,'f'); im.pixels.foreach_get(a); a=a.reshape(512,1024,4)[::-1,:,:3].copy()
    # Kamera blickt nach +Y(Blender); Bildmitte = +Y, u wächst nach rechts (+X). Ziel: u=atan2(z,x)/2pi+.5 in Godot-Achsen
    u=(np.arange(1024)+.5)/1024; th=(u-.5)*2*np.pi; x,z=np.cos(th),np.sin(th); bx,by=x,-z; az=np.arctan2(bx,by); su=(az/(2*np.pi)+.5)*1024-.5
    m=np.tile(su.astype('f'),(512,1)); v=np.tile(np.arange(512,dtype='f')[:,None],(1,1024)); a=cv2.remap(a,m,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    cv2.imwrite(f'out/pano_{n}.png',(np.sqrt(np.clip(a/g,0,1))*255+.5).astype(np.uint8)[...,::-1]); print(n,a.mean((0,1)))
