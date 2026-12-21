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
        if ob.type!='MESH' or not ob.visible_get():continue
        bb=[ob.matrix_world@Vector(co) for co in ob.bound_box]
        if max(pt.x for pt in bb)<-180 or min(pt.x for pt in bb)>-105 or min(pt.y for pt in bb)>105 or max(pt.y for pt in bb)<-6:continue
        model=ob.evaluated_get(dg);mesh=model.to_mesh();mesh.calc_loop_triangles()
        x0=len(vs);mat=ob.matrix_world
        vs.extend([tuple(mat@v.co) for v in mesh.vertices]);ts.extend([tuple(x0+i for i in tri.vertices) for tri in mesh.loop_triangles])
        labels.extend([ob.name]*len(mesh.loop_triangles))
        model.to_mesh_clear()
    return BVHTree.FromPolygons(vs,ts,all_triangles=True),labels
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

# 世界米制坐标，投射到真实求值网格。玻璃命中从室外侧向内。
W=-141.62;E=-121.91;F=-116.07;M=44.53;S=-.73;N=90.52
for n,ax,u,z,a,b in plan['窗']:
 sg=1 if b>a else -1
 v=a-sg*.014
 check('玻璃',*((v,u,z,(sg,0,0)) if ax=='X' else (u,v,z,(0,sg,0))),.23,n+'玻璃',.014+abs(a-b)*.29)
for n,ax,u,z,a,b in plan['门']:
 sg=1 if b>a else -1;v=a-sg*.004
 for off in [-.366,.366]:
    check('门芯',*((v,u+off,z+1.717,(sg,0,0)) if ax=='X' else (u+off,v,z+1.717,(0,sg,0))),.25,n+'门芯',.004+abs(a-b)*.37)
for x,y,z in plan['踏步']:
 check('梯级',x,y,z+.064,D,.085,Z+'_',.064)
 check('梯段净空',x,y,z+.064,U,2.23)
for x,y,xe,ye,z,ze,h in plan['护栏']:
 for t in [.187,.406,.773]:
    check('扶栏',x+(xe-x)*t,y+(ye-y)*t,z+(ze-z)*t+h+.1,D,.14,'压手',.074,.0018)
if Z=='L01':
 for nm,y,z,x in plan['字']:check('题字',x+.03,y,z,(-1,0,0),.045,nm,.03)
 for x,y,z,zt in plan['竖栅']:
    check('竖栅',x+.058,y,16.122,(-1,0,0),.080,'东折栅',.058)
    valley=abs(abs(y-M)-20.25)<.165
    check('檐高',x-.08,y,23,D,5,'谷沟' if valley else '钛灰面层',23-zt-.269-(.052 if valley else 0))
 for k in range(8):
    for y in np.linspace(M-17.43,M+17.43,37):
        check('前庭大阶',F+5.85-.30*k,y,2,D,2,'前庭大阶',2-.15*(k+1))
 for lo,hi,za,zb in [(18.,28.125,1.35,.675),(28.125,29.925,.675,.675),(29.925,40.05,.675,.002)]:
    for t in np.linspace(.01,.99,24):
        for x in [F+.517,F+1.8,F+3.23]:
            check('坡台',x,M-lo-(hi-lo)*t,1.79,D,1.8,'南侧坡台',1.79-za-(zb-za)*t)
 for k in range(-35,36):
    theta=math.acos(12.6/17.4)*k/40;y=M+17.4*math.sin(theta)
    check('拱腹',F-.51,y,1.44,U,6.3,'入口弧带',17.4*math.cos(theta)-12.69,.001)
 for j,z in enumerate([1.35,7.20,11.1,15]):
    for yy in np.linspace(1.59,88.97,49):
        for xx in [-140.52,-137.59,-128.05,-123.30]:
            if xx<-137 and xx>-139 and (5.27<yy<9.02 or 80.52<yy<84.27) and j:continue
            if j==1 and xx>E-10 and abs(yy-M)<13:continue
            ypos=yy-.27 if 5.08<yy<5.27 else yy
            check('楼板标高',xx,ypos,z+.038,D,.059,'阅读楼板',.038)
 for yy in np.linspace(M-11.9,M+11.9,23):
    for xx in [-131.23,-127.11,-124,-122.69]:
        check('通高',xx,yy,3.018,U,7.14)
 for x,y,z in plan['书架']:check('书架落座',x+.198,y+1.754,z+.096,D,.08,'书架底',.015)
 for xx in [-133.33,-132.5,-131.11]:
    check('接北廊内',xx,N-.062,1.63,D,.36,'阅读楼板',.28)
    check('接北廊外',xx,N+.061,1.63,D,.36,'C01_ST_',.28)
 for yy in [M-26,M,M+26]:
    for x in [W-.14,W+.40]:
        check('共享地坪',x,yy,1.719,D,.47,'环厅平台' if x<W else '阅读楼板',.369)
 for yy in [M-20.5,M+20.5]:
    check('二层侧台',W-.18,yy,7.42,D,.30,'侧台夹层',.22)
else:exec((e.parents[1]/'L01/Scripts/hallray.py').read_text('utf-8-sig'))
data.update(rays=records,errors=errors,by=dict(collections.Counter(i[0] for i in records)))
print(Z,len(records),'测线异常',len(errors),collections.Counter(i[0] for i in errors),errors[:3],flush=True)
