import bpy,sys,os,json,numpy as np
from pathlib import Path
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).parent))
from inspect_scene import base,load
src=base/'Evidence'
work=base/'Work'
blend=base/'Campus_Survey.blend'
def rgb(s):
    c=np.array(list(bytes.fromhex(s))+[255],np.float32)/255
    return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def color(name):
    if 'glass' in name:return '537589'
    if 'deepslate' in name:return '657385'
    if 'leaves' in name:return '659479'
    if name in ['iron_bars','warped_fence','black_concrete']:return '495763'
    if 'grass' in name:return 'c7d6b8'
    if 'water' in name:return '93bfce'
    if 'gray_concrete' in name:return 'a9b4bc'
    if 'oak' in name or 'birch' in name or 'spruce' in name:return 'cfa877'
    return {'stone_bricks':'b7c5c6','red_terracotta':'ce866a','pink_terracotta':'dfae9e','lime_concrete':'78b5a4','grass_block':'afc9b0','bedrock':'c9c8c0','dirt':'c1b4a5','smooth_stone':'deded3','white_concrete':'f4f0e7','yellow_concrete':'ecd982','polished_andesite':'c6c6bd','prismarine_bricks':'7dbdb6','quartz_block':'edd9bb','polished_diorite':'e1ddd4'}.get(name,'eeeae0')
def setup(s):
    s.render.engine='BLENDER_WORKBENCH'
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGBA'
    s.render.resolution_percentage=100
    s.render.film_transparent=False
    s.render.pixel_aspect_x=s.render.pixel_aspect_y=1
    s.view_settings.view_transform='Standard'
    s.view_settings.look='None'
    s.display.render_aa='8'
    sh=s.display.shading
    sh.light='STUDIO'
    sh.studio_light='paint.sl'
    sh.color_type='VERTEX'
    sh.show_cavity=True
    sh.cavity_type='BOTH'
    sh.curvature_ridge_factor=.55
    sh.curvature_valley_factor=1.25
    sh.show_specular_highlight=False
    sh.show_object_outline=False
    sh.show_shadows=True
    sh.shadow_intensity=.38
    s.display.light_direction=(.45,-.55,.7)
    s.display.matcap_ssao_distance=4.0
    s.world.color=rgb('f4f4f1')[:3]
shots=[
('01_等轴测',(47,47,-25),(-1,-1,1),637,2800,2000),
('02_正面',(47,47,-18),(-1,-1,0),610,3200,320),
('03_背面',(47,47,-18),(1,1,0),610,3200,320),
('04_左侧',(47,47,-18),(-1,1,0),602,3200,320),
('05_右侧',(47,47,-18),(1,-1,0),602,3200,320),
('06_总平面',(-5,60,-28),(0,0,1),530,2120,2520),
('08_教学与看台',(-9,62,-26),(1,-.53,.59),304,2400,1400),
('09_前庭与图书馆',(-139,50,-28),(.56,-1,.54),298,2400,1580),
('10_生活组团',(62,269,-24),(-.47,-1,.59),442,2400,1350),
('11_南翼与体育馆',(-27,-138,-28),(.85,-1,.72),341,2400,1590),
('12_主门近景',(-159,-38,-30),(-1,-1,.22),112,2100,940),
('13_教学入口',(-57,61,-26),(-1,-.22,.35),242,2400,1000),
('14_反向轴测',(47,47,-25),(1,1,1),637,2800,2000)]
def make_cam(s,col,spec):
    name,target,axis,w,rx,ry=spec
    c=bpy.data.objects.new(name,bpy.data.cameras.new(name))
    col.objects.link(c)
    c.data.type='ORTHO'
    c.data.ortho_scale=w*max(1,ry/rx)
    c.data.clip_end=2400
    c.data.clip_start=.5
    c.location=Vector(target)+Vector(axis).normalized()*1000
    c.rotation_euler=(0,0,0) if axis==(0,0,1) else Vector(axis).to_track_quat('Z','Y').to_euler()
    c.data.passepartout_alpha=1.0
    c['宽']=rx
    c['高']=ry
    c.hide_render=True
    return c
def use_cam(s,spec):
    s.camera=bpy.data.objects[spec[0]]
    s.render.resolution_x,s.render.resolution_y=spec[-2:]
    s.render.filepath='//Work/'+spec[0]+'.png'
def create():
    s=load(0)
    s.name='余杭一中 · 结构调查'
    for ob in s.objects:
        ob.hide_render=True
        ob.hide_set(True)
    paths=json.loads((src/'originals.json').read_text('utf8'))
    with bpy.data.libraries.load(paths[1]['Path'],link=False) as (a,b):
        b.collections=['Linker Renderable Bake']
    col=b.collections[0]
    s.collection.children.link(col)
    assert len(col.objects)==133
    # 分块版保留原网格、UV 和材质，仅附加工作台识别色
    B=np.load(work/'geo2.npz')
    A=np.load(work/'geo1.npz')
    bh=B['h']
    order=np.argsort(bh)
    lookup=bh[order]
    bidx=B['idx'][order]
    objects=json.loads((src/'2_scene.json').read_text('utf8'))['rows']
    palette=np.array([rgb(color(o['name'].split('.')[0])) for o in objects]+[rgb('dbded9')],np.float32)
    ah=A['h']
    mapped=np.minimum(np.searchsorted(lookup,ah),len(lookup)-1)
    keys=np.where(lookup[mapped]==ah,bidx[mapped],-1)
    np.save(work/'match.npy',keys)
    start=0
    for idx,name,vc,n,ec,collection,materials in json.loads((src/'1_audit.json').read_text('utf8'))['rows']:
        o=col.objects[name]
        m=o.data
        assert len(m.polygons)==n
        attr=m.color_attributes.new(name='调查识别色',type='BYTE_COLOR',domain='CORNER')
        attr.data.foreach_set('color',np.repeat(palette[keys[start:start+n]],4,axis=0).ravel())
        m.color_attributes.active_color_index=m.color_attributes.find(attr.name) if not m.attributes.get(attr.name) else list(m.color_attributes.keys()).index(attr.name)
        m.update()
        start+=n
    assert start==len(ah)
    print('匹配面数',int((keys>=0).sum()),start,flush=True)
    setup(s)
    cc=bpy.data.collections.new('01 · 调查视图')
    s.collection.children.link(cc)
    for spec in shots:make_cam(s,cc,spec)
    use_cam(s,shots[0])
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                v=area.spaces.active
                v.overlay.show_overlays=False
                v.clip_end=3500
                v.shading.type='SOLID'
                v.shading.color_type='VERTEX'
                v.shading.light='STUDIO'
                v.shading.studio_light='paint.sl'
                v.shading.show_cavity=True
                v.region_3d.view_distance=510
                v.region_3d.view_location=(-5,60,-25)
                v.region_3d.view_perspective='CAMERA'
                v.region_3d.view_camera_zoom=10
    s['说明']='仅作调查。原始坐标，Z=-42 为道路基准，尺寸未折算。相机名称对应图号，宽高见相机物体属性。'
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True)
def render(ids):
    bpy.ops.wm.open_mainfile(filepath=str(blend),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    print('重新打开',len(s.objects),len(bpy.data.collections['Linker Renderable Bake'].objects),s.camera.name,flush=True)
    for spec in shots:
        if int(spec[0][:2]) not in ids:continue
        use_cam(s,spec)
        bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    if 'create' in args:create()
    render({int(v) for v in args if v.isnumeric()})

