"""基于独立保留的 T01 v02，仅修改门组、楼梯间廊墙和立管，另存新文件。"""
import bpy,bmesh,numpy as np,hashlib,json,sys,csv
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V03'
tag=sys.argv[-1];path=p/(tag+'.blend')
assert not path.exists(),path
file=p/'Project_Building_Zone_T01_v02.blend'
before=json.loads((e/'before.json').read_text('utf8'))
assert hashlib.sha256(file.read_bytes()).hexdigest()==before['sha']=='34a7d471567d8973410711fa88867b4b31025c15dcafa6cb98383568c8b7b7f6'
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
assert len(s.objects)==3591
s.name='余杭一中 · T01 · 西梯门墙修订'
s['西梯依据']='用户实景 楼梯口.jpg · 西侧南北封闭梯 · 半层平台贴北窗墙 · 首层两组，其余楼层一组居中，廊面平接 · 04.T01.3'
base=bpy.data.collections['T01 · 教学一翼']
cams=bpy.data.collections['T01 · 联检']
core=bpy.data.collections['T01 · 西梯 · v02']
core.name='T01 · 西梯 · v03'
parts=json.loads((e/'delta.json').read_text('utf8'))
for name in parts['remove']:
 o=s.objects[name]
 assert o.get('区域')=='T01' and o.get('版本') =='04.T01.2' and name in before['objects01']
 bpy.data.objects.remove(o,do_unlink=True)
for source,(name,dx,dy) in parts['move'].items():
 o=s.objects[source]
 assert o.get('版本')=='04.T01.2' and o['区域']=='T01'
 mesh=o.data
 o.location.x+=dx;o.location.y+=dy
 o.name=name;o['版本']='04.T01.3';o['依据']='用户更正 · 首层双组，二至五层单组居中'
 assert o.name==name and o.data==mesh
palette=dict(墙='E8E6DC',瓷='DFE1DD',缝='62686A',板='D8D5CE',阶='B8B5AE',拱='404957',顶='53606E',栏='717880',网='535D65',机='B6B9B5',门='867966',青='415964',陶='BAB8B2',影='586268',梁='B5B5B0',铁='384149',钢='ABB1B6',木='AF8055',暖='BA9877',金='C0944C',基='888783',铺='B9B7B0',窗='425D69',玻='97B7BC',天='789FAF',石='C5C0B6',坪='748055',砂='E4DCCB',光='FCF5E2',底='4E5050')
def color(o,c):
 o.color=(*[(int(palette[c][i:i+2],16)/255)**2.2 for i in (0,2,4)],1)
 o['组别']=c

palette.update(裙='CEBBA9',棕='563B32',栗='83533C',枫='DFC4A7',套='C0B398',朱='BA2C27',阶='969695',陶='797874')
groups={};cache={}
for q,f,z,part,c,solids in parts['parts']:
 assert q=='T01'
 if f not in groups:
    groups[f]=core.children['T01 · 西梯 · '+f]
 nm=f'T01_{f}_{part}'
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
 color(o,c);o['区域']=q;o['层位']=f;o['设计标高_m']=z;o['版本']='04.T01.3';o['实体']=len(solids)

 if part in ('梯厅廊墙','梯厅踢脚'):
    ref=s.objects[f'T01_{f}_'+('外廊内墙' if part=='梯厅廊墙' else '廊侧踢脚')]
    o.color=ref.color[:]
 o['依据']='用户更正 · 梯口与教室墙齐平，门洞沿楼层变化'
 if part.endswith(('门扇','木扶手','梯段','门框','门把手','内窗板')):
    mod=o.modifiers.new('收边','BEVEL');mod.width=.004 if part.endswith('木扶手') else .0015
    mod.segments=3;mod.limit_method='ANGLE';mod.harden_normals=True
bpy.context.view_layer.update()
exec((p/'Scripts/V03/views.py').read_text('utf8'))
for layer in s.view_layers:layer.update()
assert len([o for o in s.view_layers['T01 · 单区检查'].objects if o.type=='MESH'])==2083-len(parts['remove'])+len(parts['parts'])
assert len([o for o in s.view_layers['T06 · 单区检查'].objects if o.type=='MESH'])==376
s.render.filepath='//04_T01_V03_'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
print('西梯修订',len(core.all_objects),'网格',len(cache),'对象',len(s.objects))
