"""从看台已确认文件在 T07 内重新装配，仅替换经核对的粗模。"""
import bpy,bmesh,numpy as np,hashlib,json,sys,csv
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
tag,=sys.argv[sys.argv.index('--')+1:]
path=p/'Backup'/(tag+'.blend')
assert not path.exists(),path
file=p/'Backup/F01_v01.blend'
assert hashlib.sha256(file.read_bytes()).hexdigest()==json.loads((e/'before.json').read_text('utf-8-sig'))['sha']
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
assert len(s.objects)==16165
s.name='余杭一中 · 04 分区 · T07'
s['说明']='T07 三院。切换 T07 · 单区检查 查看南院、中院和北院。试光在渲染进程临时添加。'
def folder(parent,n):
 c=bpy.data.collections.new(n);parent.children.link(c);return c
base=bpy.data.collections['T07 · 三座庭院']
cams=folder(bpy.data.collections['10_VIEWS · 审查机位'],'T07 · 联检')
parts=json.loads((e/'parts.json').read_text('utf-8-sig'))
for name in parts['remove']:
 o=s.objects[name]
 assert o.get('区域')=='T07' and o.get('版本')=='03.1' and name in json.loads((e/'before.json').read_text('utf-8-sig'))['old']
 bpy.data.objects.remove(o,do_unlink=True)
palette=dict(墙='E8E6DC',瓷='DFE1DD',缝='62686A',板='D8D5CE',阶='B8B5AE',拱='404957',顶='53606E',栏='717880',网='535D65',机='B6B9B5',门='867966',青='415964',陶='BAB8B2',影='586268',梁='B5B5B0',铁='384149',钢='ABB1B6',木='AF8055',暖='BA9877',金='C0944C',基='888783',铺='B9B7B0',窗='425D69',玻='97B7BC',天='789FAF',石='C5C0B6',坪='748055',砂='E4DCCB',光='FCF5E2',底='4E5050')
def color(o,c):
 o.color=(*[(int(palette[c][i:i+2],16)/255)**2.2 for i in (0,2,4)],1)
 o['组别']=c
palette.update(裙='CEBBA9',棕='563B32',栗='83533C',枫='DFC4A7',套='C0B398',朱='BA2C27',阶='969695',陶='797874')

palette.update(暖石='B4ADA3',浅石='BFBBB1',中石='A6A39D',砂='C7C4BA',浅灰='B9B8B3',嵌='6B7375',槽='41474C',饰='BEC3C2',轨='606668',清='AFD5DB')
palette.update(棚='FAF7ED',膜='F6F3E9',架='EAEBE8',台='727B81',深='313E49',蓝='1176C1',红='A92E38',黄='EBA335',墨='30373B',闪='FFD27F',暗蓝='12477C',银='CED2D3')
palette.update(灰砖='B5B2A9',暖砖='BBB5A9',米砖='C0BBB0',深砖='ABA89F',草='728453',树皮='604F3F',砂缝='716E69',紫叶='593B42',冬青='455831',黄杨='697C40',暖木='BE915F',橡木='A47A51',赤木='824937',深木='693625',棕木='915239',炭='343E47',雾玻='88B1BD',花岗='9C9994')
groups={};cache={}
for q,f,z,part,c,solids in parts['parts']:
 assert q=='T07'
 key=f+' · '+dict(C1='南院园路',C2='中院广场',C3='北院环道',L1='南院池沿',L2='中院条凳与池沿',L3='北院池沿',G3='北院单座格栅架',S1='南院下行梯',W1='南院弧屏',R1='南院玻璃棚')[f]
 if f not in groups:groups[f]=folder(base,'T07 · '+key)
 nm=f'T07_{f}_{part}'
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
 color(o,c);o['区域']=q;o['层位']=f;o['设计标高_m']=z;o['版本']='04.T07.1';o['实体']=len(solids)
 o['依据']=['P004、原始下行梯及玻璃顶','P004、P029、原始中院分区','P004、P008、单座格栅架'][int(f[-1])-1]
 if part.endswith(('石盖','盖板','木座条','木背条','脚板','压顶','整石','凳身','出挑盖','端梁','方柱','纵向边框','踏面')) or part.startswith(('桌板','顶椽','细格','屏片')):
    mod=o.modifiers.new('边角微倒','BEVEL');mod.width=.0022;mod.segments=3;mod.limit_method='ANGLE';mod.harden_normals=True
 if '枝叶' in part:
    mod=o.modifiers.new('修剪圆边','BEVEL');mod.width=.039;mod.segments=3;mod.limit_method='ANGLE'
# 校园连续底托跨越了梯井，按外墙切局部孔；复用其原对象与所有属性。
stub=json.loads((e/'interface.json').read_text('utf8'))
obj=s.objects[stub['remove'][0]]
assert obj.data.users==1 and obj.get('区域')=='G02'
pts,faces=stub['parts'][0][-1][0]
vlocal=[tuple(obj.matrix_world.inverted() @ Vector(pt)) for pt in pts]
new=bpy.data.meshes.new('G02_F00_场地底托·T07井孔');new.from_pydata(vlocal,[],faces);new.update()
assert not new.validate()
bm=bmesh.new();bm.from_mesh(new)
assert all(edge.is_manifold and edge.is_contiguous for edge in bm.edges) and bm.calc_volume(signed=True)>0
bm.free()
for m0 in obj.data.materials:new.materials.append(m0)
obj.data=new
bpy.context.view_layer.update()
exec((p/'Scripts/views.py').read_text('utf-8-sig'))
local=s.view_layers.new('T07 · 单区检查');local.use=False
for lc in local.layer_collection.children:
 if any(child.collection in (base,cams) for child in lc.children):
    for child in lc.children:
        if child.collection not in (base,cams):child.exclude=True
 else:lc.exclude=True
local.update()
assert len([o for o in local.objects if o.type=='MESH'])==len(parts['parts'])+len(parts['keep']),(len(local.objects),len(parts['parts']),[o.name for o in local.objects if o.type=='MESH'][:5])
for prev,count in [('T05',4649),('T06',376),('T01',2022),('C04',397),('T04',2148),('T03',2056),('T02',2046),('F01',1330)]:
 view=s.view_layers[prev+' · 单区检查']
 view.layer_collection.children['10_VIEWS · 审查机位'].children[cams.name].exclude=True
 view.update()
 assert sum(o.type=='MESH' for o in view.objects)==count
s.render.filepath='//04_T07_'
s.render.resolution_percentage=100
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
print('保存',path,'本区',len(base.all_objects),'新网格',len(cache),'场景',len(s.objects))
