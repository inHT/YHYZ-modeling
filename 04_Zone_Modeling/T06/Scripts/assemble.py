"""只从二进制校验一致的 03 备份装配本区，禁止重跑写回根工程。"""
import bpy,bmesh,numpy as np,hashlib,json,sys,csv
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
stage,tag=sys.argv[sys.argv.index('--')+1:]
file=p/'Backup/03_真实校园建筑项目.blend'
assert hashlib.sha256(file.read_bytes()).hexdigest()=='72c86f44d3898b90e2b26bf3f2bb0e8dde7e42b8d6752a1abe87a3af6ca0ff44'
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
assert len(s.objects)==1165
s.name='余杭一中 · 04 分区 · T06'
s['说明']='T06 建筑审查。05 内 T06 与 06 内 T06 顶构共同构成区域。视图颜色临时，检查相机在 10 内。'
def folder(parent,n):
 c=bpy.data.collections.new(n);parent.children.link(c);return c
base,roof=[bpy.data.collections['T06 · 教学门厅及西廊'+q] for q in ('',' · 顶')]
cams=folder(bpy.data.collections['10_VIEWS · 审查机位'],'T06 · 联检')
parts=json.loads((e/('parts'+stage+'.json')).read_text('utf8'))
for name in parts['remove']:
 o=s.objects[name]
 assert o.get('区域')=='T06' and o.get('版本')=='03.1'
 bpy.data.objects.remove(o,do_unlink=True)
palette=dict(墙='E8E6DC',瓷='DFE1DD',缝='62686A',板='D8D5CE',阶='B8B5AE',拱='404957',顶='53606E',栏='949595',梁='B5B5B0',铁='384149',钢='ABB1B6',木='AF8055',暖='BA9877',金='C0944C',基='888783',铺='B9B7B0',窗='425D69',玻='97B7BC',天='789FAF',石='C5C0B6',坪='748055',砂='E4DCCB',光='FCF5E2',底='4E5050')
def color(o,c):
 o.color=(*[(int(palette[c][i:i+2],16)/255)**2.2 for i in (0,2,4)],1)
 o['组别']=c
for o in list(base.objects)+list(roof.objects):
 if o.name=='T06_EN_横额':color(o,'缝')
 elif o.name=='T06_EN_入口弧带':color(o,'拱')
 elif o.name.startswith('T06_RF_采光顶'):color(o,'铁')
 elif '翻边' in o.name:color(o,'瓷')
 elif '圆柱' in o.name:
    for f in o.data.polygons:
        if abs(f.normal.z)<.05:f.use_smooth=True
 elif '入口基座' in o.name or '环廊楼板' in o.name:color(o,'石')
groups={};cache={}
for q,f,z,part,c,solids in parts['parts']:
 assert q=='T06'
 key=f+' · '+dict(EN='前廊和缓坡',RF='屋面和采光',F01='首层',F02='二层',F03='三层')[f]
 if f not in groups:groups[f]=folder(roof if f=='RF' else base,'T06 · '+key)
 nm=f'T06_{f}_{part}'
 assert nm not in s.objects,nm
 vv=[];ff=[]
 for pts,faces in solids:
    k=len(vv);vv.extend(pts);ff.extend([[i+k for i in l] for l in faces])
 v=np.array(vv)
 center=np.r_[(v.min(0)[:2]+v.max(0)[:2])/2,v.min(0)[2]]
 u=(v-center).round(6)
 sig=hashlib.sha256(np.rint(u*1e6).astype('int64').tobytes()+str(ff).encode()).digest()
 if sig not in cache:
    m=bpy.data.meshes.new(nm+'·04');m.from_pydata(u.tolist(),[],ff);m.update()
    assert not m.validate(verbose=True),nm
    bm=bmesh.new();bm.from_mesh(m)
    assert all(ed.is_contiguous and ed.is_manifold for ed in bm.edges),nm
    assert bm.calc_volume(signed=True)>0,nm
    bm.free();cache[sig]=m
 o=bpy.data.objects.new(nm,cache[sig]);groups[f].objects.link(o);o.location=center
 color(o,c);o['区域']=q;o['层位']=f;o['设计标高_m']=z;o['版本']='04.T06.1';o['实体']=len(solids)
 o['依据']=('P002、023、087' if f=='EN' else 'P004、024–028')+' · 定位沿用 03，构造及细分推定'
 if part in ['三级广阶','转向平台','檐额分板','门柱分板','拱脚包柱','檐后柱','花格下槛','外挑窗台','环口压座','檐口上盖','连廊边框','底座收边','廊外包边'] or part.endswith('竖片'):
    mod=o.modifiers.new('边角微倒','BEVEL');mod.width=.0025;mod.segments=2;mod.limit_method='ANGLE';mod.harden_normals=True
bpy.context.view_layer.update()
if (p/'Scripts/views.py').exists():exec((p/'Scripts/views.py').read_text('utf8'))
# 附加单区工作视图，主视图不变。输出默认只渲染主层。
local=s.view_layers.new('T06 · 单区检查')
local.use=False
for lc in local.layer_collection.children:
 if lc.collection in (base,roof):continue
 if lc.name.startswith(('05_','06_','10_')):
    for obj in lc.children:
        if obj.collection not in [base,roof,cams]:obj.exclude=True
 else:lc.exclude=True
local.update()
s.render.filepath='//04_T06_'
s.render.resolution_percentage=100
bpy.context.preferences.filepaths.save_version=0
path=p/(tag+'.blend')
assert not path.exists(),path
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
print('本区',len(base.all_objects)+len(roof.all_objects),'新网格',len(cache),'场景',len(s.objects))
