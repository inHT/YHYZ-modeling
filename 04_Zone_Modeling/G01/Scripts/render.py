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
 cams=bpy.data.collections.get('G01 · 联检')
 exec((p/'Scripts/views.py').read_text('utf-8-sig'))
elif name=='Backup/T07_v01':
 cams=bpy.data.collections.new('G01 · 联检');s.collection.children['10_VIEWS · 审查机位'].children.link(cams)
 exec((p/'Scripts/views.py').read_text('utf-8-sig'))
if prefix=='详查':
 cams=bpy.data.collections.get('G01 · 联检')
 exec((p/'Scripts/views.py').read_text('utf-8-sig').split("cam(1,'临街正面'")[0])
 cam(41,'落水口',(22.2,2.99,14.35),(23.76,4.25,12.31),44)
 cam(42,'字背固定',(1.392,-6.074,9.214),(.135,-6.058,9.31),23,cut=.02)
 cam(43,'伸缩扇与门窗',(5.1,1.65,1.27),(8.13,3.81,1.008),33)
 cam(44,'题板挂接',(11.48,-6.92,1.611),(13.02,-6.803,1.28),44)
 cam(45,'墙窗竖缝',(7.78,-2.597,2.933),(9.234,-1.513,3.265),36)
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
 if c in ['岩','面','灰砖','暖砖','米砖','深砖','砂','基','暖石','浅石','中石','浅灰','墙','瓷','板','路']:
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
 if c in ('标金','古铜','肋','墨字'):
    pr.inputs['Metallic'].default_value=.67 if c=='标金' else .38
    pr.inputs['Roughness'].default_value=.34 if c=='标金' else .415
 if c in ('暖光','灯红'):
    pr.inputs['Emission Color'].default_value=(1,.68,.31,1) if c=='暖光' else (1,.043,.011,1)
    pr.inputs['Emission Strength'].default_value=3.7 if c=='暖光' else .24
 if c in ('蓝','红'):pr.inputs['Roughness'].default_value=.42
 if c in ('岩','柏','花叶','格栅','草','树皮','紫叶','冬青','黄杨','暖木','橡木','深木','赤木','棕木'):
    geo=nd.new('ShaderNodeNewGeometry')
    wood=c.endswith('木') or c=='格栅'
    mix=nd.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.67 if wood else .32 if c=='岩' else .86
    link(nd.new('ShaderNodeObjectInfo').outputs['Color'],mix.inputs[1])
    uv=nd.new('ShaderNodeVectorMath');uv.operation='MULTIPLY';uv.inputs[1].default_value=(6,.89,5) if wood else (1,1,1)
    link(geo.outputs['Position'],uv.inputs[0])
    for k in range(2):
        tex=nd.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=2.35 if not k else (15 if wood else 68)
        tex.inputs['Detail'].default_value=4
        link(uv.outputs[0],tex.inputs[0])
        ramp=nd.new('ShaderNodeValToRGB');link(tex.outputs[0],ramp.inputs[0]);v=ramp.color_ramp
        v.elements[0].position=.26 if not k else .385;v.elements[1].position=.72 if not k else .614
        v.elements[0].color=(.25,.20,.14,1);v.elements[1].color=(1.65,1.58,1.18,1)
        if not k:link(ramp.outputs[0],mix.inputs[2])
        else:
            bump=nd.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.21 if wood else .66;bump.inputs['Distance'].default_value=.0011 if wood else .0029 if c=='岩' else .009
            link(ramp.outputs[0],bump.inputs['Height']);link(bump.outputs[0],pr.inputs['Normal'])
            mx=nd.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.32 if wood else .39 if c=='岩' else .64
            link(mix.outputs[0],mx.inputs[1]);link(ramp.outputs[0],mx.inputs[2]);link(mx.outputs[0],pr.inputs[0])
 if c=='光':
    pr.inputs['Emission Color'].default_value=(1,.927,.735,1);pr.inputs['Emission Strength'].default_value=2.6
 if c in ('窗','玻','天','清','雾玻'):
    f=nd.new('ShaderNodeFresnel');f.inputs[0].default_value=1.74 if c=="窗" else (1.84 if c=="雾玻" else 1.51)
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
 # 临时中灰底延伸出街景画面，门岗内补光。均不写盘。
 bpy.ops.mesh.primitive_plane_add(size=1300,location=(-116,-28,-.003))
 floor=bpy.context.object;floor.color=(.219,.234,.243,1);floor.data.materials.append(material('路'))
 for sg in [-1,1]:
    lm=bpy.data.lights.new('临时补光','AREA');lm.energy=99;lm.size=3.2
    ob=bpy.data.objects.new('门岗试光',lm);s.collection.objects.link(ob);ob.location=(-116.07+(sg*13+1)/2**.5,-28.47+(1-sg*13)/2**.5,3.32)
 if name!='Backup/T07_v01':exec((p/'Scripts/leaf.py').read_text('utf-8-sig'))
 # 天际亮度沿仰角平滑变化，仅对相机生效。夜景另加临时洗墙试灯。
 nd=w.nodes;link=w.links.new
 vec=nd.new('ShaderNodeTexCoord');sep=nd.new('ShaderNodeSeparateXYZ');link(vec.outputs['Generated'],sep.inputs[0])
 ramp=nd.new('ShaderNodeValToRGB');link(sep.outputs['Z'],ramp.inputs[0]);ramp.color_ramp.elements[1].position=.4
 sky=nd.new('ShaderNodeBackground');link(ramp.outputs[0],sky.inputs[0]);sky.inputs[1].default_value=1.32
 mix=nd.new('ShaderNodeMixShader');lp=nd.new('ShaderNodeLightPath')
 link(lp.outputs[0],mix.inputs[0]);link(bg.outputs[0],mix.inputs[1]);link(sky.outputs[0],mix.inputs[2]);link(mix.outputs[0],nd.get('World Output').inputs[0])
 wash=[]
 for x in [-12,-6,0,6,12]:
    lm=bpy.data.lights.new('夜校样','AREA');lm.shape='RECTANGLE';lm.size=4.95;lm.size_y=.367;lm.energy=0;lm.color=(1,.77,.49)
    ob=bpy.data.objects.new('临时檐墙洗光',lm);s.collection.objects.link(ob)
    ob.location=(-116.07+(x-7.83)/2**.5,-28.47+(-7.83-x)/2**.5,7.11)
    ob.rotation_euler=Vector((1,1,1.48)).to_track_quat('-Z','Y').to_euler();wash.append(lm)
 mats={}
 for o in s.objects:
    if o.type=='MESH' and o.get('版本') and not len(o.data.materials):
        c=o['组别'] if o.get('区域') in ('T01','T06','T05','T02','T03','T04','F01','C04','G02','T07','G01') else '背景'
        if c=='路':o.color=(.137,.147,.169,1)
        if c=='棚':o.color=(.88,.835,.711,1)
        if c not in mats:mats[c]=material(c)
        o.data.materials.append(mats[c])

