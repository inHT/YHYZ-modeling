"""分别从 G01 和 L01 的确认底稿装配。局部参数已是校园米制坐标。"""
import bpy,bmesh,numpy as np
from mathutils import Vector
from pathlib import Path
sys0=__import__('sys');sys0.path.insert(0,str(Path(__file__).resolve().parent))
from base import *
Z,tag=sys.argv[sys.argv.index('--')+1:];is1=Z=='L01';out=e if is1 else e2;dest=p if is1 else p2
path=dest/'Backup'/(tag+'.blend')
assert not path.exists(),path
file=b/'G01_v01.blend' if is1 else cp
if is1:assert sha(file)==rd(e/'before.json')['sha']
else:assert sha(cp)==sha(p2/'Backup/L01_v01.blend')
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
s.name='余杭一中 · 04 分区 · '+Z
s['说明']='立春图书馆 · 切换分区检查或两区合看。材质与试光仅在预览渲染时使用。'
def folder(parent,n):
 c=bpy.data.collections.new(n);parent.children.link(c);return c
base=bpy.data.collections[Z+(' · 立春图书馆东段' if is1 else ' · 西侧低厅')]
cams=folder(bpy.data.collections['10_VIEWS · 审查机位'],Z+' · 联检')
parts=rd(out/'parts.json')
for name in parts['remove']:
 o=s.objects[name];assert o.get('区域')==Z and o.get('版本')=='03.1' and name in rd(e/'before.json')['old']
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
groups={};cache={}
for q,f,z,part,c,solids in parts['parts']:
 assert q==Z
 key=f+' · '+dict(EN='缓弧与门廊',TX='馆名',EF='前庭连续窗',EW='南北山墙',WW='共享界面',RF='屋面及排水',SC='外遮阳栅',AT='共享大厅',ST='楼梯平台',RD='阅览厅',HL='西厅本体',LB='前厅',SE='阶梯座席',AD='报告空间',ME='侧台夹层',WL='折面门窗',BS='台口及舞台',SL='内侧楼梯')[f]
 if f not in groups:groups[f]=folder(base,Z+' · '+key)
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
 o['依据']='高段 · P009、011、020–022、051 与模型。背立面及室内为推定' if is1 else '西厅 · 依据原折面和下沉基座。报告用途和侧厅为推定'
 if part.endswith(('竖梃','外框','窗台','收口','压顶','书板','板边','木扶','端柱','扇框','缘石','字牌','坐垫','靠背','台面')) or '折栅' in part or '弧上竖肋' in part:
    mod=o.modifiers.new('微倒边','BEVEL');mod.width=.002;mod.segments=2;mod.limit_method='ANGLE';mod.harden_normals=True
bpy.context.view_layer.update()
exec((p/'Scripts/views.py').read_text('utf-8-sig'))
def layer(n,zones):
 local=s.view_layers.new(n);local.use=False
 for lc in local.layer_collection.children:
    match=lambda c:any(c.name.startswith(i+' ·') for i in zones)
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
if not is1:layer('立春图书馆 · 两区合看',['L01','L02'])
s.render.filepath='//04_'+Z+'_';s.render.resolution_percentage=100
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
dump(out/(tag+'.json'),dict(sha=sha(path),对象=len(parts['parts'])+len(parts['keep']),网格=len(cache),场景=len(s.objects)))
log('过程节点',f'[{Z}  {tag}](04_Zone_Modeling/{Z}/Backup/{path.name}) 已保存。保留原有标高、楼板和下沉界面。当前正在复查、完善与出图，尚未交付。')
print(path,len(s.objects),len(cache))
