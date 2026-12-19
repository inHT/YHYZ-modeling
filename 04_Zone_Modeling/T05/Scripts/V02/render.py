"""重开已保存文件试光，所有材质和灯光都只在渲染进程内。"""
import bpy,sys,math,time
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[2]
name,scale,samples,prefix,*ids=sys.argv[sys.argv.index('--')+1:]
path=p/(name+'.blend') if name!='root' else p.parents[1]/'真实校园建筑项目.blend'
bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
s=bpy.context.scene
if 'v01' in name or prefix=='test':
 cams=bpy.data.collections.get('T05 · 联检')
 if not cams:cams=bpy.data.collections.new('T05 · 联检');s.collection.children.link(cams)
 exec((p/'Scripts/V02/views.py').read_text('utf8'))
s.render.resolution_percentage=int(scale)
target=p/('Preview' if prefix=='final' else 'Evidence')/'V02'
def material(c):
 mat=bpy.data.materials.new('校样'+c);mat.use_nodes=True
 tree=mat.node_tree;nd=tree.nodes;link=tree.links.new
 pr=nd.get('Principled BSDF'); link(nd.new('ShaderNodeObjectInfo').outputs['Color'],pr.inputs[0])
 pr.inputs['Roughness'].default_value={'石':.29,'钢':.3,'金':.33,'铁':.39,'拱':.35,'瓷':.49,'木':.5,'铺':.56}.get(c,.71)
 pr.inputs['Metallic'].default_value={'金':.71,'钢':.68,'铁':.32,'拱':.24}.get(c,0)
 if c=='石':
    # 仅在东梯区域使用深色水磨石试样，按世界坐标划分。
    tc=nd.new('ShaderNodeTexCoord');geo=nd.new('ShaderNodeNewGeometry')
    separate=nd.new('ShaderNodeSeparateXYZ');link(geo.outputs['Position'],separate.inputs[0])
    def op(code,a,b):
        o=nd.new('ShaderNodeMath');o.operation=code;link(a,o.inputs[0])
        if isinstance(b,(int,float)):o.inputs[1].default_value=b
        else:link(b,o.inputs[1])
        return o.outputs[0]
    x,y=separate.outputs[0:2]
    mask=op('MULTIPLY',op('MULTIPLY',op('GREATER_THAN',x,17.9),op('LESS_THAN',x,26.71)),op('LESS_THAN',y,109.5))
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
    if o.name in ('T02_RF_长翼坡屋面','T03_RF_长翼坡屋面','T04_RF_长翼坡屋面'):
        o.color=s.objects['T01_RF_单坡屋面'].color
    if o.type=='MESH' and o.get('版本') and not len(o.data.materials):
        c=o['组别'] if o.get('区域') in ('T01','T06','T05') else '背景'
        # 试光下让第三阶段保留的三翼顶面共用同一屋面色，便于读取坡向。绝不写入相邻翼。
        if o.name in ('T02_RF_长翼坡屋面','T03_RF_长翼坡屋面','T04_RF_长翼坡屋面'):
            c='顶'
        if c not in mats:mats[c]=material(c)
        o.data.materials.append(mats[c])
 # 只在试光进程里模拟楼梯间顶灯及廊下反光，几何文件不写灯。
 fill=[]
 for x,y,z,power in [(19.6,-18.95,3.97,42),(25,-18.9,5.9,32),(19.62,-19,7.91,45),(15.5,-17.89,7.73,32),(21.54,8.53,7.58,52),(21,46.32,7.55,85),(21.2,8.81,3.68,50),(24.78,19.17,9.68,28),(15.72,20.7,7.74,79),(15.72,25.1,7.74,65),(15.72,98,11.6,61),(15.72,103,11.6,72),(15.78,58.38,7.65,67),(19.62,58.3,7.65,44),(16.1,97.8,3.64,75),(19.62,97.82,3.76,46)]:
    lamp=bpy.data.lights.new('室内补光','AREA');lamp.energy=power;lamp.shape='DISK';lamp.size=1.40;lamp.color=(1,.975,.938)
    ob=bpy.data.objects.new('东廊试光',lamp);s.collection.objects.link(ob);ob.location=(x,y,z)
    fill.append((ob,z))
 for y in [-18.98,20.44,58.4,97.82]:
    for z in [.45,4.35,8.25,12.15,16.05]:
        lamp=bpy.data.lights.new('平台灯试光','AREA');lamp.energy=42;lamp.shape='RECTANGLE';lamp.size=0.19;lamp.size_y=1.24;lamp.color=(1,.944,.861)
        ob=bpy.data.objects.new('敞口试光',lamp);s.collection.objects.link(ob);ob.location=(19.39,y,z+3.592)
        fill.append((ob,z))
for i in map(int,ids):
 camera=next(o for o in s.objects if o.name.startswith('Z05_%02d_'%i))
 s.camera=camera
 for ob in s.objects:
    if ob.type=='MESH' and ob.get('版本') and ob.get('区域')!='T05':ob.hide_render=camera['隔离']
 if int(samples):
    for ob,base in fill:
        ob.hide_render=False
    interior=i in [7,8,9,10,11,12,13,15,20,33,35,36,38,39,47,48,49,50,51]
    bg.inputs[1].default_value=1.0 if interior else .73
    s.view_settings.exposure={2:.25,4:.12,7:1.3,8:1.62,9:1.18,10:1.1,11:1.18,12:.64,13:1.43,15:1.2,20:.48,32:.22,33:1.47,35:.26,36:.26,38:1.0,39:1.0,47:1.04,48:1.12,49:1.04,50:.56,51:1.09,41:.10,42:.0,43:.08,54:.03,55:.04,56:.03,52:.1}.get(i,-.08)
    sun.rotation_euler=Vector((.89,.58,-1.25) if i in [4,7,10,13,14,18,32,33,41,43,52,50,54,56] else (-.88,-.7,-1.14) if i in [17,20,46,42,53,55] else (-.79,.82,-1.12)).to_track_quat('-Z','Y').to_euler()
    light.energy=3 if interior else 4.3
    light.color=(1,.912,.79)
 s.render.resolution_x=camera['宽'];s.render.resolution_y=camera['高']
 s.render.filepath=str(target/(('' if prefix=='final' else prefix)+camera.name[4:]+'.png'))
 bpy.ops.render.render(write_still=True)