for i in sorted(map(int,ids),key=lambda x:x in [11,12,13,14,15,16,17,29,30,32,33]):
 camera=next(o for o in s.objects if o.name.startswith('ZG1_%02d_'%i))
 s.camera=camera
 for ob in s.objects:
    if ob.type=='MESH' and ob.get('版本'):
        if ob.hide_render!=bool(camera['隔离'] and ob.get('区域')!='G01'):ob.hide_render=not ob.hide_render
 if int(samples):
    back=i in [4,10,18,19,20,21,26,30,31]
    s.view_settings.exposure=.38 if i!=36 else 1.18
    sun.rotation_euler=Vector((-.91,-.23,-.91) if back else (.207,1.07,-1.055)).to_track_quat('-Z','Y').to_euler()
    bg.inputs[0].default_value=(.56,.74,1.,1.) if i!=36 else (.22,.366,.75,1)
    bg.inputs[1].default_value=.94 if i!=36 else .32
    light.energy=4.06 if i!=36 else .42
    ramp.color_ramp.elements[0].color=(.74,.85,1.,1.) if i!=36 else (.44,.283,.215,1.)
    ramp.color_ramp.elements[1].color=(.148,.318,.666,1.) if i!=36 else (.039,.079,.197,1.)
    sky.inputs[1].default_value=1.41 if i!=36 else .48
    for lum in wash:lum.energy=174 if i==36 else 0
    light.color=(1,.617,.367) if i==36 else (1,.913,.784)
 else:
    s.display.shading.show_object_outline=False
    s.display.shading.object_outline_color=(.24,.255,.26)
    s.display.shading.shadow_intensity=.20
 s.render.resolution_x=camera['宽'];s.render.resolution_y=camera['高']
 s.render.filepath=str(target/(('' if prefix=='final' else prefix)+camera.name[4:]+'.png'))
 bpy.ops.render.render(write_still=True)
