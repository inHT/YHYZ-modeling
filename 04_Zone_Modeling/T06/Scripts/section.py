"""临时创建实际剖面，填补剖切后的柱、梁、墙体截面。不保存网格改动。"""
import bpy,bmesh,sys
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1]
for i in (19,20):
 bpy.ops.wm.open_mainfile(filepath=str(p/'Project_Building_Zone_T06_v01.blend'),use_scripts=False)
 s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
 cam=next(o for o in s.objects if o.name.startswith('Z06_%02d_'%i))
 s.camera=cam
 if i==19:
    cam.location.x=-46.42;cam.location.y=30.94;cam.data.ortho_scale=18.6
    normal=Vector((0,0,1));point=Vector((0,0,5.88))
 else:
    normal=Vector((0,-1,0));point=Vector((0,44.895,0))
 cam.data.clip_start=.1
 new=[];count=0
 for o in list(s.objects):
    if o.type!='MESH' or not o.get('版本'):continue
    if i==20 and o.get('区域')!='T06':o.hide_render=True;continue
    co=[o.matrix_world@Vector(c) for c in o.bound_box]
    if i==19 and (max(v.y for v in co)<22 or min(v.y for v in co)>39 or min(v.x for v in co)>-36 or max(v.x for v in co)<-56):o.hide_render=True;continue
    if i==20 and min(v.y for v in co)>61:o.hide_render=True;continue
    side=[(v-point).dot(normal) for v in co]
    if max(side)<0:continue
    if min(side)>0:o.hide_render=True;continue
    bm=bmesh.new();bm.from_mesh(o.evaluated_get(dg).data);bm.transform(o.matrix_world)
    result=bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),dist=.00001,plane_co=point,plane_no=normal,clear_outer=True)
    edges=[ed for ed in result['geom_cut'] if isinstance(ed,bmesh.types.BMEdge) and ed.is_boundary]
    if edges:bmesh.ops.holes_fill(bm,edges=edges,sides=0)
    m=bpy.data.meshes.new('局部截面');bm.to_mesh(m);bm.free()
    new.append((o,m));count+=1
 for o,m in new:
    o.hide_render=True
    newob=bpy.data.objects.new('截面_'+o.name,m);s.collection.objects.link(newob);newob.color=o.color
 s.display.shading.show_object_outline=True
 s.display.shading.object_outline_color=(.18,.2,.23)
 s.display.shading.shadow_intensity=.18
 s.render.resolution_x=cam['宽'];s.render.resolution_y=cam['高']
 s.render.filepath=str(p/'Preview'/(cam.name[4:]+'.png'))
 print(i,count)
 bpy.ops.render.render(write_still=True)
