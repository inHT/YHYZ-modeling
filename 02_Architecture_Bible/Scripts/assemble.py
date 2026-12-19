"""从已校验的初始工程构建待交付副本。不覆盖根文件。"""
import bpy, csv, json, hashlib
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[1]
root=p.parent
src=root/'01_Building_Analysis'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
seed=p/'Backup/00_真实校园建筑项目.blend'
assert sha(seed)==sha(root/'真实校园建筑项目.blend')==json.loads((src/'Evidence/originals.json').read_text('utf8'))[0]['Hash'].lower()
bpy.ops.wm.open_mainfile(filepath=str(root/'真实校园建筑项目.blend'),load_ui=True,use_scripts=False)
s=bpy.context.scene
s.name='02 · 余杭一中设计定位'
for o in s.objects:
    o.hide_set(True)
    o.hide_render=True
def col(name):
    c=bpy.data.collections.new(name)
    s.collection.children.link(c)
    return c
def make(c,k,loc,dat=None):
    o=bpy.data.objects.new(k,dat)
    c.objects.link(o)
    o.location=loc
    o.hide_select=True
    if not dat:
        o.empty_display_type='PLAIN_AXES'
        o.empty_display_size=1.8
    return o
with bpy.data.libraries.load(str(src/'Campus_Survey.blend'),link=False) as (a,b):
    b.collections=['Linker Renderable Bake']
ref=b.collections[0]
assert len(ref.objects)==133
c=col('02A · 比例参照')
o=make(c,'参照 · 原点不动 · 道路归零',(0,0,27.3))
o.instance_type='COLLECTION'
o.instance_collection=ref
o.scale=(.73,.73,.65)
o['用途']='仅比较位置与高低。原始集合未变换。设计标高看 02C。'
o.lock_location=o.lock_rotation=o.lock_scale=(True,True,True)
d=col('02B · 32 区索引')
with (p/'Evidence/controls.csv').open(encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        o=make(d,r['编号']+' · '+r['名称'],(float(r['索引X_m']),float(r['索引Y_m']),0))
        for k,v in list(r.items())[2:]:o[k]=float(v)
        o.show_name=True
        o.show_in_front=True
d.hide_render=True
l=col('02C · 设计标高与接口')
for key,(x,y),levels in [('教学与南翼',(-20,-19),'T'),('公寓',(57,210),'D'),('餐厅',(-61,243),'R'),('图书馆',(-180,58),'L01'),('西厅',(-214,61),'L02'),('体育馆',(36,-112),'H')]:
    for z in json.loads((p/'Evidence/dimensions.json').read_text('utf8'))['区域标高'][levels]:
        o=make(l,f'{key} · {z:+.2f} m',(x*.73,y*.73,z))
        o['控制标高_m']=z
for x,y,z,n in [(42.5,12,5.65,'南桥'),(42.5,64,5.65,'中桥孔心'),(42.5,118,5.65,'北桥'),(-52,61.5,12.95,'中庭天窗'),(-118,61,0,'前庭轴线')]:
    make(l,n,(x*.73,y*.73,z))['控制标高_m']=z
l.hide_render=True
bpy.context.view_layer.update()
for cc in [d,l]:bpy.context.view_layer.layer_collection.children[cc.name].hide_viewport=True
camcol=col('02D · 参照视图')
cam=make(camcol,'02 · 原始结构比例参照',(0,0,0),bpy.data.cameras.new('校园轴测'))
cam.data.type='ORTHO'
cam.data.ortho_scale=491
cam.data.clip_end=1800
axis=Vector((-1,-1,1.05)).normalized()
cam.location=Vector((34,34,10))+axis*850
cam.rotation_euler=axis.to_track_quat('Z','Y').to_euler()
s.camera=cam
s.unit_settings.system='METRIC'
s.unit_settings.scale_length=1
s.unit_settings.length_unit='METERS'
s.render.engine='BLENDER_WORKBENCH'
s.render.image_settings.file_format='PNG'
s.render.resolution_x=2048
s.render.resolution_y=1536
s.render.resolution_percentage=100
s.render.filepath='//02_Architecture_Bible/Preview/06_比例参照.png'
s.view_settings.view_transform='Standard'
s.view_settings.look='None'
s.display.render_aa='8'
sh=s.display.shading
sh.light='STUDIO'
sh.studio_light='paint.sl'
sh.color_type='VERTEX'
sh.show_cavity=True
sh.cavity_type='BOTH'
sh.show_object_outline=False
sh.show_specular_highlight=False
sh.show_shadows=True
sh.shadow_intensity=.35
s.display.light_direction=(.45,-.55,.7)
s.world.color=(.89,.9,.89)
for screen in bpy.data.screens:
    for ar in screen.areas:
        if ar.type=='VIEW_3D':
            v=ar.spaces.active
            v.clip_end=2400
            v.shading.type='SOLID'
            v.shading.light='STUDIO'
            v.shading.color_type='VERTEX'
            v.shading.studio_light='paint.sl'
            v.shading.show_cavity=True
            v.overlay.show_overlays=False
            v.region_3d.view_location=(0,44,10)
            v.region_3d.view_distance=420
            v.region_3d.view_perspective='CAMERA'
            v.region_3d.view_camera_zoom=3
s['说明']='设计参照，非正式建筑。02A 单一集合实例，关闭即隐藏源网格。打开 02B / 02C 眼睛及视图叠加可查索引与标高。规范见文本编辑器。'
for name in ['Architecture_Bible','Building_Design_Table','Material_Library_Plan','Modeling_Execution_Plan']:
    t=bpy.data.texts.new('02_'+name+'.md')
    t.write((p/(name+'.md')).read_text('utf8'))
    t.use_fake_user=True
    t.cursor_set(0,character=0)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(p/'Design_Reference.blend'),compress=True,relative_remap=False)
print('副本已保存',len(s.objects),len(l.objects),len(d.objects))
