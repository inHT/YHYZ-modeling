"""从已写盘工程核对单区、邻区指纹、评估网格、支承、标高和默认相机。"""
import bpy,bmesh,hashlib,csv,numpy as np,json,sys,collections
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
root=p.parents[1]
sys.path.insert(0,str(root/'03_Main_Structure/Scripts'))
from check_source import source,sha

def signature(o):
 h=hashlib.sha256()
 h.update(str((o.data.name if o.data else None,o.type,tuple(o.color),o.hide_render,o.hide_get(),membership[o.name],[(m.name,m.type,getattr(m,'width',None)) for m in o.modifiers])).encode())
 h.update(np.array(o.matrix_world).tobytes())
 if o.type=='MESH':
    m=o.data
    for seq,k,n,d in [(m.vertices,'co',3,np.float32),(m.loops,'vertex_index',1,np.int32),(m.polygons,'loop_start',1,np.int32),(m.polygons,'use_smooth',1,np.bool_)]:
        v=np.empty(len(seq)*n,dtype=d);seq.foreach_get(k,v);h.update(v)
    h.update(str([mat.name for mat in m.materials]).encode())
 return h.hexdigest()


Z,name,tag=sys.argv[sys.argv.index('--')+1:]
prefix='ZS'+Z[-1]+'_'
zones=['S01','S02','S03']
work=p.parent/Z
before=json.loads((e/'before.json').read_text('utf8'))
e=work/'Evidence'
parts=json.loads((e/'parts.json').read_text('utf8'))
file=root/'真实校园建筑项目.blend' if name=='root' else work/(name+'.blend')
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
# 先构建反向集合索引。多重链接遵循 Blender 自身的顺序。
membership=collections.defaultdict(list)
for col in bpy.data.collections:
    for ob in col.objects:membership[ob.name].append(col.name)
for ob in s.objects:
    if len(membership[ob.name])!=1:membership[ob.name]=[c.name for c in ob.users_collection]
assert sha(e/'parts.json')==json.loads((e/(file.stem+'.json')).read_text('utf8'))['清单']
other={o.name:signature(o) for o in s.objects if o.get('区域') not in zones and not o.name.startswith(('ZS1_','ZS2_','ZS3_'))}
if True:
 data=source()
 data['图层']={layer.name:len([o for o in layer.objects if o.type=='MESH']) for layer in s.view_layers}
 print(data['图层'],flush=True)
 dg=bpy.context.evaluated_depsgraph_get()
 data.update(file=file.name,sha=sha(file),version=bpy.app.version_string)
 data['missing']=[o.name for o in bpy.data.images if o.source=='FILE' and not o.packed_file and not Path(bpy.path.abspath(o.filepath)).exists()]
 assert not data['missing'] and not bpy.data.libraries
 c=bpy.data.collections['00_REFERENCE · 原始参照']
 assert c.hide_render and bpy.context.view_layer.layer_collection.children[c.name].hide_viewport
 data['outside']=len(other)
 for layer in s.view_layers:
    if layer.name in before['层'] and layer.name!='ViewLayer':
        assert sorted(o.name for o in layer.objects if o.type=='MESH')==before['层'][layer.name],layer.name
 data['跨区']={}
 for q in zones:
    actual={o.name:signature(o) for o in s.objects if o.get('区域')==q or o.name.startswith('ZS'+q[-1]+'_')}
    if q==Z:
        data['本区指纹']=actual
    else:
        expect=json.loads((p.parent/q/'Evidence/verified.json').read_text('utf8'))['本区指纹'] if q<Z else {k:v for k,v in before['old'].items() if k.startswith(q+'_')}
        assert actual==expect,[(k,actual.get(k),expect.get(k)) for k in actual.keys()|expect.keys() if actual.get(k)!=expect.get(k)][:3]
        data['跨区'][q]=len(actual)
 bl=before['outside']
 data['changed']=sorted(k for k in set(bl)|set(other) if bl.get(k)!=other.get(k))
 for k in parts['keep']:assert signature(s.objects[k])==before['old'][k]
 items=sorted([o for o in s.objects if o.type=='MESH' and o.get('区域')==Z],key=lambda ob:ob.name)
 assert set(o.name for o in items)==set(parts['keep'])|{t[0]+'_'+t[1]+'_'+t[3] for t in parts['parts']}
 assert data['图层'][Z+' · 单区检查']==len(items)
 assert all(data[k]==before[k] for k in ['geometry','blocks','boundsBU','scale','offset','faces'])

 assert not data['changed'],data['changed'][:8]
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
 assert data['range'][1][2]<=23.113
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
    # 交叉条板共面承托时，两者角点不一定落入对方表面，须在交集内部检查相对法线和实际距离。
    def touch(a,b):
        lower=np.maximum(a[1],b[1]);upper=np.minimum(a[2],b[2])
        if np.any(lower>upper+tol):return False
        co=Vector((lower+upper)*.5)
        u,na,_,_=a[4].find_nearest(co,tol)
        v,nb,_,_=b[4].find_nearest(co,tol)
        return u is not None and v is not None and (u-v).length<tol and na.dot(nb)<-.998
    while queue:
        i=queue.pop()
        a=solids[i]
        sub=np.fromiter({v for cell in bins(i) for v in cells[cell] if todo[v]},dtype=int)
        candidates=sub[np.all(high[sub]>=low[i]-tol,axis=1)&np.all(low[sub]<=high[i]+tol,axis=1)]
        for j in candidates:
            bb=solids[j]
            near=lambda u,v:any(v[4].find_nearest(co,tol)[0] is not None for co in u[3])
            if touch(a,bb) or near(bb,a) or near(a,bb) or a[4].overlap(bb[4]):
                todo[j]=False;queue.append(j)
    return [[solids[j][0],low[j].tolist(),high[j].tolist()] for j in np.where(todo)[0]]
 data['detached']=support()
 print('未接触',len(data['detached']),collections.Counter(k[0] for k in data['detached']).most_common(12))
 data['非正体积']=nonpositive
 data['不变对象']=parts['keep']
 def save():(e/(tag+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=1),'utf8')
 save()
 if not tag.startswith('probe'):
    exec((p/'Scripts/raytest.py').read_text('utf-8-sig'))
    save()
    if tag.startswith('trial'):sys.exit(0)
    s.render.filepath=str(e/(tag+'_reopen.png'))
    bpy.ops.render.render(write_still=True)
    assert not any(data[k] for k in ['missing','changed','非正体积','topology','detached','errors'])
