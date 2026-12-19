"""重开已保存文件试光，所有材质和灯光都只在渲染进程内。"""
import bpy,sys,math,time
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1]
name,scale,samples,prefix,*ids=sys.argv[sys.argv.index('--')+1:]
path=p/(name+'.blend') if name!='root' else p.parents[1]/'真实校园建筑项目.blend'
bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
s=bpy.context.scene
if not s.camera.name.startswith('Z01_'):
 cams=s.collection
 exec((p/'Scripts/views.py').read_text('utf8'))
s.render.resolution_percentage=int(scale)
target=p/('Preview' if prefix=='final' else 'Evidence')
def material(c):
 mat=bpy.data.materials.new('校样'+c);mat.use_nodes=True
 tree=mat.node_tree;nd=tree.nodes;link=tree.links.new
 pr=nd.get('Principled BSDF'); link(nd.new('ShaderNodeObjectInfo').outputs['Color'],pr.inputs[0])
 pr.inputs['Roughness'].default_value={'石':.29,'钢':.3,'金':.33,'铁':.39,'拱':.35,'瓷':.49,'木':.5,'铺':.56}.get(c,.71)
 pr.inputs['Metallic'].default_value={'金':.71,'钢':.68,'铁':.32,'拱':.24}.get(c,0)
 if c in ('窗','玻','天'):
    f=nd.new('ShaderNodeFresnel');f.inputs[0].default_value=1.74 if c=="窗" else 1.51
    tr=nd.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.944,.977,.97,1) if c!='窗' else (.937,.974,.989,1)
    gl=nd.new('ShaderNodeBsdfAnisotropic');gl.inputs['Roughness'].default_value=.067
    geo=nd.new('ShaderNodeNewGeometry')
    limiter=nd.new('ShaderNodeMath');limiter.operation='SUBTRACT';limiter.use_clamp=True
    link(f.outputs[0],limiter.inputs[0]);link(geo.outputs['Backfacing'],limiter.inputs[1])
    mix=nd.new('ShaderNodeMixShader');link(limiter.outputs[0],mix.inputs[0]);link(tr.outputs[0],mix.inputs[1]);link(gl.outputs[0],mix.inputs[2]);link(mix.outputs[0],nd.get('Material Output').inputs[0])
 return mat
if int(samples):
 prefs=bpy.context.preferences.addons['cycles'].preferences
 prefs.compute_device_type='OPTIX';prefs.refresh_devices()
 for d in prefs.devices:d.use=d.type=='OPTIX'
 s.render.engine='CYCLES';s.cycles.device='GPU'
 s.cycles.sample_clamp_indirect=5.0;s.cycles.samples=int(samples);s.cycles.use_denoising=True;s.cycles.max_bounces=6;s.cycles.diffuse_bounces=5;s.cycles.transparent_max_bounces=16
 s.cycles.use_adaptive_sampling=False;s.render.use_persistent_data=True
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 s.world=bpy.data.worlds.new('试光');s.world.use_nodes=True
 w=s.world.node_tree;bg=w.nodes.get('Background');bg.inputs[0].default_value=(.68,.805,1,1);bg.inputs[1].default_value=.72
 light=bpy.data.lights.new('侧照','SUN');light.energy=4.3;light.angle=.075;light.color=(1,.913,.784)
 sun=bpy.data.objects.new('试光',light);s.collection.objects.link(sun)
 mats={}
 for o in s.objects:
    if o.type=='MESH' and o.get('版本') and not len(o.data.materials):
        c=o['组别'] if o.get('区域') in ('T01','T06') else '背景'
        if c not in mats:mats[c]=material(c)
        o.data.materials.append(mats[c])
for i in map(int,ids):
 camera=next(o for o in s.objects if o.name.startswith('Z01_%02d_'%i))
 s.camera=camera
 for ob in s.objects:
    if ob.type=='MESH' and ob.get('版本') and ob.get('区域')!='T01':ob.hide_render=camera['隔离']
 if int(samples):
    bg.inputs[1].default_value=1.12 if i in (5,6,7,8,9,10,21,23) else .72
    s.view_settings.exposure={5:.65,6:.58,7:2.95,8:1.87,9:2.37,10:2.82,21:.61,23:1.1}.get(i,-.12)
    sun.rotation_euler=Vector((.58,1,-1.02) if i in (2,5,6,7,9,17,18,20,21,24) else (-.66,-1.05,-1.06)).to_track_quat('-Z','Y').to_euler()
 if int(samples):light.color=(1,.93,.82)
 if int(samples) and i in (9,10,23):
    light.energy=2.8
 else:
    if int(samples):light.energy=4.3
 s.render.resolution_x=camera['宽'];s.render.resolution_y=camera['高']
 s.render.filepath=str(target/(('' if prefix=='final' else prefix)+camera.name[4:]+'.png'))
 bpy.ops.render.render(write_still=True)
