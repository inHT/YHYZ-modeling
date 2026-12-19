"""从已写盘工程核对单区、邻区指纹、评估网格、支承、标高和默认相机。"""
import bpy,bmesh,hashlib,csv,numpy as np,json,sys,collections
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V03'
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
other={o.name:signature(o) for o in s.objects if not o.name.startswith(('T01_','Z01_'))}
if tag=='baseline':
 (e/'baseline.json').write_text(json.dumps(other,ensure_ascii=False,indent=1),'utf8')
 print(len(other))
else:
 data=source()
 data['图层']={layer.name:len([o for o in layer.objects if o.type=='MESH']) for layer in s.view_layers}
 print(data['图层'])
 dg=bpy.context.evaluated_depsgraph_get()
 data.update(file=file.name,sha=sha(file),version=bpy.app.version_string)
 data['missing']=[o.name for o in bpy.data.images if o.source=='FILE' and not o.packed_file and not Path(bpy.path.abspath(o.filepath)).exists()]
 assert not data['missing'] and not bpy.data.libraries
 c=bpy.data.collections['00_REFERENCE · 原始参照']
 assert c.hide_render and bpy.context.view_layer.layer_collection.children[c.name].hide_viewport
 baseline=json.loads((p/'Evidence/baseline.json').read_text('utf8'))
 before=json.loads((e/'before.json').read_text('utf8'))
 diff=json.loads((e/'delta.json').read_text('utf8'))
 persisted={k:v for k,v in before['objects01'].items() if k not in diff['remove'] and k not in diff['move'] and k.startswith('T01_')}
 data['preserved']=len(persisted)
 data['unexpected']=[k for k,v in persisted.items() if k not in s.objects or signature(s.objects[k])!=v]
 print('本区保留',len(persisted),'异常变动',data['unexpected'][:5])
 data['outside']=len(other)
 data['changed']=[k for k in set(baseline)|set(other) if baseline.get(k)!=other.get(k)]
 print('异区差异',len(data['changed']),data['changed'][:5])
 items=sorted([o for o in s.objects if o.type=='MESH' and o.get('区域')=='T01'],key=lambda ob:ob.name)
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
 stats['连通实体']=len(solids);stats['新相机']=sum(o.name.startswith('Z01_') for o in s.objects)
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
 horizontal=[];glazing=[];heads=[]
 def through(note,pt,vec,dist,expected=''):
    hit,pos,_,_,obj,_=s.ray_cast(dg,Vector(pt),Vector(vec),distance=dist)
    horizontal.append([note,pt,vec,dist,obj.name if hit else '',expected])
 def glass(note,pt,vec,expected,distance):
    hit,pos,_,_,obj,_=s.ray_cast(dg,Vector(pt),Vector(vec),distance=2.)
    obs=round((pos-Vector(pt)).length,5) if hit else -1
    row=[note,pt,expected,obj.name if hit else '',distance,obs]
    glazing.append(row)
    if not hit or expected not in obj.name or abs(obs-distance)>.0003:bad.append(row)
 # 核对每层门框在世界坐标中的轴线、宽度、侧墙中点、立管及其所有附属物。
 portals=[]
 for i in range(1,6):
    start=f'T01_F{i:02d}_'
    obs=[o for o in items if o.name.startswith(start)]
    frames=sorted([o for o in obs if o.name.endswith(('上行门框','下行门框','居中门框'))],key=lambda o:o.location.x)
    def axis(o):
        xs=[(o.matrix_world@Vector(pt)).x for pt in o.bound_box]
        return [round(.5*(min(xs)+max(xs)),5),round(max(xs)-min(xs),5)]
    pairs=[axis(o) for o in frames]
    assert pairs==([[-45.93,1.80],[-43.95,1.80]] if i==1 else [[-44.94,1.80]]),pairs
    center=axis(s.objects[start+'梯间侧墙'])[0]
    assert abs(sum(v[0] for v in pairs)/len(pairs)-center)<.00001
    assert not [o.name for o in obs if '立管' in o.name or any(k in o.name for k in ('梯口抱箍','管卡支架','支架连接'))]
    leaves=[o for o in obs if o.name.endswith(('上行门门扇','下行门门扇','居中门门扇'))]
    assert sum(o['实体'] for o in leaves)==2*len(frames)
    portals.append([i,center,pairs,len(leaves)])
 assert not any(k in s.objects for k in diff['pipes'])
 data['门组']=portals;data['已移除管件']=len(diff['pipes'])
 # 专测北上南返、贴窗及全高围护。射线与实际物体名称同时核对。
 west=[]
 def check(x,y,z,vec,dist,note,need='',amount=None):
    hit,pos,_,_,ob,_=s.ray_cast(dg,Vector((x,y,z)),Vector(vec),distance=dist)
    measured=round((pos-Vector((x,y,z))).length,5) if hit else None
    name=ob.name if hit else ''
    rec=[note,x,y,z,vec,need,name,amount,measured]
    west.append(rec)
    if (need and need not in name) or (not need and hit) or (amount!=None and (not hit or abs(measured-amount)>.00015)):bad.append(rec)
 for i,z in enumerate([.45,4.35,8.25,12.15,16.05],1):
    for y in (-18.2,-17.05,-19.46):
        for x in (13.02,13.27):test('东廊',x,y,z+.6,z)
        for h in (.18,2.30):through('东廊'+str(i),(12.0,y,z+h),(1,0,0),2.4)
    for x in (-43.21,-40.88,-38.57):
        for y in (-21.26,-21.09):test('接南折',x,y,z+.6,z)
        for h in (.18,2.30):through('接南折'+str(i),(x,-22.4,z+h),(0,1,0),3.5)
    for h in (.18,2.30):
        for y in (-18.75,-17.1,-19.61):
            through('通廊'+str(i),(-51.35,y,z+h),(1,0,0),64.33)
    if i<=3:
        for x in (-49.82,-49.1,-48.06):
            for y in (-6.66,-6.55,-6.47):test('接西廊',x,y,z+.68,z)
            for h in (.18,2.30):through('接西廊'+str(i),(x,-7.79,z+h),(0,1,0),2.44)
    if i>1:test('西挑台',-52.64,-18.87,z+.63,z)
    test('外廊栏板',-10,-20.24,z+1.65,z+1.3)
    for j in range(5):
        cx=-35.405+j*10.95
        for x in (cx-2.19,cx+2.19):
            glass('窗框',(x,-6.55,z+2.22),(0,-1,0),'框梃',.52)
            glass('内片',(x+.32,-6.55,z+2.22),(0,-1,0),'玻璃',.56)
        glass('廊窗',(cx-.32,-16.25,z+2.1),(0,1,0),'玻璃',.36)
        for x in [cx-3.65,cx+3.65]:glass('门扇',(x,-16.25,z+1.59),(0,1,0),'门扇',.253)
        test('室内',cx,-10,z+.62,z)
    if i<5:
        for j in range(12):
            for x,y,offset in [(-45.93,-12.95+.30*(j+.5),0),(-43.95,-9.35-.30*(j+.5),1.95)]:
                tread=z+offset+(j+1)*.15
                test('踏面',x,y,tread+.49,tread)
                target='北上梯段' if offset==0 else '南返梯段'
                for dx in (-.67,0,.67):
                    check(x+dx,y,tread+.6,(0,0,-1),1,target,target,.6)
                    check(x+dx,y,tread+.006,(0,0,1),2.30,'梯段净空')
                for dx in [-1,1]:
                    # 侧墙与楼板边轮流构成同一包络。由墙内侧 6 mm 处发射，越过相框。
                    inner=(dx>0)==(offset==0)
                    layer=tread+1.59-z
                    targetWall='梯间中墙' if inner else ('楼板' if 3.67<layer<3.90 else '梯间侧墙')
                    check(x+.894*dx,y,tread+1.59,(dx,0,0),.15,'实墙围合',targetWall,.006)
                hit,pt,_,_,ob,_=s.ray_cast(dg,Vector((x,y,tread+.002)),Vector((0,0,1)),distance=10.)
                clearance=round(pt.z-tread,4) if hit else None
                heads.append([i,x,y,tread,clearance,ob.name if hit else ''])
                if clearance is not None and clearance<2.30:bad.append(heads[-1])
        test('半层休息',-45.93,-8.27,z+2.36,z+1.95)
        for x in [-46.62,-45.93,-44.94,-43.95,-43.22]:
            for y in [-9.34,-8.22,-7.2505]:
                check(x,y,z+2.38,(0,0,-1),1,'贴窗平台','贴窗半层平台',.43)
            check(x,-7.54,z+2.37,(0,1,0),.6,'平台贴墙','西梯北窗墙',.29)
        check(-45.74,-8.55,z+3.18,(0,1,0),2,'北窗实玻璃','半层窗玻璃',1.432)
        for d in [.18,1.55,2.28]:
            check(-46.68,-8.22,z+1.95+d,(1,0,0),3.48,'平台折返')
    # 首层左组开启，二至五层从正中进入。检查门外、转向、廊墙平接及踢脚线。
    x=-45.93 if i==1 else -44.94
    for dx in [-.63,0,.63]:
        for h in [.06,1.45,2.16]:
            check(x+dx,-17.52,z+h,(0,1,0),4.5,'门口通行')
    if i==1:
        for dx in (-.37,.37):
            check(-43.95+dx,-17.37,z+1.3,(0,1,0),1.70,'首层合拢门扇','门扇')
    else:
        for xx in (-46.48,-43.48):
            for h in [.35,1.55,2.12]:
                check(xx,-17.50,z+h,(0,1,0),2.5,'原门侧填实','梯厅廊墙',1.45)
    for xx in [-42.83,-42.75,-42.59,-42.34,-42.10,-41.84,-41.57,-41.25,-41.01,-40.881,-40.879,-40.56]:
        for h in [.018,.12,.16,.37,1.48,2.33,2.91,3.28]:
            foot=h<.15
            check(xx,-17.38,z+h,(0,1,0),1.8,'踢脚对齐' if foot else '凹槽封平',('梯厅踢脚' if foot else '梯厅廊墙') if xx<-40.88 else ('廊侧踢脚' if foot else '外廊内墙'),1.305 if foot else 1.33)
    for h in [.18,1.59,2.22]:
        check(-46.66,-14.48,z+h,(1,0,0),3.47,'层厅横移')
        check(-47.58,-16.99,z+h,(1,0,0),8.92,'门外长廊')
    for x in [-49.82,-49.10,-48.06]:
        for h in [.18,1.59,2.30]:
            check(x,-18,z+h,(0,1,0),10.49,'西侧纵廊')
    for x in [-45.93,-44.94,-43.95]:
        check(x,-13.02,z+.45,(0,0,-1),1,'楼层接板','楼板',.45)
    for x in [-49.0,-47.35]:
        check(x,-11.63,z+.45,(0,0,-1),1,'旧洞填实','楼板',.45)
 data['west']=west
 print('专项射线',len(west),'异常',len(bad),bad[:2])
 for sign in (-1,1):
    for off,z in [(-.82,0),(-.45,.15),(-.15,.30),(.16,.45)]:
        test('西阶',-51.83+off,-18.87+sign*.83,1,z)
        test('南阶',-16.637+sign*1.24,-21.17+off,1,z)
 for x in (-18.66,-16.637,-14.62):
    through('南门开口',(x,-22.57,1.22),(0,1,0),4.1)
 for y in (-19.55,-18.72,-17.8):through('西门开口',(-53.5,y,1.22),(1,0,0),4.1)
 for x in [-51.58,-36,-10,12.87]:
    for y in [-21.99,-14,-5.78]:
        test('屋盖',x,y,23,round(20.33+1.62*(-5.71-y)/16.32,6))
 data.update(glazing=glazing,headroom=heads,checks=len(tests)+len(glazing)+len(horizontal)+len(heads))
 print('检查总数',data['checks'],'净高最小值',min(r[4] for r in heads))
 data.update(tests=tests,verticalIssues=bad,passage=horizontal,obstructions=[q for q in horizontal if q[-2]!=q[-1]])
 print('射线',len(tests),len(horizontal),len(bad),data['obstructions'][:3])
 print('区域范围',data['range'])
 s.render.filepath=str(e/(tag+'_reopen.png'))
 bpy.ops.render.render(write_still=True)
 data['image']=sha(Path(s.render.filepath))
 (e/(tag+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=1,default=float),'utf8')
