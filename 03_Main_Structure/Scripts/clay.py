"""一次性实体模型试光。仅本次后台预览，既不保存材质也不写回校舍。"""
import bpy,sys
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[1]
tag,frac,*ids=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.open_mainfile(filepath=str(p/(tag+'.blend')),use_scripts=False)
s=bpy.context.scene
prefs=bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX'
prefs.refresh_devices()
for d in prefs.devices:
    print(d.type,d.name)
    d.use=d.type=='OPTIX'
s.render.engine='CYCLES';s.cycles.device='GPU'
s.cycles.samples=12 if frac=='100' else 4
s.cycles.use_denoising=True;s.cycles.max_bounces=4;s.cycles.diffuse_bounces=3
s.cycles.use_adaptive_sampling=False
s.render.use_persistent_data=True
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.view_settings.exposure=-.29
s.world=bpy.data.worlds.new('白模');s.world.use_nodes=True
world=s.world.node_tree.nodes.get('Background')
world.inputs[0].default_value=(.74,.845,1,1)
world.inputs[1].default_value=.55
light=bpy.data.lights.new('模型投影','SUN');light.energy=5.1;light.angle=.066;light.color=(1,.93,.81)
sun=bpy.data.objects.new('试光',light);s.collection.objects.link(sun)
mat=bpy.data.materials.new('结构色');mat.use_nodes=True
nd=mat.node_tree.nodes;info=nd.new('ShaderNodeObjectInfo')
sh=nd.get('Principled BSDF')
mat.node_tree.links.new(info.outputs['Color'],sh.inputs[0])
sh.inputs['Roughness'].default_value=.88
for o in s.objects:
    if o.type=='MESH' and o.get('区域')!=None and not len(o.data.materials):o.data.materials.append(mat)
rooflight=bpy.data.materials.new('采光开口试光')
rooflight.use_nodes=True
pr=rooflight.node_tree.nodes.get('Principled BSDF')
pr.inputs['Base Color'].default_value=(.22,.43,.52,1)
pr.inputs['Emission Color'].default_value=(.78,.91,1,1)
pr.inputs['Emission Strength'].default_value=0
bpy.data.objects['T06_RF_采光顶包络'].data.materials[0]=rooflight
bpy.ops.mesh.primitive_plane_add(size=4800,location=(0,0,-.83))
o=bpy.context.object;o.color=(.30,.34,.37,1);o.data.materials.append(mat)
print('投影检查',light.use_shadow,sun.hide_render,sun.visible_shadow,s.render.use_simplify,s.render.use_compositing)
for i in ids:
    cam=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(i+'_'))
    s.camera=cam
    pr.inputs['Emission Strength'].default_value=2.6 if i=='16' else 0
    s.view_settings.exposure={'16':1.15,'17':.45,'19':.35,'22':.25}.get(i,-.29)
    s.render.resolution_x=cam['宽'];s.render.resolution_y=cam['高']
    s.render.resolution_percentage=int(frac)
    dx,dy= (-.91,.59) if i in ['07','09','10','15','18','19','20','21','22'] else (.85,-.44)
    sun.rotation_euler=Vector((dx,dy,-1.16)).to_track_quat('-Z','Y').to_euler()
    s.render.filepath=str((p/'Preview' if frac=='100' else p/'Evidence')/('白模_'+cam.name+'.png'))
    bpy.ops.render.render(write_still=True)
