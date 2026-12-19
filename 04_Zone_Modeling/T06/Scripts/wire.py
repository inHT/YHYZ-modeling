"""重开后导出局部特征棱，检查单区视图与接缝。"""
import bpy,bmesh,json,numpy as np
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(p/'Project_Building_Zone_T06_v01.blend'),use_scripts=False)
s=bpy.context.scene
local=s.view_layers['T06 · 单区检查']
local.update()
visible=[o for o in local.objects if o.type=='MESH']
assert len(visible)==376 and all(o.get('区域')=='T06' for o in visible)
dg=bpy.context.evaluated_depsgraph_get()
segments=[]
for o in s.objects:
 if o.type!='MESH' or o.get('区域') not in ('T01','T02','T03','T04','T06'):continue
 if o.get('层位') not in ['F01','F02','EN']:continue
 if o.get('区域')=='T06' and o.get('层位')=='EN':continue
 obj=o.evaluated_get(dg);m=obj.to_mesh()
 bm=bmesh.new();bm.from_mesh(m)
 group=0 if o['区域']!='T06' else 2 if 'LK1' in o.name else 1
 for ed in bm.edges:
    if ed.calc_face_angle(0)<.34:continue
    u,v=(o.matrix_world@a.co for a in ed.verts)
    if min(u.x,v.x)>-42 or max(u.x,v.x)<-53 or min(u.z,v.z)>6.22 or max(u.z,v.z)<4.11:continue
    if min(abs((u.y+v.y)/2-y) for y in (17.52,32.12))<10 or abs(u.y-v.y)>5:
        segments.append([group,*[round(t,5) for t in (*u,*v)]])
 bm.free();obj.to_mesh_clear()
(p/'Evidence/edges.json').write_text(json.dumps(segments,separators=(',',':')),'utf8')
print('视图隔离核对',len(visible),'边线',len(segments))
