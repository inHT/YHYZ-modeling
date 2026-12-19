from pathlib import Path
import bpy, time, numpy as np, json, collections, math
from mathutils import Vector
base=Path(__file__).resolve().parents[1]
def load(i):
    path=Path(json.loads((base/'Evidence/originals.json').read_text('utf8'))[i]['Path'])
    start=time.perf_counter()
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    print(i,path.name,time.perf_counter()-start,flush=True)
    return bpy.context.scene
def shots(s,obs,index):
    # 在内存中添加临时正交相机，绝不回写源文件
    cam=bpy.data.objects.new('临时调查相机',bpy.data.cameras.new('调查'))
    s.collection.objects.link(cam)
    s.camera=cam
    cam.data.type='ORTHO'
    cam.data.clip_end=10000
    coords=np.array([o.matrix_world @ Vector(c) for o in obs for c in o.bound_box])
    center=(coords.min(0)+coords.max(0))/2
    s.render.engine='BLENDER_WORKBENCH'
    s.render.resolution_percentage=100
    s.render.image_settings.file_format='PNG'
    s.render.resolution_x=1400
    s.render.resolution_y=1120
    s.render.film_transparent=True
    s.view_settings.view_transform='Standard'
    sh=s.display.shading
    sh.light='STUDIO'
    sh.color_type='MATERIAL'
    sh.show_cavity=True
    sh.cavity_type='BOTH'
    sh.show_specular_highlight=False
    s.display.render_aa='5'
    for name,axis in [('iso',(1,-1,1)),('plan',(0,0,1))]:
        q=Vector(axis).to_track_quat('Z','Y')
        cam.location=Vector(center)+Vector(axis).normalized()*1900
        cam.rotation_euler=q.to_euler()
        p=(coords-center) @ np.array(q.to_matrix())
        cam.data.ortho_scale=float(max(np.ptp(p,axis=0)[:2]*[1,1.25])*1.04)
        s.render.filepath=str(base/f'Evidence/{index}_{name}.png')
        bpy.ops.render.render(write_still=True)
def info(i):
    s=load(i)
    obs=[o for o in s.objects if o.type=='MESH']
    cnt=collections.Counter
    meta={'scene':s.name,'scenes':list(bpy.data.scenes.keys()),'objects':dict(cnt(o.type for o in s.objects)),'meshes':len(bpy.data.meshes),'collections':[(c.name,len(c.objects)) for c in bpy.data.collections],'unit':[s.unit_settings.system,s.unit_settings.scale_length],'materials':list(bpy.data.materials.keys()),'images':[(im.name,im.filepath, bool(im.packed_file),Path(bpy.path.abspath(im.filepath)).is_file()) for im in bpy.data.images],'engine':s.render.engine}
    print({k:(v[:4],len(v)) if isinstance(v,list) else v for k,v in meta.items()},flush=True)
    rows=[]
    for o in obs:
        m=o.data
        p=np.array([o.matrix_world @ Vector(c) for c in o.bound_box])
        rows.append(dict(name=o.name,mesh=m.name,v=len(m.vertices),e=len(m.edges),f=len(m.polygons),loops=len(m.loops),lo=p.min(0).tolist(),hi=p.max(0).tolist(),matrix=[list(r) for r in o.matrix_world],mods=len(o.modifiers),mat=len(m.materials),uv=len(m.uv_layers),hide=[o.hide_viewport,o.hide_render,o.hide_get()]))
    if rows:
        print('sum', [sum(r[k] for r in rows) for k in ['v','e','f','loops']],'bounds',np.min([r['lo'] for r in rows],0),np.max([r['hi'] for r in rows],0),flush=True)
        print(sorted(rows,key=lambda r:-r['f'])[:2],flush=True)
    meta['rows']=rows
    (base/f'Evidence/{i}_scene.json').write_text(json.dumps(meta,ensure_ascii=False,indent=1),encoding='utf8')
    if i:shots(s,obs,i)
if __name__=='__main__':
    for i in range(4): info(i)
