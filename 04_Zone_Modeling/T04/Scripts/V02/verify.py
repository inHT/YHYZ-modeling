"""每次仅装配一翼，按上次已验收的实际工程核对区外网格。"""
from pathlib import Path
import bpy,bmesh,numpy as np,hashlib,json,sys,collections,csv
from mathutils import Vector
from mathutils.bvhtree import BVHTree
base=Path(__file__).resolve().parent
q,*args=sys.argv[sys.argv.index('--')+1:]
assert q in ('T04','T03','T02')
p=base.parents[1];e=p/'Evidence/V02';root=p.parents[1]
assert q=='T04'
label=q+' · 教学'+'零一二三四'[int(q[1:])]+'翼'
prefix='Z'+q[1:]+'_'
parts=json.loads((e/'parts.json').read_text('utf8'))
dy=parts['dy'];assert q==parts['zone']
sys.path.insert(0,str(root/'03_Main_Structure/Scripts'))
from check_source import source,sha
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

delta=json.loads((e/'delta.json').read_text('utf8'))
def full(t):return '_'.join([t[0],t[1],t[3]])
touched=set(delta['remove'])|{full(t) for t in delta['parts']}
def protected(o):return o.name not in touched and not o.name.startswith('Z04_')
name,tag=args
file=root/'真实校园建筑项目.blend' if name=='root' else p/(name+'.blend')
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
other={o.name:signature(o) for o in s.objects if protected(o)}
if True:
 data=source()
 data['图层']={layer.name:len([o for o in layer.objects if o.type=='MESH']) for layer in s.view_layers}
 print(data['图层'])
 dg=bpy.context.evaluated_depsgraph_get()
 data.update(file=file.name,sha=sha(file),version=bpy.app.version_string)
 data['missing']=[o.name for o in bpy.data.images if o.source=='FILE' and not o.packed_file and not Path(bpy.path.abspath(o.filepath)).exists()]
 assert not data['missing'] and not bpy.data.libraries
 c=bpy.data.collections['00_REFERENCE · 原始参照']
 assert c.hide_render and bpy.context.view_layer.layer_collection.children[c.name].hide_viewport
 before=json.loads((e/'before.json').read_text('utf8'))
 baseline=before['outside']
 data['outside']=len(other)
 data['changed']=[k for k in set(baseline)|set(other) if baseline.get(k)!=other.get(k)]
 assert not data['changed'],data['changed'][:4]
 assert {o.name for o in s.objects if o.type=='MESH'}==(set(before['all'])-set(delta['remove']))|{full(t) for t in delta['parts']}
 data['move']=len(delta['move']);data['copies']=len(delta['copy'])
 for k,(name0,x) in before['move'].items():
    o=s.objects[k];assert o.data.name==name0 and (o.location-Vector(x)-Vector(delta['move'][k])).length<.000015,k
 for k,(src,offset) in delta['copy'].items():
    assert s.objects[k].data==s.objects[src].data
 items=sorted([o for o in s.objects if o.type=='MESH' and o.get('区域') in ('T04','T05')],key=lambda ob:ob.name)
 print('保护对象',len(other),'异常',len(data['changed']))
 nonpositive=[];stats=collections.Counter();faults=[];rows=[];solids=[]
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
        local=pts-pts[0]
        volume=0.
        for fc in ff:
            x,y,z=local[fc[0]]
            for j in range(1,len(fc)-1):
                a0,b0,c0=local[fc[j]];a1,b1,c1=local[fc[j+1]]
                volume+=x*(b0*c1-c0*b1)+y*(c0*a1-a0*c1)+z*(a0*b1-b0*a1)
        if volume<=0:nonpositive.append((o.name,num))
        solids.append((o.name,pts.min(0),pts.max(0),pts,BVHTree.FromPolygons(pts,ff,epsilon=.0001)))
    rows.append([o.name,o.users_collection[0].name,o['版本'],o.data.name,o.data.users,o['组别'],num,len(o.data.polygons),len(bm.faces),*[round(float(x),6) for x in np.r_[vs.min(0),vs.max(0)]]])
    bm.free();obj.to_mesh_clear()
 with (e/(tag+'.csv')).open('w',encoding='utf-8-sig',newline='') as fp:
    w=csv.writer(fp);w.writerow('对象 集合 版本 网格 用户数 临时色 实体 基础面 评估面 西 南 底 东 北 顶'.split());w.writerows(rows)
 stats['网格']=len(set(o.data.name for o in items));stats['对象']=len(items)
 stats['连通实体']=len(solids);stats['新相机']=sum(o.name.startswith(prefix) for o in s.objects)
 print('评估',stats,'问题',faults[:8])
 low=np.array([i[1] for i in solids]);high=np.array([i[2] for i in solids])
 data['range']=[np.round(low.min(0),5).tolist(),np.round(high.max(0),5).tolist()]
 data['counts']=dict(stats);data['topology']=faults
 def support():
    # 从接地构件向上扩展，包围框仅用于粗筛，再检验三角面接触或最近点。
    tol=.00025
    known=set(np.where(low[:,2]<tol)[0].tolist())
    queue=list(known);todo=np.ones(len(solids),dtype=bool);todo[queue]=False
    import itertools
    cells=collections.defaultdict(list)
    def bins(i):
        return itertools.product(*(range(int(a),int(b)+1) for a,b in zip(np.floor((low[i]-tol)/1.6),np.floor((high[i]+tol)/1.6))))
    for i in range(len(solids)):
        for q0 in bins(i):cells[q0].append(i)
    while queue:
        i=queue.pop()
        a=solids[i]
        sub=np.fromiter({v for cell in bins(i) for v in cells[cell] if todo[v]},dtype=int)
        candidates=sub[np.all(high[sub]>=low[i]-tol,axis=1)&np.all(low[sub]<=high[i]+tol,axis=1)]
        for j in candidates:
            bb=solids[j]
            near=lambda u,v:any(v[4].find_nearest(co,tol)[0] is not None for co in u[3])
            if near(bb,a) or near(a,bb) or a[4].overlap(bb[4]):
                todo[j]=False;queue.append(j)
    return [[solids[j][0],low[j].tolist(),high[j].tolist()] for j in np.where(todo)[0]]
 data['detached']=support()
 print('未接触',len(data['detached']),collections.Counter(k[0] for k in data['detached']).most_common(12))
 data['非正体积']=nonpositive
 data['共用']=sum(s.objects[k].data==s.objects[v].data for k,v in parts['links'].items())
 assert data['共用']==len(parts['links'])
 assert data['图层']['T04 · 单区检查']+data['图层']['T05 · 单区检查']==len(items)
 assert all(data[k]==before[k] for k in ('blocks','faces','geometry','boundsBU','scale','offset'))
 for obj in ['T01','T06','T05','C04']:
    print(obj,len([o for o in s.view_layers[obj+' · 单区检查'].objects if o.type=='MESH']))
 items=[o for o in items if o.get('区域')=='T04']
 exec((base/'routes.py').read_text('utf-8-sig'))
 print('区域范围',data['range'])
 s.render.filepath=str(e/(tag+'_reopen.png'))
 bpy.ops.render.render(write_still=True)
 data['image']=sha(Path(s.render.filepath))
 (e/(tag+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=1,default=float),'utf8')
