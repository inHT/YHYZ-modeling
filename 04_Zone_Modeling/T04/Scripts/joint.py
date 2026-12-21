"""在最终工程内切出五处接楼局部剖面，蓝色为本翼受切结构、灰色为既有邻区。"""
import bpy,bmesh,sys,json
from mathutils import Vector
from pathlib import Path
d=Path(__file__).resolve().parents[2]
for q,x0,y0,z0,width,ycut,look,note in [
   ('T04',-41.9,109.50,4.00,17.8,-41.89,(-1,0,0),'教餐廊通长剖面'),
   ('T04',11.48,109.50,4.00,17.8,11.48,(-1,0,0),'生活廊通长剖面'),
   ('T03',-52.04,57.78,8.17,20.86,57.78,(0,-1,0),'门厅西端剖面'),
   ('T02',-51.89,31.76,9.2,2.08,31.76,(0,-1,0),'檐后沟剖面'),
   ('T02',-37.63,32.12,10.36,13,-37.64,(1,0,0),'环廊采光窗剖面')]:
 if '--adjust' in sys.argv and q=='T02':continue
 p=d/q
 bpy.ops.wm.open_mainfile(filepath=str(d.parent/'真实校园建筑项目.blend'),use_scripts=False)
 s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
 cam=s.camera
 cam.data.type='ORTHO';cam.data.ortho_scale=width;cam.data.shift_y=0
 point=Vector((x0,y0,z0));normal=Vector(look)
 point[0 if look[0] else 1]=ycut
 cam.location=point+normal*19;cam.rotation_euler=normal.to_track_quat('Z','Y').to_euler()
 cam.data.clip_start=.1;cam.data.clip_end=19+(1.22 if q=='T02' else 1.93 if q=='T03' else 1.74)
 new=[];count=0
 for o in list(s.objects):
    if o.type!='MESH' or not o.get('版本'):continue
    if o.get('区域') not in [q,'T06','C02','C03']:o.hide_render=True;continue
    co=[o.matrix_world@Vector(c) for c in o.bound_box]
    if any(min(v[j] for v in co)>point[j]+width or max(v[j] for v in co)<point[j]-width for j in range(3)):o.hide_render=True;continue
    side=[(v-point).dot(normal) for v in co]
    if max(side)<0:continue
    if min(side)>0:o.hide_render=True;continue
    bm=bmesh.new();bm.from_mesh(o.evaluated_get(dg).data);bm.transform(o.matrix_world)
    result=bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),dist=.00001,plane_co=point,plane_no=normal,clear_outer=True)
    edges=[ed for ed in result['geom_cut'] if isinstance(ed,bmesh.types.BMEdge) and ed.is_boundary]
    if edges:
        bmesh.ops.holes_fill(bm,edges=edges,sides=0)
        bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
    dark=any(k in o.name for k in ('墙','柱','竖框','护角','梯段','楼板','平台','门垛','屋面','梁','封板','板端','檐','横额','管嘴','套筒','压顶','窗下墙'))
    if dark:
        caps=[f for f in bm.faces if all(abs((v.co-point).dot(normal))<.00002 for v in f.verts)]
        if caps:
            cm=bpy.data.meshes.new('切面填色')
            verts=[];faces=[]
            for f in caps:
                faces.append(list(range(len(verts),len(verts)+len(f.verts))))
                verts.extend([tuple(v.co) for v in f.verts])
            cm.from_pydata(verts,[],faces);cm.update()
            new.append((o,cm,(.026,.090,.106,1) if o.get('区域')==q else (.17,.185,.21,1)))
            bmesh.ops.delete(bm,geom=caps,context='FACES_ONLY')
    m=bpy.data.meshes.new('局部截面');bm.to_mesh(m);bm.free()
    new.append((o,m,o.color[:]));count+=1
 for o,m,col in new:
    o.hide_render=True
    newob=bpy.data.objects.new('截面_'+o.name,m);s.collection.objects.link(newob);newob.color=col
 s.display.shading.show_object_outline=True
 s.display.shading.object_outline_color=(.18,.2,.23)
 s.display.shading.shadow_intensity=.18
 s.render.resolution_x=2200;s.render.resolution_y=1850 if q=='T03' else 1420
 s.render.resolution_percentage=100
 s.render.filepath=str(p/'Evidence'/(note+'.png'))
 print(note,count)
 bpy.ops.render.render(write_still=True)
