"""在独立进程内重开候选副本或根工程，校验场景并实际渲染。"""
import bpy,hashlib,json,numpy as np
from pathlib import Path
p=Path(__file__).resolve().parents[1]
root=p.parent
f=p/'Design_Reference.blend'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
main=root/'真实校园建筑项目.blend'
onroot=sha(f)==sha(main)
file=main if onroot else f
bpy.ops.wm.open_mainfile(filepath=str(file),load_ui=True,use_scripts=False)
s=bpy.context.scene
ref=bpy.data.collections['Linker Renderable Bake']
obs=sorted(ref.objects,key=lambda o:o.name)
h=hashlib.sha256()
for o in obs:
    m=o.data
    h.update(o.name.encode())
    h.update(np.array(o.matrix_world).tobytes())
    for coll,prop,sz,typ in [(m.vertices,'co',3,np.float32),(m.loops,'vertex_index',1,np.int32),(m.polygons,'loop_start',1,np.int32)]:
        buf=np.empty(len(coll)*sz,dtype=typ)
        coll.foreach_get(prop,buf)
        h.update(buf)
    assert '调查识别色' in m.color_attributes
assert h.hexdigest()==json.loads((p/'Evidence/inspection.json').read_text('utf8'))['A']['geometry']
assert all(s.objects[k].hide_render and s.objects[k].hide_get() for k in ['Camera','Light','Cube'])
indices=bpy.data.collections['02B · 32 区索引'].objects
levels=bpy.data.collections['02C · 设计标高与接口'].objects
assert len(indices)==32 and len(levels)==37,(len(indices),len(levels))
assert len(bpy.data.libraries)==0
for o in indices:
    assert abs(o.location.x-o['索引X_BU']*.73)<.0001 and abs(o.location.y-o['索引Y_BU']*.73)<.0001
for o in levels:assert abs(o.location.z-o['控制标高_m'])<.0001
for n in ('Architecture_Bible','Building_Design_Table','Material_Library_Plan','Modeling_Execution_Plan'):
    assert bpy.data.texts['02_'+n+'.md'].as_string().strip()==(p/(n+'.md')).read_text('utf8').strip()
missing=[i.name for i in bpy.data.images if i.source=='FILE' and not i.packed_file and not Path(bpy.path.abspath(i.filepath)).is_file()]
assert not missing,missing
ins=[o for o in s.objects if o.instance_collection==ref]
assert len(ins)==1 and not any(o in s.objects[:] for o in obs)
assert np.allclose(ins[0].scale,(.73,.73,.65)) and abs(ins[0].location.z-42*.65)<1e-5
out=p/('Preview/06_比例参照.png' if onroot else 'Evidence/副本试渲.png')
s.render.filepath=str(out)
bpy.ops.render.render(write_still=True)
res=dict(file=file.name,version=bpy.app.version_string,sha256=sha(file),scene=s.name,objects=len(s.objects),ref_instances=len(ins),geometry=h.hexdigest(),blocks=len(obs),faces=sum(len(o.data.polygons) for o in obs),zones=len(indices),controls=len(levels),docs=4,missing=missing,external_libs=len(bpy.data.libraries),camera=s.camera.name,render=out.name,render_sha256=sha(out))
print(res)
(p/'Evidence'/('root.json' if onroot else 'candidate.json')).write_text(json.dumps(res,ensure_ascii=False,indent=2),'utf8')
