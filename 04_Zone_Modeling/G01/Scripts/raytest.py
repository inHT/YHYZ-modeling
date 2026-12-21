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
        if pavement and not (ob.name.startswith('G01_AP_') and '铺' in ob.name):continue
        if ob.type!='MESH' or not ob.visible_get():continue
        bb=[ob.matrix_world@Vector(co) for co in ob.bound_box]
        if max(pt.x for pt in bb)<-150 or min(pt.x for pt in bb)>-88 or min(pt.y for pt in bb)>3 or max(pt.y for pt in bb)<-62:continue
        model=ob.evaluated_get(dg);mesh=model.to_mesh();mesh.calc_loop_triangles()
        x0=len(vs);mat=ob.matrix_world
        vs.extend([tuple(mat@v.co) for v in mesh.vertices]);ts.extend([tuple(x0+i for i in tri.vertices) for tri in mesh.loop_triangles])
        labels.extend([ob.name]*len(mesh.loop_triangles))
        model.to_mesh_clear()
    return BVHTree.FromPolygons(vs,ts,all_triangles=True),labels
cache,labels=worldtree()
def check(note,x,y,z,direction,length,goal='',value=None,tol=.00025):
 def rot(q):
    a,b,c=q
    return Vector(((a+b)/2**.5,(b-a)/2**.5,c))
 start=rot((x,y,z))+Vector((-116.07,-28.47,0))
 pt,nrm,idx,dist=cache.ray_cast(start,rot(direction),length);ok=idx is not None
 dist=round((pt-start).length,6) if ok else None
 name=labels[idx] if ok else ''
 row=[note,round(x,6),round(y,6),round(z,6),list(direction),name,dist,goal,value]
 records.append(row)
 if (goal and goal not in name) or (not goal and ok) or (value is not None and (not ok or abs(value-dist)>tol)):errors.append(row)
 return dist
# 距离均以局部轴记录。先查三阶段控制，再查细部与通道。
for y,goal,zz in [(0,'中间封底',7.54),(2.25,'门梁',7.2),(-2.25,'门梁',7.2)]:
 check('原标高',0,y,.1,U,9,goal,zz-.1)
for xx in np.linspace(-6.45,6.45,53):
 for zz in (.09,.63,1.66,2.76,3.94,4.8,5.34):check('车道贯通',xx,-17,zz,Y,23)
 for yy in np.linspace(-16.54,5.94,29):
    check('路面连续',xx,yy,.33,D,.34,'行车道',.302)
    check('通行净高',xx,yy,.33,U,5.06)
for sg in [-1,1]:
 out=(sg,0,0)
 for xx in (7.75,7.96,8.15):
    check('侧向人行',sg*xx,-16,1.1,Y,18.9)
 for zz in (.18,1.61,3.193,6.83):
    check('门洞边界',0,-2.34,zz,out,10,'原柱开孔台基' if zz<.45 else '过道',9.15)
 for yy in [-5.6,-.69,2.56]:
    for zz in [1.37,4.219,9.117]:
        check('外边界',sg*26,yy,zz,(-sg,0,0),1.6,'外侧',1.)
 for a0 in [9.65,10.79,13.226,14.63,15.382,17.25,21.54,24.648]:
    y0=-3.12+min(0.,(a0-14.85)*(-3.12)/10.15)
    for z0 in [2.01,3.394,5.376,6.819,11.727]:
        check('街面折角',sg*a0,y0-.132,z0,Y,.28,'正面' if a0<14.85 else '折面',.132)
 for j,y,z,face in plan['内窗']:check('门卫窗',sg*8.75,y,z,out,1,'玻璃',face-8.75)
 for x,y,z in plan['后门']:check('后门',sg*x,5.75,z,(0,-1,0),2,'玻璃',5.75-y)
 for y,z in [(4.82,.3),(5.11,.15)]:check('后阶',sg*20.55,y,1,D,1,'侧台踏步',1-z)
 for j in range(29):check('木格',sg*8.88,-1.56+(j+.5)*4.68/29,5.14,out,.6,'木格片',.164)
 for xx in [11.6,13.32,16.35,19.02,22.3,24.33]:
    check('屋檐',sg*xx,4.57,13,D,1,'斜翼压顶',.4)
    for yy in [-2.64,.62,3.89]:
        check('屋面排水坡',sg*xx,yy,13,D,1,'屋面找坡',13-12.29-.012*(4.4-yy))
    check('天沟',sg*xx,4.224,13,D,1,'集水沟',.693)
 check('立管',sg*23.84,5.24,2.17,(0,-1,0),1,'后立管',.384)
 for zz in [1.32,2.63]:
    check('门岗互通',sg*14,.51,zz,out,4.6)
 for xx in [11.3,12.71,14.48,16.91,22.62]:
    check('室内地坪',sg*xx,2.03,1.2,D,1,'侧房地面',.748)
    check('室内顶板',sg*xx,2.03,1.2,U,3,'下层吊顶',2.66)
for side,x,y0,y1 in plan['肋位']:
 d=1 if side=='临街' else -1
 check('竖肋',x,-d*7,10.532,(0,d,0),2,side+'竖肋',7+(y0 if d>0 else -y1))
 check('肋顶',x,(y0+y1)/2,12,D,1,side+'竖肋',.9)
 check('肋底',x,-5.62 if d>0 else 5.392,6.5,U,1,side+'檐底肋',.712)
for i in range(60):
    x=-9+(i+.5)*.3
    check('洞底格栅',x,0,6,U,2,'门洞格栅',1.391)
for nm,x,z,y in plan['文字']:check(nm[:2],x,y-.05,z,Y,.092,nm,.05)
fulltree=cache,labels
cache,labels=worldtree(True)
for x,y in plan['铺装']:check('拼缝石',x,y,.034,D,.011,'铺',.006)
cache,labels=fulltree
for nm,x,y,z in plan['设施']:
 if nm=='石球':check('球墩',x,y,1,D,.6,nm,1-z)
 else:check('花箱',x+.052,y-.64,.47,Y,.6,'排木',.303)
for i in range(6):
    x=16.33+(i-2.5)*1.09
    for z in [.947,1.46]:
        check('题板支承',x,-6.88,z,Y,.134,'横向挂轨',.04)
        check('题板背面',x,-6.795,z,(0,-1,0),.067,'题壁字板',.033)
for xx,yy,zz in plan['灯笼']:
 check('灯笼净底',xx+.045,yy,5.11,U,.5,'流苏',zz-5.11)
for j,k,x,y,z in plan['侧板']:
 for sg in [-1,1]:
    check('挂板内侧取样',sg*x,y,z,(0,0,1),.57,'板组')
data.update(rays=records,errors=errors,by=dict(collections.Counter(i[0] for i in records)))
print('G01 实测',len(records),'异常',len(errors),collections.Counter(i[0] for i in errors),errors[:3],flush=True)
