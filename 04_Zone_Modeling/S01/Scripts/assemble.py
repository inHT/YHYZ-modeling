"""从已核对的上个检查点 装配本区，保留共用底托和其他所有区原对象。"""
import bpy,bmesh,numpy as np
from mathutils import Vector
from pathlib import Path
sys0=__import__('sys');sys0.path.insert(0,str(Path(__file__).resolve().parent))
from base import *
Z,tag=sys.argv[sys.argv.index('--')+1:];assert Z in zones;out=w/Z/'Evidence';dest=w/Z;p=w/'S01';idx=zones.index(Z)
path=dest/'Backup'/(tag+'.blend')
assert not path.exists(),path
file=b/'S04_v02.blend' if idx==0 else cp(zones[idx-1])
sha0=sha(file)
assert sha0==(rd(e/'before.json')['sha'] if idx==0 else rd(w/zones[idx-1]/'Evidence/verified.json')['sha'])
if idx:
 to=dest/'Backup'/file.name
 backup(file,to)
file0=rd(e/'before.json')
plan=rd(out/'layout.json')
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
s.name='余杭一中 · 04 分区 · '+Z
s['说明']='南组团三翼 ·  单区或校园全景。材质与试光仅在预览渲染时使用。'
def folder(parent,n):
 c=bpy.data.collections.new(n);parent.children.link(c);return c
oldground=bpy.data.collections[file0['集合'][Z+'_F01_南翼楼板']]
site=next(c for c in bpy.data.collections if oldground.name in c.children)
base=oldground
roofbase=bpy.data.collections[file0['集合'][Z+'_RF_顶层封板']]
cams=folder(bpy.data.collections['10_VIEWS · 审查机位'],Z+' · 联检')
parts=rd(out/'parts.json')
for name in parts['remove']:
 o=s.objects[name];assert o.get('区域')==Z and o.get('版本')=='03.1' and name in file0['old']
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

palette.update(面='D9DBD7',窗='425D69',暗铜='8E6E4A',典籍='734638',席红='874540',砂岩='B9B3A5',地毯='68413F',幕='5D2830',衬='40434B',枣木='916248',棕灰='87817A',羊皮='EBD5A5',古金='B49A6B',书蓝='3F6077',书绿='4D6050',书米='DCC7A1',书棕='80493B')
palette.update(花红='963044',松='374921',叶='68833C',叶亮='8F9E42',绿荫='506629',草丘='798840',灰砖='BDBBB4',米砖='C3C0B7',深砖='B2ADA3',暖砖='C1BDB1',台石='D3CDBE',纸='EEEAE0',图青='33827E',球灯='FFF0C8',灯金='DFAD61',丝红='A72B2C',绯='C23A32',幕玻='678287')
palette.update(路='555961',肋='767E84',暖木='CAA479',格栅='A37750',桦木='BC946F',木边='936846',板='D9D7CE',瓷='EEEDE9',拉丝='9B9790',白漆='F2F1EC',磨石='BCB7AB',天花='E7E4DC',防水='909797',胶条='464D4F',铝='B1B0AA',格片='C9A273',中框='A9A298')
palette.update(内='E2DFD7',细栏='46545C',孔底='31414D',金字='966636',字灰='36383B',梯板='BEBCB2',玻青='354B57')
groups={};cache={}
for q,f,z,part,c,solids in parts['parts']:
 assert q==Z
 key=f+' · '+('可换字牌' if f=='ID' else '屋面' if f=='RF' else '首层' if f=='F01' else '二层' if f=='F02' else '三层' if f=='F03' else '四层' if f=='F04' else '五层')
 if f not in groups:groups[f]=folder(roofbase if f=='RF' else base,Z+' · '+key)
 nm=f'{Z}_{f}_{part}'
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
 color(o,c);o['区域']=q;o['层位']=f;o['设计标高_m']=z;o['版本']='04.'+Z+'.1';o['实体']=len(solids)
 o['依据']='南组团 P014、015、090–096 与原模层面，详见本翼报告。'
 if part.startswith(('廊柱','入口柱','窗间肋','车口门套','门厅柱','外窗白框','端廊柱','半层平台','格栅外框')):
    mod=o.modifiers.new('微倒边','BEVEL');mod.width=.002;mod.segments=2;mod.limit_method='ANGLE';mod.harden_normals=True
bpy.context.view_layer.update()
exec((p/'Scripts/views.py').read_text('utf-8-sig'))
def layer(n,zones):
 local=s.view_layers.new(n);local.use=False
 for lc in local.layer_collection.children:
    match=lambda c:any(c.name.startswith(k+' · 南组团') for k in zones)
    if any(match(child.collection) for child in lc.children):
        for child in lc.children:
            if not match(child.collection):child.exclude=True
    else:lc.exclude=True
 local.update()
 its={o.name for o in local.objects if o.type=='MESH'};want={o.name for o in s.objects if o.type=='MESH' and o.get('区域') in zones}
 assert its==want,(len(its),len(want),sorted(want-its)[:4],sorted(its-want)[:4])
 print(n,len(its))
for old in s.view_layers:
 if old.name.endswith('单区检查'):old.layer_collection.children['10_VIEWS · 审查机位'].children[cams.name].exclude=True
layer(Z+' · 单区检查',[Z])

if idx==2:layer('南三翼 · 合看',['S01','S02','S03'])
before_layers=rd(w/'S04/Evidence/verified.json')['图层']
for checklayer in s.view_layers:
 if checklayer.name in before_layers and checklayer.name!='ViewLayer':
    checklayer.update()
    assert sum(o.type=='MESH' for o in checklayer.objects)==before_layers[checklayer.name],checklayer.name
s.render.filepath='//04_'+Z+'_';s.render.resolution_percentage=100
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
dump(out/(tag+'.json'),dict(输入=sha0,清单=sha(out/'parts.json'),sha=sha(path),对象=len(parts['parts'])+len(parts['keep']),网格=len(cache),场景=len(s.objects)))
status(f'已保存 [{Z} {tag}](04_Zone_Modeling/{Z}/Backup/{path.name})。本次装配以前一翼已核验版为基础。当前候选尚待核验和出图，保留 S04 原版。')
print(path,len(s.objects),len(cache))
