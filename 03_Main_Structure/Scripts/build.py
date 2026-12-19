"""从独立工作副本装配，保持参照与旧版工程不变。每个阶段性版本单独保存。"""
import sys,bpy,bmesh,json,csv,numpy as np,hashlib
from pathlib import Path
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).parent))
from check_source import p,e,root,sha
args=sys.argv[sys.argv.index('--')+1:]
name=args[0]
bpy.ops.wm.open_mainfile(filepath=str(p/'Working.blend'),use_scripts=False)
s=bpy.context.scene
assert len(s.objects)==74
s.name='余杭一中 · 03 主体结构'
def folder(parent,n):
    c=bpy.data.collections.new(n); parent.children.link(c);return c
base=folder(s.collection,'00_REFERENCE · 原始参照')
for c in list(s.collection.children):
    if c!=base:
        base.children.link(c);s.collection.children.unlink(c)
bpy.context.view_layer.layer_collection.children[base.name].hide_viewport=True
base.hide_render=True
for n in ['02B · 32 区索引','02C · 设计标高与接口']:
    bpy.context.view_layer.layer_collection.children[base.name].children[n].hide_viewport=True
for o in base.all_objects:
    if o.name in ('Camera','Light','Cube'):o.hide_set(True)
groups=[folder(s.collection,n) for n in ['01_MAIN_STRUCTURE · 教学','02_BUILDINGS · 南翼与场馆','03_RESIDENCE · 生活','04_CONNECTING_AREAS · 交通','05_ENTRANCES · 前庭和公共馆','06_ROOF_STRUCTURE · 顶构','07_FACADE_DETAILS · 预留','08_MATERIALS · 预留','09_SITE · 场地基准','10_VIEWS · 审查机位']]
zones={a['编号']:a['名称'] for a in csv.DictReader((root/'02_Architecture_Bible/Evidence/controls.csv').open(encoding='utf-8-sig'))}
def grp(q,f):
    if f=='RF':return 5
    if q in ['T07','F02','F03','F04','G02']:return 8
    if q in ['S04','T05'] or q[0]=='C':return 3
    if q[0] in 'GL' or q=='T06':return 4
    return dict(T=0,S=1,H=1,F=1,R=2,D=2)[q[0]]
colors={'墙':'EEECE5','内':'C4BFB4','阶':'CDD1D0','拱':'586775','栏':'A2A7A9','顶':'768392','板':'E1DFD8','梁':'A9B2B5','光':'94B4BF','棚':'FFFFF8','院':'C1CEBD','地':'E2E1DC','路':'B7B9B8','场':'C9B1A5','坪':'AABFAE','水':'88A7AF','基':'C1B9A8'}
def colour(hex):return tuple((int(hex[i:i+2],16)/255)**2.2 for i in [0,2,4])
photos=dict(T='004/006/008/012/029/060',D='007/010/033–036/043',S='014/055/056/090–096',H='054/055/058/099/100',F='003/007/030–032/061',C='004/010/031/032/036/040',G='005/013/019/104',R='038/039/064–068',L='009/011/021/051')
photos['T06']='002/004/023–028/087'
sub={};meshes={};records=[];count=0
for q,f,z,tag,c,solids in json.loads((e/'geometry.json').read_text('utf8')):
    g=grp(q,f)
    if (q,g) not in sub:sub[q,g]=folder(groups[g],q+' · '+zones[q]+(' · 顶' if g==5 else ''))
    nm=f'{q}_{f}_{tag}'
    assert nm not in bpy.data.objects,nm
    verts=[];faces=[]
    for vv,ff in solids:
        ix=len(verts)
        verts+=vv;faces.extend([[i+ix for i in face] for face in ff])
    a=np.array(verts)
    center=np.r_[(a.min(0)[:2]+a.max(0)[:2])*.5,a.min(0)[2]]
    local=(a-center).round(5)
    key=hashlib.sha256(np.rint(local*1e5).astype('int64').tobytes()+str(faces).encode()).digest()
    if key not in meshes:
        m=bpy.data.meshes.new(nm)
        m.from_pydata(local.tolist(),[],faces)
        m.update()
        assert not m.validate(verbose=False),nm
        bm=bmesh.new();bm.from_mesh(m)
        assert all(ed.is_manifold and ed.is_contiguous for ed in bm.edges),nm
        assert bm.calc_volume(signed=True)>0,nm
        bm.free()
        meshes[key]=m
    o=bpy.data.objects.new(nm,meshes[key]);sub[q,g].objects.link(o)
    o.location=center;o.color=(*colour(colors[c]),1)
    o['区域']=q;o['层位']=f;o['设计标高_m']=z;o['组别']=c;o['版本']='03.1'
    o['依据']='P'+photos.get(q,photos[q[0]])+' · 模型定位，尺寸与构造为设计推定'
    if tag in ['入口弧带','横额','前框压顶','中庭圆柱','桥侧矮缘','门架侧体','门额','桥端平台','顶层封板']:
        mod=o.modifiers.new('构造边缘 6 mm','BEVEL');mod.width=.006;mod.segments=2;mod.limit_method='ANGLE';mod.harden_normals=True
    records.append([nm,q,f,z,c,len(solids),len(verts),len(faces),o.data.name])
    count+=len(solids)
with (e/'components.csv').open('w',encoding='utf-8-sig',newline='') as fo:
    wr=csv.writer(fo);wr.writerow(['名称','区号','层位','标高','识别色','实体数','顶点','面','网格']);wr.writerows(records)
s['说明']='03 主体白模。00_REFERENCE 默认隐藏，打开眼睛后可对照原始资料。按区号和层位检索，RF 在 06 组内。颜色仅供辨认。'
s.display.render_aa='16'
s.render.engine='BLENDER_WORKBENCH';s.world.color=(.825,.852,.86)
s.render.filepath='//03_审查_';s.render.image_settings.color_mode='RGB'
s.render.resolution_x=2400;s.render.resolution_y=1800
def shade(sh):
    sh.light='STUDIO';sh.color_type='OBJECT';sh.studio_light='paint.sl'
    sh.show_specular_highlight=False;sh.show_shadows=True;sh.shadow_intensity=.28
    sh.show_object_outline=False;sh.show_cavity=True;sh.cavity_type='BOTH'
    sh.cavity_ridge_factor=.5;sh.cavity_valley_factor=1.25
    sh.curvature_ridge_factor=.55;sh.curvature_valley_factor=.9
shade(s.display.shading)
s.display.matcap_ssao_distance=2.1
s.display.light_direction=(.4,.28,-.87)
s.view_settings.exposure=.38
for screen in bpy.data.screens:
    for ar in screen.areas:
        if ar.type=='VIEW_3D':
            v=ar.spaces.active;shade(v.shading)
            v.region_3d.view_location=(0,45,10)
            v.region_3d.view_distance=410;v.region_3d.view_camera_zoom=3
            v.region_3d.view_perspective='CAMERA';v.overlay.show_overlays=False
if (p/'Scripts/views.py').exists():
    exec((p/'Scripts/views.py').read_text('utf8'))
bpy.context.view_layer.update()
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(p/(name+'.blend')),compress=True,relative_remap=False)
print(dict(objects=len(records),solids=count,unique=len(meshes),zones=len({q for q,g in sub})))
