"""按原点提取分材质版中院内地表和冠层，核对平面，仅供设计定位。"""
import bpy,sys,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from base import *
file=next(r.glob('MC*每种*.blend'))
assert sha(file)==rd(p.parent/'F01/Evidence/source_hash.json')[file.name]
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
rows=[]
for ob in bpy.context.scene.objects:
 if ob.type!='MESH':continue
 m=ob.data;xyz=np.empty(3*len(m.polygons),np.float32);m.polygons.foreach_get('center',xyz)
 co=xyz.reshape(-1,3)@np.array(ob.matrix_world)[:3,:3].T+np.array(ob.matrix_world)[:3,3]
 mask=(co[:,0]>=-26)&(co[:,0]<=6)&(co[:,1]>-9)&(co[:,1]<20)&(co[:,2]>-69)&(co[:,2]<-41.99)
 if mask.any():
    n=np.empty_like(xyz);m.polygons.foreach_get('normal',n);mask &= n.reshape(-1,3)[:,2]>.5
    if mask.any():rows.append((ob.name,co[mask].round(3).tolist()))
dump(e/'below.json',rows)
print('面片',sum(len(v) for _,v in rows),len(rows))
