"""从已写盘工程核对单区、邻区指纹、评估网格、支承、标高和默认相机。"""
import bpy,bmesh,hashlib,csv,numpy as np,json,sys,collections
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
root=p.parents[1]
sys.path.insert(0,str(root/'03_Main_Structure/Scripts'))
from check_source import source,sha
name,tag=sys.argv[sys.argv.index('--')+1:]
file=root/'真实校园建筑项目.blend' if name=='root' else p/(name+'.blend')
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
def signature(o):
 h=hashlib.sha256()
 h.update(str((o.data.name if o.data else None,o.type,tuple(o.color),o.hide_render,o.hide_get(),[x.name for x in o.users_collection],[(m.name,m.type,getattr(m,'width',None)) for m in o.modifiers])).encode())
 h.update(np.array(o.matrix_world).tobytes())
 if o.type=='MESH':
    m=o.data
    for seq,k,n,d in [(m.vertices,'co',3,np.float32),(m.loops,'vertex_index',1,np.int32),(m.polygons,'loop_start',1,np.int32),(m.polygons,'use_smooth',1,np.bool_)]:
        v=np.empty(len(seq)*n,dtype=d);seq.foreach_get(k,v);h.update(v)
    h.update(str([mat.name for mat in m.materials]).encode())
 return h.hexdigest()
other={o.name:signature(o) for o in s.objects if not o.name.startswith(('T06_','Z06_'))}
if tag=='baseline':
 (e/'baseline.json').write_text(json.dumps(other,ensure_ascii=False,indent=1),'utf8')
 print(len(other))
