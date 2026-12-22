"""重开已保存文件试光，所有材质和灯光都只在渲染进程内。"""
import bpy,sys,math,time
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1]
Z,name,scale,samples,prefix,*ids=sys.argv[sys.argv.index('--')+1:]
is1=False;where=p;code='ZS4_'
path=where/(name+'.blend') if name!='root' else p.parents[1]/'真实校园建筑项目.blend'
bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
s=bpy.context.scene
if prefix in ['原','校']:
 cams=bpy.data.collections.get(Z+' · 联检')
 if not cams:
    cams=bpy.data.collections.new(Z+' · 联检');s.collection.children['10_VIEWS · 审查机位'].children.link(cams)
 saved_prefix=prefix
 exec((p/'Scripts/views.py').read_text('utf-8-sig'))
 prefix=saved_prefix
s.render.resolution_percentage=int(scale)
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.render.film_transparent=False
target=where/('Preview' if prefix=='final' else 'Evidence')
def material(c):
 mat=bpy.data.materials.new('校样'+c);mat.use_nodes=True
 tree=mat.node_tree;nd=tree.nodes;link=tree.links.new
 pr=nd.get('Principled BSDF'); link(nd.new('ShaderNodeObjectInfo').outputs['Color'],pr.inputs[0])
 pr.inputs['Roughness'].default_value={'石':.29,'钢':.3,'金':.33,'铁':.39,'拱':.35,'瓷':.49,'木':.5,'铺':.56}.get(c,.71)
 pr.inputs['Metallic'].default_value={'金':.71,'钢':.68,'铁':.32,'拱':.24}.get(c,0)
 if c in ('钢','饰','轨','铁','嵌'):
    pr.inputs['Metallic'].default_value=.79
    pr.inputs['Roughness'].default_value=.265 if c in ('钢','饰','轨') else .39
 if c in ['砂岩','棕灰','岩','面','灰砖','暖砖','米砖','深砖','砂','基','暖石','浅石','中石','浅灰','墙','瓷','板','路']:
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
 if c in ('格片','格栅'):
    pr.inputs['Roughness'].default_value=.43
    if c=='格片':
        geo=nd.new('ShaderNodeNewGeometry')
        vec=nd.new('ShaderNodeVectorMath');vec.operation='MULTIPLY';vec.inputs[1].default_value=(14,14,.8)
        link(geo.outputs[0],vec.inputs[0])
        tex=nd.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=3.1
        link(vec.outputs[0],tex.inputs[0])
        blend=nd.new('ShaderNodeMixRGB');blend.blend_type='MULTIPLY';blend.inputs[0].default_value=.52
        link(nd.new('ShaderNodeObjectInfo').outputs['Color'],blend.inputs[1]);link(tex.outputs[0],blend.inputs[2]);link(blend.outputs[0],pr.inputs[0])
 if c=='磨石':
    geo=nd.new('ShaderNodeNewGeometry');sep=nd.new('ShaderNodeSeparateXYZ')
    link(geo.outputs[0],sep.inputs[0])
    tex=nd.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=168;tex.inputs['Detail'].default_value=1.5
    link(geo.outputs[0],tex.inputs[0]);g0=nd.new('ShaderNodeValToRGB');link(tex.outputs[0],g0.inputs[0])
    cr=g0.color_ramp;cr.elements[0].position=.305;cr.elements[1].position=.65
    cr.elements[0].color=(.166,.143,.128,1);cr.elements[1].color=(.534,.478,.408,1)
    def op(kind,a,b=0):
        node=nd.new('ShaderNodeMath');node.operation=kind
        link(a,node.inputs[0])
        if isinstance(b,(int,float)):node.inputs[1].default_value=b
        else:link(b,node.inputs[1])
        return node.outputs[0]
    lines=[op('LESS_THAN',op('FRACT',op('DIVIDE',sep.outputs[axis],.9)),.0042) for axis in (0,1)]
    nor=nd.new('ShaderNodeSeparateXYZ');link(geo.outputs['Normal'],nor.inputs[0]);mask=op('MULTIPLY',op('GREATER_THAN',nor.outputs[2],.6),op('MAXIMUM',*lines))
    mx=nd.new('ShaderNodeMixRGB');link(mask,mx.inputs[0]);link(g0.outputs[0],mx.inputs[1]);mx.inputs[2].default_value=(.116,.111,.102,1)
    link(mx.outputs[0],pr.inputs[0]);pr.inputs['Roughness'].default_value=.318
 if c in ('标金','古铜','肋','墨字'):
    pr.inputs['Metallic'].default_value=.67 if c=='标金' else .38
    pr.inputs['Roughness'].default_value=.34 if c=='标金' else .415
 if c in ('暖光','灯红'):
    pr.inputs['Emission Color'].default_value=(1,.68,.31,1) if c=='暖光' else (1,.043,.011,1)
    pr.inputs['Emission Strength'].default_value=3.7 if c=='暖光' else .24
 if c in ('蓝','红'):pr.inputs['Roughness'].default_value=.42
 if c in ('枣木','岩','柏','花叶','格栅','草','树皮','紫叶','冬青','黄杨','暖木','橡木','深木','赤木','棕木'):
    geo=nd.new('ShaderNodeNewGeometry')
    wood=c.endswith('木') or c=='格栅'
    mix=nd.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.67 if wood else .088 if c=='岩' else .86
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
 if c in ('光','灯带','球灯'):
    pr.inputs['Emission Color'].default_value=(1,.927,.735,1);pr.inputs['Emission Strength'].default_value=2.6
 if c in ('窗','玻','天','清','雾玻','幕玻'):
    f=nd.new('ShaderNodeFresnel');f.inputs[0].default_value=1.74 if c=="窗" else (1.84 if c=="雾玻" else 1.51)
    tr=nd.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.944,.977,.97,1) if c!='窗' else (.925,.973,.981,1) if c!="清" else (.921,.973,.987,1)
    if c=='雾玻':tr.inputs[0].default_value=(.532,.664,.739,1)
    if c=='幕玻':tr.inputs[0].default_value=(.434,.524,.52,1)
    if c=='清':tr.inputs[0].default_value=(.822,.88,.921,1)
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
 s.cycles.use_auto_tile=False;s.cycles.use_adaptive_sampling=False;s.render.use_persistent_data=True
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 s.world=bpy.data.worlds.new('试光');s.world.use_nodes=True
 w=s.world.node_tree;bg=w.nodes.get('Background');bg.inputs[0].default_value=(.68,.805,1,1);bg.inputs[1].default_value=.72
 light=bpy.data.lights.new('侧照','SUN');light.energy=4.3;light.angle=.075;light.color=(1,.913,.784)
 sun=bpy.data.objects.new('试光',light);s.collection.objects.link(sun)
 # 临时漫射布光，不写入检查点
 def area(x,y,z,hue,watts,width):
    lm=bpy.data.lights.new('临时补光','AREA');lm.energy=watts;lm.size=width;lm.color=hue
    ob=bpy.data.objects.new('试光',lm);s.collection.objects.link(ob);ob.location=(x,y,z)
 # 天际亮度沿仰角平滑变化，仅对相机生效。夜景另加临时洗墙试灯。
 nd=w.nodes;link=w.links.new
 vec=nd.new('ShaderNodeTexCoord');sep=nd.new('ShaderNodeSeparateXYZ');link(vec.outputs['Generated'],sep.inputs[0])
 ramp=nd.new('ShaderNodeValToRGB');link(sep.outputs['Z'],ramp.inputs[0]);ramp.color_ramp.elements[1].position=.4
 sky=nd.new('ShaderNodeBackground');link(ramp.outputs[0],sky.inputs[0]);sky.inputs[1].default_value=1.32
 mix=nd.new('ShaderNodeMixShader');lp=nd.new('ShaderNodeLightPath')
 link(lp.outputs[0],mix.inputs[0]);link(bg.outputs[0],mix.inputs[1]);link(sky.outputs[0],mix.inputs[2]);link(mix.outputs[0],nd.get('World Output').inputs[0])
 mats={}
 for o in s.objects:
    if o.type=='MESH' and o.get('版本') and not len(o.data.materials):
        c=o['组别'] if o.get('区域') in ('T01','T06','T05','T02','T03','T04','F01','C04','G02','T07','G01','L01','L02','S04') else '背景'
        if o.get('区域')==Z and ('折廊楼板' in o.name or '三角补板' in o.name or '车口平板' in o.name or '桥梯踏板' in o.name) and o.get('层位')!='RF':c='磨石'
        if c=='路':o.color=(.137,.147,.169,1)
        if c=='棚':o.color=(.88,.835,.711,1)
        if c not in mats:mats[c]=material(c)
        o.data.materials.append(mats[c])

 if prefix not in ['原','校']:
    import json
    night='36' in ids
    assert not night or len(ids)==1
    for x,y,z in json.loads((p/'Evidence/layout.json').read_text('utf8'))['照明']:
        area(x,y,z-.034,(1.,.714,.427) if night else (1.,.858,.703),133 if night else 81,1.44)
    for dy in [-5.82,0,5.82]:area(-40.88,-31.755+dy,7.54,(1.,.807,.65),85,1.6)
