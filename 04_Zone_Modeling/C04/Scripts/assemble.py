"""仅从用户确认的 v02 工程备份装配 C04，保留原栏座和椭圆翻边。"""
import bpy,bmesh,numpy as np,hashlib,json,sys,csv
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
tag,=sys.argv[sys.argv.index('--')+1:]
path=p/'Backup'/(tag+'.blend')
assert not path.exists(),path
file=p/'Backup/T05_v02.blend'
assert hashlib.sha256(file.read_bytes()).hexdigest()==json.loads((e/'before.json').read_text('utf8'))['sha']
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
assert len(s.objects)==8228
s.name='余杭一中 · 04 分区 · C04'
s['说明']='C04 跨路平台。切换 C04 · 单区检查 可查看两座直桥和中央带孔桥。试光在渲染进程临时添加。'
def folder(parent,n):
 c=bpy.data.collections.new(n);parent.children.link(c);return c
base=bpy.data.collections['C04 · 看台跨路连接']
cams=folder(bpy.data.collections['10_VIEWS · 审查机位'],'C04 · 联检')
parts=json.loads((e/'parts.json').read_text('utf8'))
for name in parts['remove']:
 o=s.objects[name]
 assert o.get('区域')=='C04' and o.get('版本')=='03.1' and name.endswith('跨路桥面')
 bpy.data.objects.remove(o,do_unlink=True)
palette=dict(墙='E8E6DC',瓷='DFE1DD',缝='62686A',板='D8D5CE',阶='B8B5AE',拱='404957',顶='53606E',栏='717880',网='535D65',机='B6B9B5',门='867966',青='415964',陶='BAB8B2',影='586268',梁='B5B5B0',铁='384149',钢='ABB1B6',木='AF8055',暖='BA9877',金='C0944C',基='888783',铺='B9B7B0',窗='425D69',玻='97B7BC',天='789FAF',石='C5C0B6',坪='748055',砂='E4DCCB',光='FCF5E2',底='4E5050')
def color(o,c):
 o.color=(*[(int(palette[c][i:i+2],16)/255)**2.2 for i in (0,2,4)],1)
 o['组别']=c
palette.update(裙='CEBBA9',棕='563B32',栗='83533C',枫='DFC4A7',套='C0B398',朱='BA2C27',阶='969695',陶='797874')

palette.update(暖石='B4ADA3',浅石='BFBBB1',中石='A6A39D',砂='C7C4BA',浅灰='B9B8B3',嵌='6B7375',槽='41474C',饰='BEC3C2',轨='606668',清='AFD5DB')
groups={};cache={}
for q,f,z,part,c,solids in parts['parts']:
 assert q=='C04'
 key=f+' · '+dict(B01='南直桥',B02='中桥与椭圆内环',B03='北直桥')[f]
 if f not in groups:groups[f]=folder(base,'C04 · '+key)
 nm=f'C04_{f}_{part}'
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
 color(o,c);o['区域']=q;o['层位']=f;o['设计标高_m']=z;o['版本']='04.C04.1';o['实体']=len(solids)
 o['依据']='P031、032、062 及实际三桥接口，支点与分缝按实墙避让'
 if part.endswith(('柱身','石基','檐面','压顶','弧石','栏柱','托板','收头','承压板','实板','披边','扶手端','灯座','墙帽')):
    mod=o.modifiers.new('边角微倒','BEVEL');mod.width=.002;mod.segments=2;mod.limit_method='ANGLE';mod.harden_normals=True

bpy.context.view_layer.update()
exec((p/'Scripts/views.py').read_text('utf8'))
local=s.view_layers.new('C04 · 单区检查');local.use=False
for lc in local.layer_collection.children:
 if lc.name.startswith(('04_','10_')):
    for child in lc.children:
        if child.collection not in (base,cams):child.exclude=True
 else:lc.exclude=True
local.update()
assert len([o for o in local.objects if o.type=='MESH'])==len(parts['parts'])+4
for prev,count in [('T05',4681),('T06',376),('T01',2022)]:
 view=s.view_layers[prev+' · 单区检查']
 view.layer_collection.children['10_VIEWS · 审查机位'].children[cams.name].exclude=True
 view.update()
 assert sum(o.type=='MESH' for o in view.objects)==count
s.render.filepath='//04_C04_'
s.render.resolution_percentage=100
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
print('保存',path,'本区',len(base.all_objects),'新网格',len(cache),'场景',len(s.objects))
