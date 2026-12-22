"""排查工作台多个会话的细小差异，按原相机透视还原像素中心命中。"""
import bpy,sys,json,collections
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
bpy.ops.wm.open_mainfile(filepath=str(p.parents[1]/'真实校园建筑项目.blend'),use_scripts=False)
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get();cam=s.camera
X=s.render.resolution_x;Y=s.render.resolution_y
assert (X,Y)==(3200,1670) and cam.name.startswith('ZG2_01_')
v=cam.data.view_frame(scene=s)
x0,x1=min(z.x for z in v),max(z.x for z in v)
y0,y1=min(z.y for z in v),max(z.y for z in v)
out=[];c=collections.Counter()
for k,val in json.loads((e/'reopen_pixels.json').read_text('utf8')).items():
    for x,y,d in val['坐标及差值']:
        vec=Vector((x0+(x+.5)/X*(x1-x0),y1-(y+.5)/Y*(y1-y0),v[0].z))
        aim=cam.matrix_world@vec
        h,pt,nrm,ix,ob,mat=s.ray_cast(dg,cam.location,(aim-cam.location).normalized(),distance=800)
        name=ob.name if h else '空'
        out.append([k,x,y,d,name,tuple(pt)]);c[name]+=1
(e/'reopen_hits.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),'utf8')
print('复渲差异点中心落点',c)