else:
 data=source();dg=bpy.context.evaluated_depsgraph_get()
 data.update(file=file.name,sha=sha(file),version=bpy.app.version_string)
 data['missing']=[o.name for o in bpy.data.images if o.source=='FILE' and not o.packed_file and not Path(bpy.path.abspath(o.filepath)).exists()]
 assert not data['missing'] and not bpy.data.libraries
 c=bpy.data.collections['00_REFERENCE · 原始参照']
 assert c.hide_render and bpy.context.view_layer.layer_collection.children[c.name].hide_viewport
 baseline=json.loads((e/'baseline.json').read_text('utf8'))
 data['outside']=len(other)
 data['changed']=[k for k in set(baseline)|set(other) if baseline.get(k)!=other.get(k)]
 print('异区差异',len(data['changed']),data['changed'][:5])
 items=sorted([o for o in s.objects if o.type=='MESH' and o.get('区域')=='T06'],key=lambda ob:ob.name)
 stats=collections.Counter();faults=[];rows=[];solids=[]
 for o in items:
    assert o.visible_get() and not o.hide_render and np.allclose(o.scale,(1,1,1))
    obj=o.evaluated_get(dg);me=obj.to_mesh()
    bm=bmesh.new();bm.from_mesh(me);bm.faces.index_update()
    count=[sum(not ed.is_manifold or not ed.is_contiguous for ed in bm.edges),sum(not v.link_edges for v in bm.verts),sum(f.calc_area()<1.e-10 for f in bm.faces)]
    if any(count):faults.append([o.name,*count])
    for key,n in zip(['开边或绕序','孤点','退化面'],count):stats[key]+=n
    stats['评估面']+=len(me.polygons);stats['基础面']+=len(o.data.polygons)
    stats['修改器']+=len(o.modifiers);stats['复用03']+=o['版本']=='03.1'
    stats['共享对象']+=o.data.users>1
    vs=np.array([o.matrix_world@v.co for v in bm.verts])
    assert np.isfinite(vs).all() and bm.calc_volume(signed=True)>0
    # 将每件连通封闭体单独建树，按实际修改器输出检查接触。
    num=0
    for first in bm.faces:
        if first.tag:continue
        num+=1;first.tag=True;stack=[first];ids={};pts=[];ff=[]
        while stack:
            fc=stack.pop();poly=[]
            for v in fc.verts:
                if v.index not in ids:
                    ids[v.index]=len(pts);pts.append(vs[v.index])
                poly.append(ids[v.index])
            ff.append(poly)
            for ed in fc.edges:
                for near in ed.link_faces:
                    if not near.tag:near.tag=True;stack.append(near)
        pts=np.array(pts)
        solids.append((o.name,pts.min(0),pts.max(0),pts,BVHTree.FromPolygons(pts,ff,epsilon=.0001)))
    rows.append([o.name,o.users_collection[0].name,o['版本'],o.data.name,o.data.users,o['组别'],num,len(o.data.polygons),len(bm.faces),*[round(float(x),6) for x in np.r_[vs.min(0),vs.max(0)]]])
    bm.free();obj.to_mesh_clear()
 with (e/(tag+'.csv')).open('w',encoding='utf-8-sig',newline='') as fp:
    w=csv.writer(fp);w.writerow('对象 集合 版本 网格 用户数 临时色 实体 基础面 评估面 西 南 底 东 北 顶'.split());w.writerows(rows)
 stats['网格']=len(set(o.data.name for o in items));stats['对象']=len(items)
 stats['连通实体']=len(solids);stats['新相机']=sum(o.name.startswith('Z06_') for o in s.objects)
 print('评估',stats,'问题',faults[:8])
 low=np.array([i[1] for i in solids]);high=np.array([i[2] for i in solids])
 data['range']=[np.round(low.min(0),5).tolist(),np.round(high.max(0),5).tolist()]
 data['counts']=dict(stats);data['topology']=faults
 def support():
    # 从接地构件向上扩展，包围框仅用于粗筛，再检验三角面接触或最近点。
    tol=.00025
    known=set(np.where(low[:,2]<tol)[0].tolist())
    queue=list(known);todo=np.ones(len(solids),dtype=bool);todo[queue]=False
    while queue:
        i=queue.pop()
        a=solids[i]
        candidates=np.where(todo & np.all(high>=low[i]-tol,axis=1)&np.all(low<=high[i]+tol,axis=1))[0]
        for j in candidates:
            bb=solids[j]
            near=lambda u,v:any(v[4].find_nearest(co,tol)[0] is not None for co in u[3])
            if near(bb,a) or near(a,bb) or a[4].overlap(bb[4]):
                todo[j]=False;queue.append(j)
    return [[solids[j][0],low[j].tolist(),high[j].tolist()] for j in np.where(todo)[0]]
 data['detached']=support()
 print('未接触',len(data['detached']),collections.Counter(k[0] for k in data['detached']).most_common(12))
 tests=[];bad=[]
 def test(n,x,y,start,want,d=-1):
    hit,pos,_,_,obj,_=s.ray_cast(dg,Vector((x,y,start)),Vector((0,0,d)),distance=60)
    height=round(pos.z,5) if hit else None
    row=[n,round(x,5),round(y,5),round(start,4),d,want,height,obj.name if hit else '']
    tests.append(row)
    if not (height==want or (height is not None and want is not None and abs(height-want)<.0006)):bad.append(row)
 X=-37.96;Y=44.895;F=-57.67;M=44.53
 for j,z in enumerate([.45,4.35,8.25]):
    for k,y in enumerate([-6.57,17.52,32.12,55.48,70.08,94.9]):
        dy=.02 if k%2==0 else -.02
        for y1 in [y-.08,y+dy,y+.08]:
            test('接口%d·%d'%(k+1,j+1),-49.0,y1,z+.8,z)
    for y in [4.3,44.53,82.4]:test('贯通层',-49,y,z+1,z)
    test('环栏',X-5.188,Y,z+1.55,z+1.3)
    for y in [5,80]:
        if j:test('西栏',-50.92,y,z+1.6,z+1.3)
 for sign in [-1,1]:
    for d in [.01,1.35,3.375,5.4,6.74]:
        test('坡面',F-8.85+d,M+sign*9.02,1,d/15)
    for dx in (-2,-.1):test('转向',F+dx,M+sign*9.02,1.5,.45)
 for x,y,sg in [(F-2.1,M,1),(-29.2,44,-1),(X,5.475,-1),(X,82.49,-1)]:
    for dx,z in [(-.68,0),(-.45,.15),(-.15,.3),(.12,.45)]:test('三级踏步',x+sg*dx,y,1,z)
 test('大弧内顶',F+.4,M,1,4.65,1);test('横额',F+.53,M,5.34,6.3,1)
 test('下沉庭心',X,Y,1,.115);test('天窗主梁',X,Y,1,12.46,1)
 test('顶脊',X,Y,14,12.95);test('玻璃',X+1.8,Y+.3,14,12.898)
 for y in [5,44,80]:test('露天院',-10,y,.1,None,1)
 # 门厅双向通视与过廊净空，由实际场景的射线读回。
 horizontal=[]
 for j,z in enumerate([.45,4.35,8.25]):
    for k,y in enumerate([-6.57,17.52,32.12,55.48,70.08,94.9]):
        for x in [-49.82,-49.1,-48.06]:
            for dz in [.18,2.25]:
                ok,point,_,_,ob,_=s.ray_cast(dg,Vector((x,y-1.22,z+dz)),Vector((0,1,0)),distance=2.44)
                horizontal.append([x,y,z+dz,ob.name if ok else ''])
 for direction,beg,dist in [(1,-70,44),(-1,-26,44)]:
    ok,point,_,_,ob,_=s.ray_cast(dg,Vector((beg,M,2.05)),Vector((direction,0,0)),distance=dist)
    horizontal.append([beg,M,2.05,ob.name if ok else ''])
 data.update(tests=tests,verticalIssues=bad,passage=horizontal,obstructions=[q for q in horizontal if q[-1]])
 print('射线',len(tests),len(horizontal),bad[:6],data['obstructions'][:10])
 print('区域范围',data['range'])
 s.render.filepath=str(e/(tag+'_reopen.png'))
 bpy.ops.render.render(write_still=True)
 data['image']=sha(Path(s.render.filepath))
 (e/(tag+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=1,default=float),'utf8')
