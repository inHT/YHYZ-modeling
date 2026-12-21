"""从已写盘工程核对单区、邻区指纹、评估网格、支承、标高和默认相机。"""
import bpy,bmesh,hashlib,csv,numpy as np,json,sys,collections
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
root=p.parents[1]
sys.path.insert(0,str(root/'03_Main_Structure/Scripts'))
from check_source import source,sha

file=root/'真实校园建筑项目.blend'
assert sha(file)==sha(p/'Backup/T04_v02.blend')==sha(p.parent/'T04/Project_Building_Zone_T04_v02.blend')=='5071835f44e4f727d0b6bcef4943b51372e9bbf73d7fedb094810790f2e24074'
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
def signature(o):
 h=hashlib.sha256()
 h.update(str((o.data.name if o.data else None,o.type,tuple(o.color),o.hide_render,o.hide_get(),[x.name for x in o.users_collection],[(m.name,m.type,getattr(m,'width',None)) for m in o.modifiers])).encode())
 h.update(np.array(o.matrix_world).tobytes())
 if o.type=='MESH':
    m=o.data
    for seq,k,n,d in [(m.vertices,'co',3,np.float32),(m.loops,'vertex_index',1,np.int32),(m.polygons,'loop_start',1,np.int32),(m.polygons,'use_smooth',1,np.bool_)]:
        v=np.empty(len(seq)*n,dtype=d);seq.foreach_get(k,v);h.update(v)
    h.update(str([mat.name for mat in m.materials]).encode())
 return h.hexdigest()

data=source()
data['sha']=sha(file)
data.update(old={},outside={},near={})
dg=bpy.context.evaluated_depsgraph_get()
for o in s.objects:
 local=o.get('区域')=='F01'
 data['old' if local else 'outside'][o.name]=signature(o)
 if o.type!='MESH':continue
 coords=np.array([o.matrix_world@Vector(v) for v in o.bound_box])
 a,b=coords.min(0),coords.max(0)
 if local or (a[0]<58 and b[0]>33.1 and a[1]<116 and b[1]>-26 and a[2]<16 and b[2]>-.02):
    data['near'][o.name]=[a.tolist(),b.tolist()]
    if local:
        print(o.name,o.users_collection[0].name,a.round(3),b.round(3),[(m.type,getattr(m,'width',None)) for m in o.modifiers],len(o.data.polygons))
 if o.name=='F01_F01_路侧踏步':
    print('看台阶',sorted(set(round((o.matrix_world@v.co).y,3) for v in o.data.vertices)))
print('已确认区域及全景',[(vl.name,sum(o.type=='MESH' for o in vl.objects)) for vl in s.view_layers])
print('记录',len(data['old']),len(data['outside']))
(e/'before.json').write_text(json.dumps(data,ensure_ascii=False,indent=1),'utf8')
# 直接从原参照中提取看台范围的水平面和窄件。按世界坐标换算回原始格点，单独存档。
chunks=[]
for ob in bpy.data.collections['Linker Renderable Bake'].objects:
 m=ob.data;xyz=np.empty(3*len(m.polygons),np.float32)
 m.polygons.foreach_get('center',xyz)
 co=xyz.reshape(-1,3)@np.array(ob.matrix_world)[:3,:3].T+np.array(ob.matrix_world)[:3,3]
 mask=(co[:,0]>=46)&(co[:,0]<=73)&(co[:,1]>-32)&(co[:,1]<154)&(co[:,2]>-43)&(co[:,2]<-15)
 if mask.any():
    norm=np.empty_like(xyz);m.polygons.foreach_get('normal',norm)
    chunks.append(np.hstack((co[mask],norm.reshape(-1,3)[mask])))
raw=np.vstack(chunks)
np.save(e/'reference.npy',raw)
print('源模型局部面',len(raw))
