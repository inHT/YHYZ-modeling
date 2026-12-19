"""重开磁盘文件。测量评估网格、关键部位实际交点、共享网格和可见性，重渲轴测。"""
import sys,bpy,bmesh,numpy as np,json,csv,collections,math
from pathlib import Path
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).parent))
from check_source import p,e,root,sha,source,main,seed
arg=sys.argv[-1]
file=main if arg=='root' else p/'Main_Structure.blend'
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
r=source()
r.update(file=file.name,sha256=sha(file),version=bpy.app.version_string)
assert r['geometry']=='70b694baeb46c624dece0f28493c4327c15bddb1d997f2cd58c8002c26464c0d'
assert sha(seed)==sha(root/'02_Architecture_Bible/Design_Reference.blend')
assert s.camera.name=='01_整体等轴测'
assert not bpy.data.libraries
r['missing']=[o.name for o in bpy.data.images if o.source=='FILE' and not o.packed_file and not Path(bpy.path.abspath(o.filepath)).exists()]
assert not r['missing']
base=bpy.data.collections['00_REFERENCE · 原始参照']
assert base.hide_render and bpy.context.view_layer.layer_collection.children[base.name].hide_viewport
items={o.name:o for o in s.objects if o.get('版本')=='03.1'}
rows=list(csv.DictReader((e/'components.csv').open(encoding='utf-8-sig')))
assert set(items)=={k['名称'] for k in rows}
for row in rows:
    o=items[row['名称']]
    assert len(o.data.polygons)==int(row['面']) and o.data.name==row['网格']
    assert o.visible_get() and not o.hide_render and np.allclose(o.scale,(1,1,1))
    assert not o.data.materials
r['counts']=dict(objects=len(items),unique=len({o.data.name for o in items.values()}),solids=sum(int(k['实体数']) for k in rows),faces=sum(len(o.data.polygons) for o in items.values()),modifiers=sum(len(o.modifiers) for o in items.values()),cameras=len([o for o in s.objects if o.type=='CAMERA' and o.name[2]=='_']))
dg=bpy.context.evaluated_depsgraph_get()
check=collections.Counter();zones=collections.defaultdict(list)
stats=[]
for nm,o in items.items():
    o1=o.evaluated_get(dg)
    me=o1.to_mesh()
    bm=bmesh.new();bm.from_mesh(me)
    check['evaluatedFaces']+=len(bm.faces)
    check['openOrInconsistentEdges']+=sum(not x.is_manifold or not x.is_contiguous for x in bm.edges)
    check['looseVertices']+=sum(not v.link_edges for v in bm.verts)
    check['degenerateFaces']+=sum(f.calc_area()<1e-10 for f in bm.faces)
    assert bm.calc_volume(signed=True)>0,nm
    vs=np.array([list(o.matrix_world@v.co) for v in bm.verts])
    assert np.isfinite(vs).all()
    zones[o['区域']].append(vs)
    stats.append([nm,*[round(float(x),5) for x in np.r_[vs.min(0),vs.max(0)]]])
    bm.free();o1.to_mesh_clear()
r['topology']=dict(check)
print(r['counts'],check)
assert check['openOrInconsistentEdges']==0 and check['degenerateFaces']==0 and check['looseVertices']==0
r['envelopes']={}
controls=list(csv.DictReader((root/'02_Architecture_Bible/Evidence/controls.csv').open(encoding='utf-8-sig')))
for row in controls:
    q=row['编号'];a=np.concatenate(zones[q]);z=float(row['控制顶_m'])
    r['envelopes'][q]=[np.round(a.min(0),4).tolist(),np.round(a.max(0),4).tolist()]
    if q not in ['C01','C04','F03','F04']:assert abs(a[:,2].max()-z)<.001,(q,z,a[:,2].max())
with (e/(arg+'_bounds.csv')).open('w',newline='',encoding='utf-8-sig') as out:
    w=csv.writer(out);w.writerow(['名称','西','南','底','东','北','顶']);w.writerows(stats)
sheets={row[0]:row[-1] for row in stats}
r['floors']={}
for q,tag,n,step in [(q,'楼板',5,3.90) for q in ['T01','T02','T03','T04','T05']]+[(q,'南翼楼板',5,3.90) for q in ['S01','S02','S03']]+[(q,'公寓楼板',6,3.6) for q in ['D01','D02','D03','D04','D05']]+[('R01','就餐楼板',3,4.50)]:
    zz=[sheets[f'{q}_F{i+1:02d}_{tag}'] for i in range(n)]
    assert np.allclose(zz,np.arange(n)*step+.45)
    r['floors'][q]=zz
def hit(x,y,z,dir=1):
    ok,pt,normal,idx,obj,mat=s.ray_cast(dg,Vector((x,y,z)),Vector((0,0,dir)),distance=100)
    return [round(pt.z,4),obj.name] if ok else [None,None]
r['rays']={}
def test(n,x,y,z,dir,want):
    pt=hit(x,y,z,dir)
    r['rays'][n]=pt
    assert pt[0]==want or (want!=None and pt[0]!=None and abs(pt[0]-want)<.001),(n,want,pt)
for i,by in enumerate([12,64,118]):
    y=(by-9 if i==1 else by)*.73
    for x in [36,37.1,42.5,47.9,48.3]:
        test('桥面'+str((by,x)),x*.73,y,6.85,-1,5.65)
    for x in [38.1,42.5,46.9]:
        test('桥下'+str((by,x)),x*.73,y,.10,1,4.85)
    for j in range(7):
        test('梯踏'+str((by,j)),37*.73-4.15+.29*(j+.5),y,6.86,-1,4.35+.1625*(j+1))
test('中桥孔',42.5*.73,64*.73,.10,1,None)
test('环廊孔',-52*.73,61.5*.73,.80,1,12.46)
for y in [7,61,113]:test('庭院'+str(y),-10*.73,y*.73,.1,1,None)
test('门额中线',-159*.73,-39*.73,.1,1,7.54)
test('门梁',-159*.73+2.25/2**.5,-39*.73+2.25/2**.5,.1,1,7.20)
for x in [-42.8,-40.88,-38.94]:test('南过车口'+str(x),x,-49*.73,.1,1,4.60)
test('泳池',38.5*.73,-114.5*.73,2,-1,.35)
test('上馆',38.5*.73,-114.5*.73,12,-1,7.60)
test('球场顶梁',38.5*.73,-114.5*.73,9,1,18)
test('下沉厅',-166,44.53,4,-1,-1.2)
test('教学弧顶',-79*.73+.5,61*.73,.8,1,4.65)
test('图书馆弧顶',-159*.73-.5,61*.73,1.8,1,6.15)
for cx,cy in [(-59,151),(16,151),(16,240),(109,210),(109,274),(-15,243)]:
    test('低廊'+str((cx,cy)),cx*.73,cy*.73,2,-1,.45)
s.render.filepath=str(e/(arg+'_reopen.png'))
bpy.ops.render.render(write_still=True)
r['render']=sha(Path(s.render.filepath))
(e/(arg+'.json')).write_text(json.dumps(r,ensure_ascii=False,indent=2),'utf8')
print('校验通过',r['file'],len(r['rays']),r['sha256'])
