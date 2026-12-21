"""重开后在临时场景中剖切实体。给截到的断面着色，保留后方体块。"""
from pathlib import Path
import sys,bpy,bmesh
from mathutils import Vector
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
file=p/'Project_Building_Zone_T07_v01.blend'
for kk,xx,sign in [(1,-8.81,1),(2,-6.42,-1)]:
 bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
 s=bpy.context.scene
 cam=s.objects['Z07_36_梯井纵剖'];s.camera=cam;cam.data.clip_start=.08
 cam.location=(xx-36*sign,3.92,-.75)
 cam.rotation_euler=Vector((sign,0,0)).to_track_quat('-Z','Y').to_euler()
 s.render.resolution_percentage=100;s.render.resolution_x=2290;s.render.resolution_y=1640
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
 s.display.shading.color_type='OBJECT';s.display.shading.show_object_outline=False
 dg=bpy.context.evaluated_depsgraph_get()
 nr=0
 for ob in list(s.objects):
    if ob.type!='MESH':continue
    if ob.get('区域')!='T07' or ob.get('层位','')[-1:]!='1':
        ob.hide_render=True;continue
    bds=[(ob.matrix_world@Vector(t))[0] for t in ob.bound_box]
    if all((k-xx)*sign<0 for k in bds):ob.hide_render=True;continue
    if all((k-xx)*sign>=0 for k in bds):continue
    bm=bmesh.new();bm.from_object(ob,dg);bm.transform(ob.matrix_world)
    old=[*bm.verts,*bm.edges,*bm.faces]
    result=bmesh.ops.bisect_plane(bm,geom=old,dist=.000001,plane_co=Vector((xx,0,0)),plane_no=Vector((sign,0,0)),clear_inner=True)
    edge=[v for v in result['geom_cut'] if isinstance(v,bmesh.types.BMEdge) and v.is_valid and v.is_boundary]
    caps=bmesh.ops.holes_fill(bm,edges=edge,sides=0)['faces'] if edge else []
    # 仅做剖面盖片，原件在渲染进程改为切开的网格。
    if caps:
        mesh=bpy.data.meshes.new('断口')
        pts=[];faces=[]
        for fc in caps:
            k=len(pts);pts.extend([tuple(v.co-Vector((.001*sign,0,0))) for v in fc.verts]);faces.append(list(range(k,len(pts))))
        mesh.from_pydata(pts,[],faces);mesh.update()
        ov=bpy.data.objects.new('断面',mesh);s.collection.objects.link(ov)
        ov.color=(.48,.117,.041,1) if ob.name.startswith('T07_S1') else (.10,.155,.182,1)
        nr+=len(faces)
    bm.transform(ob.matrix_world.inverted());mm=bpy.data.meshes.new('临时截件');bm.to_mesh(mm);bm.free()
    ob.modifiers.clear();ob.data=mm
 print('剖切面',kk,nr);assert nr>7
 s.render.filepath=str(e/('剖实%d.png'%kk))
 bpy.ops.render.render(write_still=True)
