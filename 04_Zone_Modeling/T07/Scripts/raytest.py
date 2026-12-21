"""重开后对实际求值场景测量。命中名称和距离全部写盘，保留可重跑坐标。"""
import numpy as np,collections,math
plan=json.loads((e/'layout.json').read_text('utf8'))
errors=[];records=[];soffit=[]
U=(0,0,1);D=(0,0,-1);X=(1,0,0);Y=(0,1,0)
# 从当前 Blender 依赖图按世界坐标建立三角形树，原对象身份逐面保留。
from mathutils.bvhtree import BVHTree
def worldtree(pavement=False):
    vs=[];ts=[];labels=[]
    for ob in s.objects:
        if pavement and not (ob.name.startswith('T07_C') and '铺石带' in ob.name):continue
        if ob.type!='MESH' or not ob.visible_get():continue
        bb=[ob.matrix_world@Vector(co) for co in ob.bound_box]
        if max(pt.x for pt in bb)<-39 or min(pt.x for pt in bb)>14 or min(pt.y for pt in bb)>96 or max(pt.y for pt in bb)<-8:continue
        model=ob.evaluated_get(dg);mesh=model.to_mesh();mesh.calc_loop_triangles()
        x0=len(vs);mat=ob.matrix_world
        vs.extend([tuple(mat@v.co) for v in mesh.vertices]);ts.extend([tuple(x0+i for i in tri.vertices) for tri in mesh.loop_triangles])
        labels.extend([ob.name]*len(mesh.loop_triangles))
        model.to_mesh_clear()
    return BVHTree.FromPolygons(vs,ts,all_triangles=True),labels
cache,labels=worldtree()
def check(note,x,y,z,direction,length,goal='',value=None,tol=.00025):
 start=Vector((x,y,z))
 pt,nrm,idx,dist=cache.ray_cast(start,Vector(direction),length);ok=idx is not None
 dist=round((pt-start).length,6) if ok else None
 name=labels[idx] if ok else ''
 row=[note,round(x,6),round(y,6),round(z,6),list(direction),name,dist,goal,value]
 records.append(row)
 if (goal and goal not in name) or (not goal and ok) or (value is not None and (not ok or abs(value-dist)>tol)):errors.append(row)
 return dist


# 九处交接，起点为院外踏步。中点及左右带实际量上下级与上方。
for j,n,x0,y0,x1,y1 in plan['门口']:
 if 'T05' in n:x,y=x1,(y0+y1)/2;dx,dy=-1,0
 elif 'T06' in n:x,y=x0,(y0+y1)/2;dx,dy=1,0
 else:x,y=(x0+x1)/2,y1;dx,dy=0,-1
 for t in np.linspace(-1.95,1.95,13):
    for d0,z0 in [(-.12,.45),(.128,.30),(.425,.15),(.675,0),(.92,0)]:
        xx=x+dx*d0+dy*t;yy=y+dy*d0-dx*t
        if d0<0 and dy==-1:z0=.453 # 教学翼原止口比楼面高3毫米
        check('九口标高',xx,yy,1.,D,1.14,n[:3] if d0<=.6 else 'T07_',1.-z0)
        check('九口净空',xx,yy,z0+.03,U,2.10)
# 通行带分中线与两条侧线。垂直射线排查穿插、断面和错台。
for j,points in plan['通路']:
 for start,end in zip(points,points[1:]):
    u=np.array(start);v=np.array(end);ax=v-u;dist=np.linalg.norm(ax);ax=ax/dist;normal=np.array([-ax[1],ax[0]])
    for lam in np.linspace(0,1,math.ceil(dist/.38)+1):
        for offset in [-.51,0,.51]:
            x,y=u+lam*(v-u)+offset*normal
            check('通路下承',x,y,.08,D,.135,'T07_',.08,.035)
            check('行走净空',x,y,.04,U,2.04)
for j,x,y,z in plan['灯']:check('矮灯',x,y,.76,D,.5,'灯',.76-z)
for j,x,y,rad in plan['树池']:check('树池',x,y,.091,D,.165,'覆盖层',.103)
for j,n,x,y,z in plan['节点']:check(n,x,y,.27,D,.42,n,.27-z)
for j,x,y,w,z in plan['坐沿']:
 for d0 in [-.62,0,.62]:
    check('座面',x+(.22+d0 if j==2 else 0),y,1,D,.82,'石盖' if j==2 else '木座条',1-z)
for j,x1,x2,y in plan['边沟']:
 for f in np.linspace(.01,.99,41):
    x=x1+(x2-x1)*f
    check('沟沿齐平',x,y+.044,.07,D,.15,'槽盖压边',.07)
    # 中槽可能命中间隔布置的桥片或篦子，在允许的下沉深度内应有接水面或支件。
    check('边沟深度',x,y,.07,D,.16,'T07_C',.113,.044)
for run,k,x,y,z in plan['梯级']:
 for u in [-.76,0,.76]:
    check('地下踏步',x+u,y,z+.36,D,.41,'跑梯板',.36)
    check('梯井净空',x+u,y,z+.02,U,2.12)
    check('梯级止滑',x+u,y+(.1475-.042)*(1 if run==0 else -1),z+.14,D,.19,'止滑条',.138)
for i in range(2):
 for x in np.linspace(-9.52 if i==0 else -7.29,-5.93,15):
    for y in np.linspace(5.91 if i==0 else .35,7.38 if i==0 else 2.06,8):
        z=-2.275 if i==0 else -4.55
        check('转身平台',x,y,z+.18,D,.24,'半层平台' if i==0 else '井底基础',.18)
        check('平台净空',x,y,z+.016,U,2.11)
for y in np.linspace(-.61+4.51/6,8.41-4.51/6,6):
 for x in np.linspace(-7.665-2.164,-7.665+2.164,5):
    check('雨棚夹胶顶',x,y,3.8,D,1,'夹胶板',3.80-3.212+.045*(x+7.665))
for x in np.linspace(-27.706,-21.994,32):
    check('北院椽底',x,89.38,2.832,U,.04,'顶椽',.010)
for j,x,y,z0 in [(1,-21,11.8,0),(2,-5.7,38.7,0),(3,-15.4,77.36,0)]:check('露天主路',x,y,.04,U,55)
# 单独对求值后的铺层做逐面抽测，避免坐凳脚或柱底等齐平接触面替代铺装命中。
cache,labels=worldtree(True)
for o in s.objects:
 if not (o.name.startswith('T07_C') and '铺石带' in o.name):continue
 m=o.data;zs=max(v.co.z for v in m.vertices)
 for fc in m.polygons:
    if fc.normal.z>.999 and abs(fc.center.z-zs)<.00001 and fc.area>.00012:
        pt=o.matrix_world@fc.center
        check('铺块顶面',pt.x,pt.y,.001,D,.003,'铺石带',.001)
data.update(rays=records,errors=errors,by=dict(collections.Counter(i[0] for i in records)))
print('T07 实测',len(records),'异常',len(errors),collections.Counter(i[0] for i in errors),errors[:3],flush=True)