for i in sorted(map(int,ids),key=lambda x:x in [11,12,13,14,15,16,17,29,30,32,33]):
 camera=next(o for o in s.objects if o.name.startswith(code+'%02d_'%i))
 s.camera=camera
 for ob in s.objects:
    if ob.type=='MESH' and ob.get('版本'):
        if ob.hide_render!=bool(camera['隔离'] and ob.get('区域')!=Z):ob.hide_render=not ob.hide_render
 if int(samples):
    back=i in (3,4,6,7,10,20,21,25,28,30,32,33)
    s.view_settings.exposure=-.017 if i!=36 else 1.16
    sun.rotation_euler=Vector((.90,-.45,-.98) if back else (-1.,-.64,-1.13)).to_track_quat('-Z','Y').to_euler()
    bg.inputs[0].default_value=(.56,.74,1.,1.) if i!=36 else (.22,.366,.75,1)
    bg.inputs[1].default_value=.94 if i!=36 else .245
    light.energy=4.06 if i!=36 else .021
    ramp.color_ramp.elements[0].color=(.74,.85,1.,1.) if i!=36 else (.157,.19,.315,1.)
    ramp.color_ramp.elements[1].color=(.148,.318,.666,1.) if i!=36 else (.039,.079,.197,1.)
    sky.inputs[1].default_value=1.41 if i!=36 else .117

    light.color=(1,.617,.367) if i==36 else (1,.913,.784)
 else:
    s.display.shading.show_object_outline=False
    s.display.shading.object_outline_color=(.24,.255,.26)
    s.display.shading.shadow_intensity=.20
 s.render.resolution_x=camera['宽'];s.render.resolution_y=camera['高']
 s.render.filepath=str(target/(('' if prefix=='final' else prefix)+camera.name[4:]+'.png'))
 bpy.ops.render.render(write_still=True)
