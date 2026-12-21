"""重开已保存文件试光，所有材质和灯光都只在渲染进程内。"""
import bpy,sys,math,time
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1]
name,scale,samples,prefix,*ids=sys.argv[sys.argv.index('--')+1:]
path=p/(name+'.blend') if name!='root' else p.parents[1]/'真实校园建筑项目.blend'
bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
s=bpy.context.scene
if prefix=='D':
 cams=bpy.data.collections.get('F01 · 联检')
 exec((p/'Scripts/views.py').read_text('utf-8-sig'))
elif name=='Backup/T04_v02':
 cams=bpy.data.collections.new('F01 · 联检');s.collection.children['10_VIEWS · 审查机位'].children.link(cams)
 exec((p/'Scripts/views.py').read_text('utf-8-sig'))
s.render.resolution_percentage=int(scale)
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.render.film_transparent=False
target=p/('Preview' if prefix=='final' else 'Evidence')
def material(c):
 mat=bpy.data.materials.new('校样'+c);mat.use_nodes=True
 tree=mat.node_tree;nd=tree.nodes;link=tree.links.new
 pr=nd.get('Principled BSDF'); link(nd.new('ShaderNodeObjectInfo').outputs['Color'],pr.inputs[0])
 pr.inputs['Roughness'].default_value={'石':.29,'钢':.3,'金':.33,'铁':.39,'拱':.35,'瓷':.49,'木':.5,'铺':.56}.get(c,.71)
 pr.inputs['Metallic'].default_value={'金':.71,'钢':.68,'铁':.32,'拱':.24}.get(c,0)
 if c in ('钢','饰','轨','铁','嵌'):
    pr.inputs['Metallic'].default_value=.79
    pr.inputs['Roughness'].default_value=.265 if c in ('钢','饰','轨') else .39
 if c in ['砂','基','暖石','浅石','中石','浅灰','墙','瓷','板','路']:
    geo=nd.new('ShaderNodeNewGeometry')
    noise=nd.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=80 if c!='路' else 118
    noise.inputs['Detail'].default_value=3.1
    link(geo.outputs['Position'],noise.inputs['Vector'])
    mix=nd.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY'
    mix.inputs[0].default_value=.071 if c in ['墙','瓷','板'] else .215
    link(nd.new('ShaderNodeObjectInfo').outputs['Color'],mix.inputs[1]);link(noise.outputs['Fac'],mix.inputs[2]);link(mix.outputs[0],pr.inputs[0])
    bump=nd.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.19;bump.inputs['Distance'].default_value=.0016
    link(noise.outputs['Fac'],bump.inputs['Height']);link(bump.outputs['Normal'],pr.inputs['Normal'])
    pr.inputs['Roughness'].default_value=.6 if c!='路' else .81
 if c in ('蓝','红'):pr.inputs['Roughness'].default_value=.42
 if c=='光':
    pr.inputs['Emission Color'].default_value=(1,.927,.735,1);pr.inputs['Emission Strength'].default_value=2.6
 if c in ('窗','玻','天','清'):
    f=nd.new('ShaderNodeFresnel');f.inputs[0].default_value=1.74 if c=="窗" else 1.51
    tr=nd.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.944,.977,.97,1) if c!='窗' else (.925,.973,.981,1) if c!="清" else (.921,.973,.987,1)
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
 # 临时室内补光只在检查渲染时加入，位置对应各灯带。
 for xx,yy,power in [(38.12,-.53,128),(41.8,-.72,92),(46.62,-.53,83),(38.12,-14.52,85),(46.62,-14.52,89),(39.,85.87,55),(44.6,85.87,72),(47.44,85.87,72)]:
    lm=bpy.data.lights.new('临时面灯','AREA');lm.energy=power;lm.shape='RECTANGLE';lm.size=1.15;lm.size_y=.43;lm.color=(1,.924,.819)
    ob=bpy.data.objects.new('室内试灯',lm);s.collection.objects.link(ob);ob.location=(xx,yy,4.713)
 # 还原桥下线灯的漫射照度。检查图不保存临时光源。
 if prefix in ('柱廊','门面'):
    for xx,yy,width,power in [(35.94,35.06,4.1,117),(35.94,41.2,5.2,164),(35.94,47.26,4.1,124),(35.94,52.77,3.8,105),(38.72,41.62,4.,77),(38.72,46.12,3.2,68)]:
        lamp=bpy.data.lights.new('临时廊灯','AREA');lamp.energy=power if prefix=='柱廊' else (power*.042 if xx>37 else power*.73);lamp.shape='RECTANGLE';lamp.size=.16;lamp.size_y=width;lamp.color=(1,.935,.827)
        ob=bpy.data.objects.new('廊灯试光',lamp);s.collection.objects.link(ob);ob.location=(xx,yy,4.737)
 mats={}
 for o in s.objects:
    if o.type=='MESH' and o.get('版本') and not len(o.data.materials):
        c=o['组别'] if o.get('区域') in ('T01','T06','T05','F01','C04','G02') else '背景'
        if c=='路':o.color=(.137,.147,.169,1)
        if c=='棚':o.color=(.88,.835,.711,1)
        if c not in mats:mats[c]=material(c)
        o.data.materials.append(mats[c])

for i in sorted(map(int,ids),key=lambda x:x in [11,12,13,14,15,16,17,29,30,32,33]):
 camera=next(o for o in s.objects if o.name.startswith('ZF1_%02d_'%i))
 s.camera=camera
 for ob in s.objects:
    if ob.type=='MESH' and ob.get('版本'):
        if ob.hide_render!=bool(camera['隔离'] and ob.get('区域')!='F01'):ob.hide_render=not ob.hide_render
 if int(samples):
    s.view_settings.exposure={4:.45,5:.26,6:.45,7:.15,8:1.1,9:.82,40:.54,38:.435,37:.29,19:.35,22:.39,23:.24,24:.42,26:.36,34:.17,35:.37}.get(i,.0)
    if prefix in ('柱廊','门面'):s.view_settings.exposure={4:.89,5:1.15,6:.91,38:1.02}[i]
    sun.rotation_euler=Vector((.64,-.83,-1.16) if i in (37,38,4,5,6,8,18,19,20,24,25,26,28,34,35) else (-1.,.49,-.78) if i not in (3,7,36,27) else (-1.,-.63,-1.05)).to_track_quat('-Z','Y').to_euler()
    bg.inputs[0].default_value=(.619,.769,1.,1.)
    bg.inputs[1].default_value=.84
    light.energy=4.55
 else:
    s.display.shading.show_object_outline=False
    s.display.shading.object_outline_color=(.24,.255,.26)
    s.display.shading.shadow_intensity=.20
 s.render.resolution_x=camera['宽'];s.render.resolution_y=camera['高']
 s.render.filepath=str(target/(('' if prefix=='final' else prefix)+camera.name[4:]+'.png'))
 bpy.ops.render.render(write_still=True)
