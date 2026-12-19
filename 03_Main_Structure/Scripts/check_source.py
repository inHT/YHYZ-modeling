"""检查已打开文件中的参照完整性，提取实际世界范围。"""
import bpy,hashlib,json,numpy as np
from pathlib import Path
p=Path(__file__).resolve().parents[1]
root=p.parent
e=p/'Evidence'
seed=p/'Backup/02_真实校园建筑项目.blend'
main=root/'真实校园建筑项目.blend'
def sha(path):return hashlib.file_digest(path.open('rb'),'sha256').hexdigest()
def source():
    s=bpy.context.scene
    obs=sorted(bpy.data.collections['Linker Renderable Bake'].objects,key=lambda o:o.name)
    h=hashlib.sha256()
    bounds=[]
    for o in obs:
        m=o.data
        h.update(o.name.encode())
        h.update(np.array(o.matrix_world).tobytes())
        for seq,k,n,d in [(m.vertices,'co',3,np.float32),(m.loops,'vertex_index',1,np.int32),(m.polygons,'loop_start',1,np.int32)]:
            v=np.empty(len(seq)*n,dtype=d)
            seq.foreach_get(k,v)
            h.update(v)
        assert '调查识别色' in m.color_attributes
        bounds.extend(np.array(o.bound_box)+np.array(o.location))
    assert h.hexdigest()==json.loads((root/'02_Architecture_Bible/Evidence/inspection.json').read_text('utf8'))['A']['geometry']
    i,=[o for o in s.objects if o.instance_collection==obs[0].users_collection[0]]
    assert np.allclose(i.scale,(.73,.73,.65)) and np.allclose(i.location,(0,0,27.3))
    assert s.unit_settings.system=='METRIC' and s.unit_settings.scale_length==1
    return dict(scene=s.name,objects=len(s.objects),cam=s.camera.name,collections={c.name:len(c.objects) for c in s.collection.children},blocks=len(obs),faces=sum(len(o.data.polygons) for o in obs),geometry=h.hexdigest(),boundsBU=[np.min(bounds,0).tolist(),np.max(bounds,0).tolist()],scale=list(i.scale),offset=list(i.location))
if __name__=='__main__':
    assert sha(main)==sha(seed)=='b2374994eac84dce30c039df937e224dc0d56d74c737b0a63724afa5ec0f0ef4'
    bpy.ops.wm.open_mainfile(filepath=str(main),use_scripts=False)
    r=source()
    assert r['objects']==74
    for f in json.loads((root/'01_Building_Analysis/Evidence/originals.json').read_text('utf8'))[1:]:
        assert sha(Path(f['Path']))==f['Hash'].lower()
    r['原件哈希匹配']=3
    print(r)
    (e/'before.json').write_text(json.dumps(r,ensure_ascii=False,indent=2),'utf8')
    bpy.ops.wm.save_as_mainfile(filepath=str(p/'Working.blend'),compress=True,relative_remap=False)
