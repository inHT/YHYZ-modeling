"""只从二进制校验一致的 T01 备份装配本区，禁止重跑写回根工程。"""
import bpy,bmesh,numpy as np,hashlib,json,sys,csv
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
tag,=sys.argv[sys.argv.index('--')+1:]
file=p/'Backup/T01_v03.blend'
assert hashlib.sha256(file.read_bytes()).hexdigest()=='3e53c2cedeabcfba8d43dbf1f14aa600de5a373dbca06f3d274da08977a43788'
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
assert len(s.objects)==3536
s.name='余杭一中 · 04 分区 · T05'
s['说明']='T05 建筑审查。04 内 T05 与 06 内 T05 顶构共同构成区域。视图颜色临时，检查相机在 10 内。'
def folder(parent,n):
 c=bpy.data.collections.new(n);parent.children.link(c);return c
base,roof=[bpy.data.collections['T05 · 教学东侧通廊'+q] for q in ('',' · 顶')]
cams=folder(bpy.data.collections['10_VIEWS · 审查机位'],'T05 · 联检')
parts=json.loads((e/('parts.json')).read_text('utf8'))
for name in parts['remove']:
 o=s.objects[name]
 assert o.get('区域')=='T05' and o.get('版本')=='03.1'
 bpy.data.objects.remove(o,do_unlink=True)
palette=dict(墙='E8E6DC',瓷='DFE1DD',缝='62686A',板='D8D5CE',阶='B8B5AE',拱='404957',顶='53606E',栏='717880',网='535D65',机='B6B9B5',门='867966',青='415964',陶='BAB8B2',影='586268',梁='B5B5B0',铁='384149',钢='ABB1B6',木='AF8055',暖='BA9877',金='C0944C',基='888783',铺='B9B7B0',窗='425D69',玻='97B7BC',天='789FAF',石='C5C0B6',坪='748055',砂='E4DCCB',光='FCF5E2',底='4E5050')
def color(o,c):
 o.color=(*[(int(palette[c][i:i+2],16)/255)**2.2 for i in (0,2,4)],1)
 o['组别']=c
palette.update(裙='CEBBA9',棕='563B32',栗='83533C',枫='DFC4A7',套='C0B398',朱='BA2C27',阶='969695',陶='797874')
for o in list(base.objects)+list(roof.objects):
 if o.name=='T05_F02_桥端平台':
    # 保持与桥板同一完成面，消除旧 6 mm 倒角造成的接缝低点。
    for md in list(o.modifiers):
        if md.type=='BEVEL':o.modifiers.remove(md)
    o['依据']='原平台保留，消除桥端倒角凹口'
 if '廊下实板' in o.name:color(o,'栏')
 elif '楼板' in o.name or '半层平台' in o.name:color(o,'石')
 elif '院廊梁' in o.name:color(o,'墙')
groups={};cache={}
for q,f,z,part,c,solids in parts['parts']:
 assert q=='T05'
 key=f+' · '+dict(EN='前廊和缓坡',RF='坡顶与排水',F01='首层',F02='二层',F03='三层',F04='四层',F05='五层')[f]
 if f not in groups:groups[f]=folder(roof if f=='RF' else base,'T05 · '+key)
 nm=f'T05_{f}_{part}'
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
 color(o,c);o['区域']=q;o['层位']=f;o['设计标高_m']=z;o['版本']='04.T05.1';o['实体']=len(solids)
 o['依据']='P004、012、029、032、060、062 · 四座实墙梯向东窗折返 · 窗数与节点推定'
 if part.endswith(('木扶手','门扇','坡口','压顶','框梃','斜扶手','梯段','挑檐','外边梁','白框','门框','窗台','握杆')):
    mod=o.modifiers.new('边角微倒','BEVEL');mod.width=.0025;mod.segments=2;mod.limit_method='ANGLE';mod.harden_normals=True
bpy.context.view_layer.update()
if (p/'Scripts/views.py').exists():exec((p/'Scripts/views.py').read_text('utf8'))
# 附加单区工作视图，主视图不变。输出默认只渲染主层。
local=s.view_layers.new('T05 · 单区检查')
local.use=False
for lc in local.layer_collection.children:
 if lc.collection in (base,roof):continue
 if lc.name.startswith(('04_','06_','10_')):
    for obj in lc.children:
        if obj.collection not in [base,roof,cams]:obj.exclude=True
 else:lc.exclude=True
local.update()
for prev,count in [('T06',376),('T01',2022)]:
 previous=s.view_layers[prev+' · 单区检查']
 previous.layer_collection.children['10_VIEWS · 审查机位'].children[cams.name].exclude=True
 previous.update()
 assert len([o for o in previous.objects if o.type=='MESH'])==count
assert all(o.get('区域')=='T05' for o in local.objects if o.type=='MESH')
s.render.filepath='//04_T05_'
s.render.resolution_percentage=100
bpy.context.preferences.filepaths.save_version=0
path=p/(tag+'.blend')
assert not path.exists(),path
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
print('本区',len(base.all_objects)+len(roof.all_objects),'新网格',len(cache),'场景',len(s.objects))
