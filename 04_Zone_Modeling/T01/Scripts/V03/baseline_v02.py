"""从已写盘工程核对单区、邻区指纹、评估网格、支承、标高和默认相机。"""
import bpy,bmesh,hashlib,csv,numpy as np,json,sys,collections
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V03'
root=p.parents[1]
sys.path.insert(0,str(root/'03_Main_Structure/Scripts'))
from check_source import source,sha
file=p/'Project_Building_Zone_T01_v02.blend'
assert sha(file)==sha(root/'真实校园建筑项目.blend')=='34a7d471567d8973410711fa88867b4b31025c15dcafa6cb98383568c8b7b7f6'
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

report=source()
report['objects01']={o.name:signature(o) for o in s.objects if o.name.startswith(('T01_','Z01_'))}
assert len(report['objects01'])==2118
report['sha']=sha(file)
report['photo']=sha(root/'游戏地图现实参考图片/楼梯口.jpg')
report['floors']=[]
for i,z in enumerate([.45,4.35,8.25,12.15,16.05],1):
 group=[ob for ob in s.objects if ob.name.startswith(f'T01_F{i:02d}_') and ob.name.endswith(('上行门框','下行门框','梯口立管','梯口抱箍','管卡支架','支架连接'))]
 assert len(group)==6
 ok,point,_,_,ob,_=s.ray_cast(bpy.context.evaluated_depsgraph_get(),Vector((-41.85,-17.6,z+1.55)),Vector((0,1,0)))
 report['floors'].append([i,[(o.name,list(o.location)) for o in group],ob.name,round(point.y,5)])
 print(i,[o.name for o in group],ob.name,point.y)
(e/'before.json').write_text(json.dumps(report,ensure_ascii=False,indent=1),'utf8')
