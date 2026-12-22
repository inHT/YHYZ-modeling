"""重开后对实际求值场景测量。命中名称和距离全部写盘，保留可重跑坐标。"""
import numpy as np,collections,math
plan=json.loads((e/'layout.json').read_text('utf8'))
errors=[];records=[];soffit=[]
U=(0,0,1);D=(0,0,-1);DX=(1,0,0);DY=(0,1,0)
# 从当前 Blender 依赖图按世界坐标建立三角形树，原对象身份逐面保留。
from mathutils.bvhtree import BVHTree
def worldtree(pavement=False):
    vs=[];ts=[];labels=[]
    for ob in s.objects:
        if ob.type!='MESH' or not ob.visible_get():continue
        bb=[ob.matrix_world@Vector(co) for co in ob.bound_box]
        if max(pt.x for pt in bb)<X-7 or min(pt.x for pt in bb)>X+W+5 or min(pt.y for pt in bb)>Y+19 or max(pt.y for pt in bb)<Y-15:continue
        model=ob.evaluated_get(dg);mesh=model.to_mesh();mesh.calc_loop_triangles()
        x0=len(vs);mat=ob.matrix_world
        vs.extend([tuple(mat@v.co) for v in mesh.vertices]);ts.extend([tuple(x0+i for i in tri.vertices) for tri in mesh.loop_triangles])
        labels.extend([ob.name]*len(mesh.loop_triangles))
        model.to_mesh_clear()
    return BVHTree.FromPolygons(vs,ts,all_triangles=True),labels
X,Y=plan['origin'];W=plan['W']
cache,labels=worldtree()
def check(note,x,y,z,direction,length,goal='',value=None,tol=.00025):
 start=Vector((float(x),float(y),float(z)))
 pt,nrm,idx,dist=cache.ray_cast(start,Vector(direction),length);ok=idx is not None
 dist=round((pt-start).length,6) if ok else None
 name=labels[idx] if ok else ''
 row=[note,round(x,6),round(y,6),round(z,6),list(direction),name,dist,goal,value]
 records.append(row)
 if (goal and goal not in name) or (not goal and ok) or (value is not None and (not ok or abs(value-dist)>tol)):errors.append(row)
 return dist




T=plan['标高'];C=-11.68
def local(n,x,y,z,*a):return check(n,X+x,Y+y,z,*a)
def foot(n,x,y,z,d=2.17):
 local(n,x,y,z+.32,D,.65,Z+'_',.32)
 local(n+'净空',x,y,z+.036,U,d-.036)
for i,z in enumerate(T[:-1],1):
 for y in [1.18,1.60,2.22,2.63,3.32]:
    for h in [.12,.87,1.62,2.17]:local('东西廊贯通',-1.65,y,z+h,DX,W+2.60)
    for x in np.linspace(-1.61,W-.02,63):foot('廊地',x,y,z)
    for dis in [.014,.23,.68]:
        local('折廊踏面',W+dis,y,z+.48,D,.59,'翼端接缝' if dis<.02 else 'S04_',.477 if dis<.02 else .48)
        local('折廊净空',W+dis,y,z+.02,U,2.18)
 for x in plan['梯']:
    for dx in [.9,1.53,1.89,2.25,2.88]:
        foot('前厅',x+dx,6.9,z)
        foot('梯口',x+dx,9.9,z)
    if i==5:continue
    for y in [14.26,15.11,16.44]:
        for dx in [.24,.94,1.89,2.85,3.54]:
            foot('半平台',x+dx,y,z+1.95)
        local('转身',x+.17,y,z+3.41,DX,3.44)
for x,y,z in plan['踏步']:
 for dx in [-.58,0,.58]:
    foot('踏步',x+dx,y,z)
for x,y,z in plan['台阶']:foot('上街首级',x,y,z)
for j,x,y in plan['房间']:foot('内部',x,y,T[j-1])
for x,y,h in plan['灯']:local('灯',x,y,h-.25,U,.32,'灯面',.25)
for j,name,x,y,z,width,h,side,axis in plan['窗']:
 dx=width*.084
 if axis=='Y':local('窗组',x+dx,y+side*.066,z+h*.53,(0,-side,0),.34,name+'玻璃')
 else:local('竖窗',y+side*.066,x+dx,z+h*.53,(-side,0,0),.34,name+'玻璃')
for j,name,x,y,z,side,kind in plan['门']:
 if kind=='通':
    for offset in [-.65,-.25,0,.25,.65]:
        for h in [.05,.83,1.6,2.14]:local('梯口内开',x+offset,y-1,z+h,DY,3.66)
 else:
    local('房门',x+.131,y+.13*side,z+.484,(0,-side,0),.45,name+('门扇' if kind=='Y' else '玻'))
for j,a,b,c,z,axis in plan['栏']:
 for t in [.03,.35,.51,.70,.97]:
    xy=(a+t*(b-a),c) if axis=='X' else (c,a+t*(b-a))
    local('扶手',*xy,z+1.57,D,.41,'扶手',.27)
for nm,y,z,x in plan['字']:local('字牌',x-.024,y,z,DX,.033,nm,.024)
for x,y,z in plan['屋面']:
 local('屋面',x,y,z+.15,D,.21,'坡')
for k in range(7):
 for j in range(7):local('顶墙孔',-.31,7.92+(j+.5)*2.2/7,T[4]+1.03+(k+.5)*2.2/7,DX,.65,'透光背衬',.578)
if Z=='S01':
 for y in np.arange(C+1.56,C+6.58,.23):
    for h in [.51,1.21,2.12,2.95]:local('低位开口',-3.9,y,h,DX,11.54)
    for x in [0,2,4,6]:
        local('坡面',x,y,.745,D,.81,'低位缓坡',.745-.022-.014*(8-x))
data.update(rays=records,errors=errors,by=dict(collections.Counter(i[0] for i in records)))
print(Z,len(records),'异常',len(errors),collections.Counter(i[0] for i in errors),errors[:3],flush=True)
