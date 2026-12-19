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
assert sha(file)==sha(p/'Backup/T01_v03.blend')==sha(p.parent/'T01/Project_Building_Zone_T01_v03.blend')=='3e53c2cedeabcfba8d43dbf1f14aa600de5a373dbca06f3d274da08977a43788'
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
for name in ['T01','T06']:
 print(name,len([o for o in s.view_layers[name+' · 单区检查'].objects if o.type=='MESH']))
print(data)
data['sha']=sha(file)
data['old']={};data['outside']={};data['boxes']={}
for o in s.objects:
 if o.get('区域')=='T05':
    data['old'][o.name]=signature(o)
    a=np.array([o.matrix_world@Vector(pt) for pt in o.bound_box])
    row=[o.users_collection[0].name,o.data.name,o.data.users,*np.r_[a.min(0),a.max(0)].round(4).tolist()]
    data['boxes'][o.name]=row
    if o['层位'] in ['F02','RF']:print(o.name,row)
 else:data['outside'][o.name]=signature(o)
print(len(data['old']),len(data['outside']))
(e/'before.json').write_text(json.dumps(data,ensure_ascii=False,indent=1),'utf8')
# 将原始参照东廊附近的原始面心、法线、顶点范围投影出来，复核梯向与立面。
out=[]
for o in bpy.data.collections['Linker Renderable Bake'].objects:
 m=o.data
 ar=np.empty(len(m.polygons)*3,'f');m.polygons.foreach_get('center',ar)
 t=np.array(o.matrix_world)
 pts=ar.reshape(-1,3)@t[:3,:3].T+t[:3,3]
 x,y,z=pts.T
 for i in np.where((x>=14)&(x<=40)&(y>=-32)&(y<154)&(z>=-42)&(z<-28))[0]:
    fc=m.polygons[i];xyz=np.array([o.matrix_world@m.vertices[k].co for k in fc.vertices])
    out.append([*xyz.min(0),*xyz.max(0),*fc.normal])
np.save(e/'原始东廊.npy',np.array(out))
print(len(out))
