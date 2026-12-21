"""重开已保存文件试光，所有材质和灯光都只在渲染进程内。"""
import bpy,sys,math,time
from mathutils import Vector
from pathlib import Path
q,name,scale,samples,prefix,*ids=sys.argv[sys.argv.index('--')+1:]
base=Path(__file__).resolve().parent;p=base.parents[1]/q
import json
dy=json.loads((p/'Evidence/parts.json').read_text('utf8'))['dy']
path=p/(name+'.blend') if name!='root' else p.parents[1]/'真实校园建筑项目.blend'
bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
s=bpy.context.scene
if prefix=='原':
 cams=bpy.data.collections.new(q+' · 预检');s.collection.children['10_VIEWS · 审查机位'].children.link(cams)
 pref=prefix;prefix='Z'+q[1:]+'_';exec((base/'views.py').read_text('utf-8-sig'));prefix=pref
s.render.resolution_percentage=int(scale)
target=p/('Preview' if prefix=='final' else 'Evidence')
def material(c):
 mat=bpy.data.materials.new('校样'+c);mat.use_nodes=True
 tree=mat.node_tree;nd=tree.nodes;link=tree.links.new
 pr=nd.get('Principled BSDF'); link(nd.new('ShaderNodeObjectInfo').outputs['Color'],pr.inputs[0])
 pr.inputs['Roughness'].default_value={'石':.29,'钢':.3,'金':.33,'铁':.39,'拱':.35,'瓷':.49,'木':.5,'铺':.56}.get(c,.71)
 pr.inputs['Metallic'].default_value={'金':.71,'钢':.68,'铁':.32,'拱':.24}.get(c,0)
 if c=='石':
    # 仅在西侧梯间和门口使用深色水磨石试样，按世界坐标划分。
    tc=nd.new('ShaderNodeTexCoord');geo=nd.new('ShaderNodeNewGeometry')
    separate=nd.new('ShaderNodeSeparateXYZ');link(geo.outputs['Position'],separate.inputs[0])
    def op(code,a,b):
        o=nd.new('ShaderNodeMath');o.operation=code;link(a,o.inputs[0])
        if isinstance(b,(int,float)):o.inputs[1].default_value=b
        else:link(b,o.inputs[1])
        return o.outputs[0]
    x,y=separate.outputs[0:2]
    mask=op('MULTIPLY',op('MULTIPLY',op('GREATER_THAN',x,-47.03),op('LESS_THAN',x,-42.85)),op('MULTIPLY',op('GREATER_THAN',y,dy-16.04),op('LESS_THAN',y,dy-7.24)))
    noise=nd.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=160;noise.inputs['Detail'].default_value=2
    link(geo.outputs['Position'],noise.inputs['Vector'])
    col=op('MULTIPLY',noise.outputs['Fac'],.37)
    mix=nd.new('ShaderNodeMixRGB');normal=nd.new('ShaderNodeSeparateXYZ');link(geo.outputs['Normal'],normal.inputs[0])
    floor=op('GREATER_THAN',normal.outputs[2],.80)
    link(op('MULTIPLY',mask,floor),mix.inputs[0]);link(col,mix.inputs[2])
    tone=nd.new('ShaderNodeMixRGB');link(op('MULTIPLY',mask,op('LESS_THAN',normal.outputs[2],.80)),tone.inputs[0]);tone.inputs[2].default_value=(.811,.796,.723,1)
    link(nd.new('ShaderNodeObjectInfo').outputs['Color'],tone.inputs[1])
    link(tone.outputs[0],mix.inputs[1]);link(mix.outputs['Color'],pr.inputs[0])
 if c in ('枫','阶','裙','栗'):
    tc=nd.new('ShaderNodeTexCoord');scale=nd.new('ShaderNodeVectorMath');scale.operation='MULTIPLY'
    scale.inputs[1].default_value=(115.,115.,2.0) if c in ('枫','栗') else (175.,175.,175.)
    link(tc.outputs['Object'],scale.inputs[0])
    noise=nd.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=1.;noise.inputs['Detail'].default_value=3
    link(scale.outputs[0],noise.inputs['Vector'])
    mix=nd.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value={'阶':.76,'枫':.25,'裙':.04,'栗':.22}[c]
    link(nd.new('ShaderNodeObjectInfo').outputs['Color'],mix.inputs[1]);link(noise.outputs['Fac'],mix.inputs[2]);link(mix.outputs['Color'],pr.inputs[0])
    pr.inputs['Roughness'].default_value=.42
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
        c=o['组别'] if o.get('区域') in ('T01','T02','T03','T04','T05','T06','T07','C02','C03') else '背景'
        if c not in mats:mats[c]=material(c)
        o.data.materials.append(mats[c])
 # 只在试光进程里模拟楼梯间顶灯及廊下反光，几何文件不写灯。
 fill=[]
 for x,y,z,power in [(-44.94,-14.16,7.96,27),(-44.94,-8.5,9.93,33),(-45,-17.85,7.51,80),(-44.46,-13.45,11.77,28),(-44.94,-8.5,6.02,40),(-49.32,-12,7.84,25)]:
    lamp=bpy.data.lights.new('室内补光','AREA');lamp.energy=power;lamp.shape='DISK';lamp.size=1.40;lamp.color=(1,.975,.938)
    ob=bpy.data.objects.new('西梯试光',lamp);s.collection.objects.link(ob);ob.location=(x,y+dy,z)
    fill.append((ob,z))
 extra=[]
 # 仅为审查补偿入口及环廊的间接光，主工程不写入任何渲染灯。
 for sid,points in [((21,),[(14.38,-18.41,7.52,130),(17.53,-18.56,7.55,63)]),
    ((31,32,34),[(-41.55,-22.87,7.42,98),(-38.63,-19.12,7.46,69),(-34.17,-23.80,7.44,102),(-36.69,-23.6,11.35,87),(-32.85,-25.77,11.34,75)] if q=='T03' else
    [(-48.9,-5.31,7.52,96),(-48.74,-10.55,7.52,72),(-38.22,-4.45,7.52,108),(-32.72,-4.5,7.52,108)] if q=='T02' else
    [(-41.9,-11.71,3.55,34),(-41.9,-7.64,3.53,42),(11.42,-13.85,3.56,44),(11.42,-9.44,3.55,64),(11.42,-4.62,3.54,46)]),
    ((9,),[(-40.94,-18.07,7.44,44)]),((30,),[(-40.94,-18.07,3.54,44)])]:
    for x,y,z,pw in points:
        la=bpy.data.lights.new('接楼补光','AREA');la.energy=pw;la.shape='DISK';la.size=2.25;la.color=(1,.96,.91)
        lightob=bpy.data.objects.new('入口试光',la);s.collection.objects.link(lightob)
        lightob.location=(x,y+dy,z);extra.append((lightob,sid))
