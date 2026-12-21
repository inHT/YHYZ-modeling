"""由每个有差异的像素中心向场景发射测线，查验实际命中区域。"""
import bpy,json,collections
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
bpy.ops.wm.open_mainfile(filepath=str(p.parents[1]/'真实校园建筑项目.blend'),use_scripts=False)
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
cam=s.camera
w,h=cam['宽'],cam['高']
assert cam.name.startswith('ZF1_01')
fr=cam.data.view_frame(scene=s)
a,b=min(pt.x for pt in fr),max(pt.x for pt in fr)
c,d=min(pt.y for pt in fr),max(pt.y for pt in fr)
rows=[]
for x,y,err in json.loads((e/'pixels.json').read_text('utf8')):
 vec=Vector((a+(x+.5)/w*(b-a),d-(y+.5)/h*(d-c),fr[0].z))
 world=cam.matrix_world.to_3x3()@vec
 ok,co,normal,idx,o,m=s.ray_cast(dg,cam.location,world.normalized(),distance=700)
 rows.append([x,y,err,o.get('区域') if ok else '',o.name if ok else ''])
r={'相机':cam.name,'像素中心命中':dict(collections.Counter(q[3] for q in rows)),'明细':rows}
print(r['像素中心命中'])
(e/'pixel_hits.json').write_text(json.dumps(r,indent=1,ensure_ascii=False),'utf8')
