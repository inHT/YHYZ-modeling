"""临时创建实际剖面，填补剖切后的柱、梁、墙体截面。不保存网格改动。"""
import bpy,bmesh,sys
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1]
name,prefix=sys.argv[-2:]
for i in (28,29,30,31,37) if '--bridge' not in sys.argv else (31,37):
 bpy.ops.wm.open_mainfile(filepath=str(p/(name+'.blend')),use_scripts=False)
 s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
 cam=next(o for o in s.objects if o.name.startswith('Z05_%02d_'%i))
 s.camera=cam
 if i in (28,29):
    normal=Vector((0,0,1));point=Vector((0,0,5.97))
 else:
    normal=Vector((0,-1,0));point=Vector((0,{30:21.431,31:40.121,37:46.729}[i],0))
 cam.data.clip_start=.1
 # 桥孔处保留近侧扶手和路面，去掉远端弧边投影，以便直接读出透空宽度。
 if i==37:cam.data.clip_end=point.y-cam.location.y+1.82
 new=[];count=0
 for o in list(s.objects):
    if o.type!='MESH' or not o.get('版本'):continue
    co=[o.matrix_world@Vector(c) for c in o.bound_box]
    if i==30 and o.get('区域')!='T05':o.hide_render=True;continue
    if i in (28,29,31,37) and o.get('区域') not in ['T01','T02','T03','T04','T05','C04','F01','G02','T07','C03']:o.hide_render=True;continue
    if i in (30,31,37) and min(v.y for v in co)>point.y+4:o.hide_render=True;continue
    side=[(v-point).dot(normal) for v in co]
    if max(side)<0:continue
    if min(side)>0:o.hide_render=True;continue
    bm=bmesh.new();bm.from_mesh(o.evaluated_get(dg).data);bm.transform(o.matrix_world)
    result=bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),dist=.00001,plane_co=point,plane_no=normal,clear_outer=True)
    edges=[ed for ed in result['geom_cut'] if isinstance(ed,bmesh.types.BMEdge) and ed.is_boundary]
    if edges:
        bmesh.ops.holes_fill(bm,edges=edges,sides=0)
        bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
    dark=any(k in o.name for k in ('墙','柱','竖框','护角','梯段','楼板','平台','跨路桥面','内环翻边','门垛','屋面','梁','封板','板端'))
    if dark:
        caps=[f for f in bm.faces if all(abs((v.co-point).dot(normal))<.00002 for v in f.verts)]
        if caps:
            cm=bpy.data.meshes.new('切面填色')
            verts=[];faces=[]
            for f in caps:
                faces.append(list(range(len(verts),len(verts)+len(f.verts))))
                verts.extend([tuple(v.co) for v in f.verts])
            cm.from_pydata(verts,[],faces);cm.update()
            new.append((o,cm,(.026,.090,.106,1) if o.get('区域')=='T05' else (.17,.185,.21,1)))
            bmesh.ops.delete(bm,geom=caps,context='FACES_ONLY')
    m=bpy.data.meshes.new('局部截面');bm.to_mesh(m);bm.free()
    new.append((o,m,o.color[:]));count+=1
 for o,m,col in new:
    o.hide_render=True
    newob=bpy.data.objects.new('截面_'+o.name,m);s.collection.objects.link(newob);newob.color=col
 s.display.shading.show_object_outline=True
 s.display.shading.object_outline_color=(.18,.2,.23)
 s.display.shading.shadow_intensity=.18
 s.render.resolution_x=cam['宽'];s.render.resolution_y=cam['高']
 s.render.filepath=str(p/('Preview' if prefix=='final' else 'Evidence')/(('' if prefix=='final' else prefix)+cam.name[4:]+'.png'))
 print(i,count)
 bpy.ops.render.render(write_still=True)
