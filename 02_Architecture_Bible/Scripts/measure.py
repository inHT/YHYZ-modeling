"""只读核对根工程、主参考、调查工程和按方块版，取样均在世界空间。"""
import bpy, numpy as np, json, hashlib, csv
from pathlib import Path
p=Path(__file__).resolve().parents[1]
root=p.parent
e=p/'Evidence'
a=root/'01_Building_Analysis'
files=json.loads((a/'Evidence/originals.json').read_text('utf8'))
result={}
def openfile(f,tag):
    bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    result[tag]=dict(file=f.name,objects=len(s.objects),units=s.unit_settings.system,unitScale=s.unit_settings.scale_length,camera=s.camera.name if s.camera else None)
    return s
s=openfile(root/files[0]['Path'].split('\\')[-1],'根')
result['根']['items']=[o.name for o in s.objects]
assert set(result['根']['items'])=={'Camera','Cube','Light'}
def digest():
    h=hashlib.sha256()
    obs=sorted(bpy.data.collections['Linker Renderable Bake'].objects,key=lambda o:o.name)
    for o in obs:
        m=o.data
        h.update(o.name.encode())
        h.update(np.array(o.matrix_world).tobytes())
        for coll,prop,sz,typ in [(m.vertices,'co',3,np.float32),(m.loops,'vertex_index',1,np.int32),(m.polygons,'loop_start',1,np.int32)]:
            buf=np.empty(len(coll)*sz,dtype=typ)
            coll.foreach_get(prop,buf)
            h.update(buf)
    return dict(blocks=len(obs),faces=sum(len(o.data.polygons) for o in obs),geometry=h.hexdigest())
openfile(root/Path(files[1]['Path']).name,'A')
result['A'].update(digest())
s=openfile(a/'Campus_Survey.blend','调查')
result['调查'].update(digest())
assert result['调查']['geometry']==result['A']['geometry']
obs=bpy.data.collections['Linker Renderable Bake'].objects
def sample(objs,bytype=False):
    data=[]
    for o in objs:
        if o.type!='MESH' or o.name=='Cube':continue
        m=o.data
        n=len(m.polygons)
        if not n:continue
        mat=np.array(o.matrix_world,dtype=np.float32)
        assert np.allclose(mat[:3,:3],np.eye(3))
        v=np.empty((n,3),np.float32)
        m.polygons.foreach_get('center',v.ravel())
        v+=mat[:3,3]
        w=np.empty_like(v)
        m.polygons.foreach_get('normal',w.ravel())
        ar=np.empty(n,np.float32)
        m.polygons.foreach_get('area',ar)
        x,y,z=v.T
        keep=(x>=-260)&(x<242)&(y>=-250)&(y<370)&(z>=-47)&(ar>.45)
        if bytype:
            typ=o.name.split('.')[0]
            keep&=(((z==-42)&(x>65)&(w[:,2]>.99))|((x>-20)&(x<90)&(y<-60)&(y>-165)&(z<-40)&(typ=='water'))|((z>-42)&(z<=-7)&('glass' in typ or 'lectern' in typ or 'barrel' in typ or 'door' in typ)))
            if keep.any(): data.append(np.column_stack([v[keep],w[keep],ar[keep],np.full(keep.sum(),keys.index(typ),np.float32)]))
        else:
            keep&=(w[:,2]>.99)
            if keep.any():data.append(np.column_stack([v[keep],ar[keep]]))
    return np.vstack(data)
np.save(e/'surface.npy',sample(obs))
s=openfile(root/Path(files[2]['Path']).name,'B')
keys=sorted(set(o.name.split('.')[0] for o in s.objects))
np.save(e/'types.npy',sample(s.objects,True))
(e/'names.json').write_text(json.dumps(keys),'utf8')
(e/'inspection.json').write_text(json.dumps(result,indent=2,ensure_ascii=False),'utf8')
print(result)
