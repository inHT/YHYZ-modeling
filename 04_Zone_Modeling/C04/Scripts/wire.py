"""用独立检查点求值后的几何取线，俯视保留两侧接口和过渡台阶。"""
import bpy,bmesh,json,hashlib
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[1]
e=p/'Evidence'
path=p/'Project_Building_Zone_C04_v01.blend'
bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
edges={}
for o in s.objects:
 if o.type!='MESH' or o.get('区域') not in ('C04','T05','F01'):continue
 corners=[o.matrix_world@Vector(c) for c in o.bound_box]
 if max(v.x for v in corners)<21 or min(v.x for v in corners)>37.7 or max(v.z for v in corners)<4.348 or min(v.z for v in corners)>7.04:continue
 name=o.name
 bm=bmesh.new();bm.from_mesh(o.evaluated_get(dg).data)
 bm.transform(o.matrix_world);bm.normal_update();lines=set()
 for ed in bm.edges:
    if ed.calc_face_angle(0)<.30:continue
    a,b=[v.co.copy() for v in ed.verts]
    if a.z>b.z:a,b=b,a
    low=4.3498 if name.startswith("T05") else 5.6499
    if b.z<low or a.z>7.04:continue
    if b.z-a.z>1.e-7:
        if b.z>7.04:b=a.lerp(b,(7.04-a.z)/(b.z-a.z))
        if a.z<low:a=a.lerp(b,(low-a.z)/(b.z-a.z))
    xy=sorted([(round(v.x,5),round(v.y,5)) for v in (a,b)])
    if xy[0]!=xy[1]:lines.add((*xy[0],*xy[1]))
 if lines:edges[name]=sorted(lines)
 bm.free()
assert {o[:3] for o in edges}=={'T05','C04','F01'}
(e/'edges.json').write_text(json.dumps(edges,ensure_ascii=False),'utf8')
print('提取实际接口',len(edges),sum(map(len,edges.values())))
