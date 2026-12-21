"""从三院已确认文件在 G01 内重新装配，仅替换经核对的粗模。"""
import bpy,bmesh,numpy as np,hashlib,json,sys,csv
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
tag,=sys.argv[sys.argv.index('--')+1:]
path=p/'Backup'/(tag+'.blend')
assert not path.exists(),path
file=p/'Backup/T07_v01.blend'
assert hashlib.sha256(file.read_bytes()).hexdigest()==json.loads((e/'before.json').read_text('utf-8-sig'))['sha']
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
assert len(s.objects)==16759
s.name='余杭一中 · 04 分区 · G01'
s['说明']='G01 临街主门。切换 G01 · 单区检查 查看街侧门额、折翼、门卫房与景石。试光在渲染进程临时添加。'
def folder(parent,n):
 c=bpy.data.collections.new(n);parent.children.link(c);return c
base=bpy.data.collections['G01 · 临街主门']
cams=folder(bpy.data.collections['10_VIEWS · 审查机位'],'G01 · 联检')
parts=json.loads((e/'local.json').read_text('utf-8-sig'))
for name in parts['remove']:
 o=s.objects[name]
 assert o.get('区域')=='G01' and o.get('版本')=='03.1' and name in json.loads((e/'before.json').read_text('utf-8-sig'))['old']
 bpy.data.objects.remove(o,do_unlink=True)
palette=dict(墙='E8E6DC',瓷='DFE1DD',缝='62686A',板='D8D5CE',阶='B8B5AE',拱='404957',顶='53606E',栏='717880',网='535D65',机='B6B9B5',门='867966',青='415964',陶='BAB8B2',影='586268',梁='B5B5B0',铁='384149',钢='ABB1B6',木='AF8055',暖='BA9877',金='C0944C',基='888783',铺='B9B7B0',窗='425D69',玻='97B7BC',天='789FAF',石='C5C0B6',坪='748055',砂='E4DCCB',光='FCF5E2',底='4E5050')
def color(o,c):
 o.color=(*[(int(palette[c][i:i+2],16)/255)**2.2 for i in (0,2,4)],1)
 o['组别']=c
palette.update(裙='CEBBA9',棕='563B32',栗='83533C',枫='DFC4A7',套='C0B398',朱='BA2C27',阶='969695',陶='797874')

palette.update(暖石='B4ADA3',浅石='BFBBB1',中石='A6A39D',砂='C7C4BA',浅灰='B9B8B3',嵌='6B7375',槽='41474C',饰='BEC3C2',轨='606668',清='AFD5DB')
palette.update(棚='FAF7ED',膜='F6F3E9',架='EAEBE8',台='727B81',深='313E49',蓝='1176C1',红='A92E38',黄='EBA335',墨='30373B',闪='FFD27F',暗蓝='12477C',银='CED2D3')
palette.update(灰砖='B5B2A9',暖砖='BBB5A9',米砖='C0BBB0',深砖='ABA89F',草='728453',树皮='604F3F',砂缝='716E69',紫叶='593B42',冬青='455831',黄杨='697C40',暖木='BE915F',橡木='A47A51',赤木='824937',深木='693625',棕木='915239',炭='343E47',雾玻='88B1BD',花岗='9C9994')
palette.update(面='DDDCD4',肋='485159',暖光='FFE3B3',暗槽='1C232A',格栅='876646',岩='ABA9A8',墨字='27292E',红印='87382F',灯红='AB3121',柏='4A5D32',花叶='756358',边='919392',标金='DAAC65',古铜='86582F',镂='4E585E')
groups={};cache={}
for q,f,z,part,c,solids in parts['parts']:
 assert q=='G01'
 key=f+' · '+dict(RW='右折翼',LW='左折翼',RG='右门卫房',LG='左门卫房',RT='右屋面',LT='左屋面',BM='门楣主梁',FN='竖肋及檐口',AP='门前铺地',FX='街侧设施',ST='校名景石',GL='题字',LN='可拆挂灯',BS='门岗设施')[f]
 if f not in groups:groups[f]=folder(base,'G01 · '+key)
 nm=f'G01_{f}_{part}'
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
 o=bpy.data.objects.new(nm,cache[sig]);groups[f].objects.link(o);o.location=((-116.07+(center[0]+center[1])/2**.5),-28.47+(center[1]-center[0])/2**.5,center[2]);o.rotation_euler.z=-.7853981633974483
 color(o,c);o['区域']=q;o['层位']=f;o['设计标高_m']=z;o['版本']='04.G01.1';o['实体']=len(solids)
 o['依据']='P013、016、017、019、104。侧房分隔、入口细部、屋面及景石尺寸按现有证据拟合'
 if part.endswith(('板组','檐底肋','木格包边','落地窗外框','竖挺','压顶','包口','保护板','石盖','柱头','门口边框','石踏面','肋帽','台柜','字板')) or '竖肋' in part or '木格片' in part:
    mod=o.modifiers.new('折边微倒','BEVEL');mod.width=.002;mod.segments=2;mod.limit_method='ANGLE';mod.harden_normals=True
 if part.startswith(('景石主体','灯身','石球','球座','护柱圆环','红笼')):
    for poly in o.data.polygons:poly.use_smooth=len(poly.vertices)<=4
bpy.context.view_layer.update()
exec((p/'Scripts/views.py').read_text('utf-8-sig'))
local=s.view_layers.new('G01 · 单区检查');local.use=False
for lc in local.layer_collection.children:
 if any(child.collection in (base,cams) for child in lc.children):
    for child in lc.children:
        if child.collection not in (base,cams):child.exclude=True
 else:lc.exclude=True
local.update()
assert len([o for o in local.objects if o.type=='MESH'])==len(parts['parts'])+len(parts['keep']),(len(local.objects),len(parts['parts']),[o.name for o in local.objects if o.type=='MESH'][:5])
for prev,count in [('T05',4649),('T06',376),('T01',2022),('C04',397),('T04',2148),('T03',2056),('T02',2046),('F01',1330),('T07',557)]:
 view=s.view_layers[prev+' · 单区检查']
 view.layer_collection.children['10_VIEWS · 审查机位'].children[cams.name].exclude=True
 view.update()
 assert sum(o.type=='MESH' for o in view.objects)==count
s.render.filepath='//04_G01_'
s.render.resolution_percentage=100
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
print('保存',path,'本区',len(base.all_objects),'新网格',len(cache),'场景',len(s.objects))
