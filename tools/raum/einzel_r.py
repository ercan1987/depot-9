import bpy,sys,os,shutil; from mathutils import Vector
MO='/home/claude/dl/mod/'
for name,neu,pick in(('shrub_02','busch_a',None),('pachira_aquatica_01','pachira_a',None)):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f'{MO}{name}/1k/{name}_1k.gltf'); ms=[o for o in bpy.data.objects if o.type=='MESH']
    for o in ms: print('OBJ',o.name,len(o.data.polygons),[round(v,2) for v in o.dimensions],[round(v,2) for v in o.matrix_world.translation])
    k=sorted(ms,key=lambda o:-o.dimensions.z)[min(1,len(ms)-1)]
    ex=[o for o in ms if (o.matrix_world.translation-k.matrix_world.translation).length<.05]
    for o in ms:
        if o not in ex: bpy.data.objects.remove(o)
    for o in ex: o.parent=None; o.location=(0,0,0)
    z=f'{MO}{neu}/1k'; shutil.rmtree(f'{MO}{neu}',ignore_errors=True); os.makedirs(z); bpy.ops.export_scene.gltf(filepath=f'{z}/{neu}_1k.gltf',export_format='GLTF_SEPARATE',export_texture_dir='textures',export_yup=True); print('OBJ ->',neu,[o.name for o in ex])
