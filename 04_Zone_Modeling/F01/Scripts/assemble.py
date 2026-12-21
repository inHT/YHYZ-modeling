"""从三翼已确认文件在 F01 内重新装配，仅替换经核对的粗模。"""
import bpy,bmesh,numpy as np,hashlib,json,sys,csv
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
tag,=sys.argv[sys.argv.index('--')+1:]
path=p/'Backup'/(tag+'.blend')
assert not path.exists(),path
file=p/'Backup/T04_v02.blend'
assert hashlib.sha256(file.read_bytes()).hexdigest()==json.loads((e/'before.json').read_text('utf-8-sig'))['sha']
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
assert len(s.objects)==14807
s.name='余杭一中 · 04 分区 · F01'
s['说明']='F01 看台及附房。切换 F01 · 单区检查 查看折棚、座席、两端附房与平台。试光在渲染进程临时添加。'
def folder(parent,n):
 c=bpy.data.collections.new(n);parent.children.link(c);return c
base=bpy.data.collections['F01 · 看台及附房']
cams=folder(bpy.data.collections['10_VIEWS · 审查机位'],'F01 · 联检')
parts=json.loads((e/'parts.json').read_text('utf-8-sig'))
for name in parts['remove']:
 o=s.objects[name]
 assert o.get('区域')=='F01' and o.get('版本')=='03.1' and name in json.loads((e/'before.json').read_text('utf-8-sig'))['old']
 bpy.data.objects.remove(o,do_unlink=True)
palette=dict(墙='E8E6DC',瓷='DFE1DD',缝='62686A',板='D8D5CE',阶='B8B5AE',拱='404957',顶='53606E',栏='717880',网='535D65',机='B6B9B5',门='867966',青='415964',陶='BAB8B2',影='586268',梁='B5B5B0',铁='384149',钢='ABB1B6',木='AF8055',暖='BA9877',金='C0944C',基='888783',铺='B9B7B0',窗='425D69',玻='97B7BC',天='789FAF',石='C5C0B6',坪='748055',砂='E4DCCB',光='FCF5E2',底='4E5050')
def color(o,c):
 o.color=(*[(int(palette[c][i:i+2],16)/255)**2.2 for i in (0,2,4)],1)
 o['组别']=c
palette.update(裙='CEBBA9',棕='563B32',栗='83533C',枫='DFC4A7',套='C0B398',朱='BA2C27',阶='969695',陶='797874')

palette.update(暖石='B4ADA3',浅石='BFBBB1',中石='A6A39D',砂='C7C4BA',浅灰='B9B8B3',嵌='6B7375',槽='41474C',饰='BEC3C2',轨='606668',清='AFD5DB')
palette.update(棚='FAF7ED',膜='F6F3E9',架='EAEBE8',台='727B81',深='313E49',蓝='1176C1',红='A92E38',黄='EBA335',墨='30373B',闪='FFD27F',暗蓝='12477C',银='CED2D3')
roof=bpy.data.collections['F01 · 看台及附房 · 顶']
groups={};cache={}
for q,f,z,part,c,solids in parts['parts']:
 assert q=='F01'
 key=f+' · '+dict(RD='沿街附房及柱廊',EN='两端附房与北通道',LF='南端升降联系',ST='座席阶台',IS='通场踏步和扶手',CB='中央看台',GD='平台收边与护栏',RF='悬挑桁架',SK='九跨折棚',DR='天沟及落管',SE='分色座椅',BR='钢柱及节点')[f]
 if f not in groups:groups[f]=folder(roof if f in ['SK','RF','DR','BR'] else base,'F01 · '+key)
 nm=f'F01_{f}_{part}'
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
 color(o,c);o['区域']=q;o['层位']=f;o['设计标高_m']=z;o['版本']='04.F01.1';o['实体']=len(solids)
 o['依据']='P003、007、030–032、034、060、062；室内、结构截面和分格推定'
 if f in ('RF','BR','DR') and ('管' in part or '弦' in part or '撑' in part or '柱身' in part):
    if not cache[sig].get('筒身'):
        for poly in cache[sig].polygons:
            if len(poly.vertices)==4:poly.use_smooth=True
        cache[sig]['筒身']=True
 if part.endswith(('框料','门扇边框','外窗台','腰板','门廊柱','场面明檐','层显','钢基座','石基','檐面','压顶','弧石','栏柱','托板','收头','承压板','实板','披边','扶手端','灯座','墙帽')):
    mod=o.modifiers.new('边角微倒','BEVEL');mod.width=.002;mod.segments=2;mod.limit_method='ANGLE';mod.harden_normals=True

bpy.context.view_layer.update()
exec((p/'Scripts/views.py').read_text('utf-8-sig'))
local=s.view_layers.new('F01 · 单区检查');local.use=False
for lc in local.layer_collection.children:
 if any(child.collection in (base,roof,cams) for child in lc.children):
    for child in lc.children:
        if child.collection not in (base,roof,cams):child.exclude=True
 else:lc.exclude=True
local.update()
assert len([o for o in local.objects if o.type=='MESH'])==len(parts['parts'])+len(parts['keep']),(len(local.objects),len(parts['parts']),[o.name for o in local.objects if o.type=='MESH'][:5])
for prev,count in [('T05',4649),('T06',376),('T01',2022),('C04',397),('T04',2148),('T03',2056),('T02',2046)]:
 view=s.view_layers[prev+' · 单区检查']
 view.layer_collection.children['10_VIEWS · 审查机位'].children[cams.name].exclude=True
 view.update()
 assert sum(o.type=='MESH' for o in view.objects)==count
s.render.filepath='//04_F01_'
s.render.resolution_percentage=100
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
print('保存',path,'本区',len(base.all_objects)+len(roof.all_objects),'新网格',len(cache),'场景',len(s.objects))
