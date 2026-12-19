"""从 v01 开始逐项替换，并保持相邻分区、梯段、平台和审查层。"""
import bpy,bmesh,numpy as np,hashlib,json,sys
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V02'
tag,=sys.argv[sys.argv.index('--')+1:]
path=p/'Backup/V02'/(tag+'.blend')
assert not path.exists(),path
file=p/'Backup/V02/Project_Building_Zone_T05_v01.blend'
assert hashlib.sha256(file.read_bytes()).hexdigest()==json.loads((e/'source.json').read_text('utf8'))['sha']
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
assert len(s.objects)==8284
cams=bpy.data.collections['T05 · 联检']
delta=json.loads((e/'delta.json').read_text('utf8'))
for n in delta['撤换']:
 o=s.objects[n]
 assert n.startswith('T05_') and o.get('区域')=='T05'
 bpy.data.objects.remove(o,do_unlink=True)
palette=dict(墙='E8E6DC',瓷='DFE1DD',缝='62686A',板='D8D5CE',阶='B8B5AE',拱='404957',顶='53606E',栏='717880',网='535D65',机='B6B9B5',门='867966',青='415964',陶='BAB8B2',影='586268',梁='B5B5B0',铁='384149',钢='ABB1B6',木='AF8055',暖='BA9877',金='C0944C',基='888783',铺='B9B7B0',窗='425D69',玻='97B7BC',天='789FAF',石='C5C0B6',坪='748055',砂='E4DCCB',光='FCF5E2',底='4E5050')
def color(o,c):
 o.color=(*[(int(palette[c][i:i+2],16)/255)**2.2 for i in (0,2,4)],1)
 o['组别']=c
palette.update(脊='76869A',裙='CEBBA9',棕='563B32',栗='83533C',枫='DFC4A7',套='C0B398',朱='BA2C27',阶='969695',陶='797874')

groups={};cache={}
for q,f,z,part,c,solids in delta['新增']:
 assert q=='T05'
 key=f+' · '+dict(EN='前廊和缓坡',RF='坡顶与排水',F01='首层',F02='二层',F03='三层',F04='四层',F05='五层')[f]
 if f not in groups:groups[f]=bpy.data.collections.get('T05 · '+key)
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
 color(o,c);o['区域']=q;o['层位']=f;o['设计标高_m']=z;o['版本']='04.T05.2';o['实体']=len(solids)
 o['依据']='用户反馈及三张航拍 · 敞开梯口和连续折坡 · 收边尺寸为推定'
 if part.endswith(('木扶手','门扇','坡口','压顶','框梃','斜扶手','梯段','挑檐','外边梁','白框','门框','窗台','握杆')):
    mod=o.modifiers.new('边角微倒','BEVEL');mod.width=.0025;mod.segments=2;mod.limit_method='ANGLE';mod.harden_normals=True

bpy.context.view_layer.update()
exec((p/'Scripts/V02/views.py').read_text('utf8'))
s['说明']='T05 v02 · 梯口敞开，四翼顺坡接续。机位 47 看楼梯，41 至 46 看屋顶。'
s['T05_校审']='04.T05.2'
s.render.filepath='//04_T05_V02_'
for code,count in [('T06',376),('T01',2022),('T05',4753-len(delta['撤换'])+len(delta['新增']))]:
 layer=s.view_layers[code+' · 单区检查']
 layer.update()
 assert sum(o.type=='MESH' for o in layer.objects)==count,code
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
print('保存',path,'新增网格',len(cache),'场景',len(s.objects))
