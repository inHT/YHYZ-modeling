"""打开 C04 交接版，检查全部教学翼的实际边界并读取原参照面。"""
import bpy,hashlib,sys,json,numpy as np
from pathlib import Path
p=Path(__file__).resolve().parents[1];r=p.parents[1]
sys.path.insert(0,str(r/'03_Main_Structure/Scripts'))
from check_source import source,sha
f=r/'真实校园建筑项目.blend'
assert sha(f)==sha(p.parent/'C04/Project_Building_Zone_C04_v01.blend')=='2cc497c6ede8aad9788ce6e026680dd66b9f7193ccb16f3ba5a1c5a0abe0f554'
bpy.ops.wm.open_mainfile(filepath=str(f),use_scripts=False)
data=source();s=bpy.context.scene
print(data['objects'],data['cam'])
from mathutils import Vector
bounds={}
for q in ('T04','T03','T02','T01','T05','T06','T07'):
 obs=[o for o in s.objects if o.get('区域')==q]
 b={}
 for o in obs:
    v=np.array([o.matrix_world@Vector(c) for c in o.bound_box])
    b[o.name]=[v.min(0).round(5).tolist(),v.max(0).round(5).tolist(),o.data.name,o.users_collection[0].name]
 bounds[q]=b
 print(q,len(obs),list(b.values())[0][3] if b else '')
(p/'Evidence/start.json').write_text(json.dumps(bounds,ensure_ascii=False),'utf8')
raw=[]
for o in bpy.data.collections['Linker Renderable Bake'].objects:
 m=o.data;v=np.empty(len(m.polygons)*3,np.float32)
 m.polygons.foreach_get('center',v)
 co=v.reshape(-1,3)@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3]
 sel=(co[:,0]>-83)&(co[:,0]<19)&(co[:,1]>-32)&(co[:,1]<157)&(co[:,2]>=-44)
 if sel.any():
    n=np.empty_like(v);m.polygons.foreach_get('normal',n)
    raw.append(np.hstack((co[sel],n.reshape(-1,3)[sel])))
np.save(p/'Evidence/original.npy',np.vstack(raw))
print('参照局部面',len(np.vstack(raw)))