for i in map(int,ids):
 camera=next(o for o in s.objects if o.name.startswith('Z%s_%02d_'%(q[1:],i)))
 s.camera=camera
 for ob in s.objects:
    if ob.type=='MESH' and ob.get('版本') and ob.get('区域')!=q:ob.hide_render=camera['隔离']
 if int(samples):
    for ob,ids0 in extra:ob.hide_render=i not in ids0
    for ob,base in fill:
        ob.hide_render=i not in (8,9,10,30,31,33,35,37,38,39,40,41,42)
        ob.location.z=base+{30:-3.9,31:-3.9 if q=='T04' else 0,37:-3.9,38:3.90,39:7.80,40:11.70,42:3.90}.get(i,0)
    bg.inputs[1].default_value=1.12 if i in (5,6,7,8,9,10,21,23,30,31,33,35,37,38,39,40,41,42) else .72
    s.view_settings.exposure={5:.65,6:.58,7:2.95,8:1.87,9:.84,32:.87,34:.31,8:.83,37:.84,38:.84,39:.84,40:.84,41:.84,42:.94,10:1.26,30:.88,31:.90,33:.15,35:.68,21:.86,23:1.1}.get(i,-.12)
    sun.rotation_euler=Vector((.58,1,-1.02) if i in (2,5,6,7,8,9,31,32,17,18,20,21,24,37,38,39,40,41,42) else (-.66,-1.05,-1.06)).to_track_quat('-Z','Y').to_euler()
 if int(samples):light.color=(1,.93,.82)
 if int(samples) and i in (9,10,23,30,31,33,35,37,38,39,40,41,42):
    light.energy=2.8
 else:
    if int(samples):light.energy=4.3
 s.render.resolution_x=camera['宽'];s.render.resolution_y=camera['高']
 s.render.filepath=str(target/(('' if prefix=='final' else prefix)+camera.name[4:]+'.png'))
 bpy.ops.render.render(write_still=True)
