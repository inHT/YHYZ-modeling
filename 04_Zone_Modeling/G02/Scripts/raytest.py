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
        if max(pt.x for pt in bb)<-120 or min(pt.x for pt in bb)>-56 or min(pt.y for pt in bb)>97 or max(pt.y for pt in bb)<-31:continue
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


M=44.53
# 树阵及景柱，树池座面四向检查，逐点检查树上照明。
for x,y,z in plan['树池']:
 check('树池覆土',x+.256,y+.066,.489,D,.23,'树土',.164)
 check('树池草面',x+.61,y+.485,.489,D,.23,'草皮',.14)
 for u0,v0 in [(0,1),(0,-1),(1,0),(-1,0)]:
    check('四面凳板',x+1.51*u0,y+1.51*v0,.557,D,.161,'凳面',.103)
    check('凳面净空',x+1.51*u0,y+1.51*v0,.549,U,1.77)
for x,y,z,nm,var in plan['植穴']:
 check('树干定位',x-.304,y,z+.132,X,.792,nm+'主干')
for j,(x,y,z) in enumerate(plan['景柱']):
 check('柱顶',x,y,z+.08,D,.18,'顶盖',.08)
 check('柱身',x-.58,y+.167,1.59,X,.44,'石身' if j not in (18,21) else '绛底',.2965 if j not in (18,21) else .285)
 if j in (18,21):
    check('挂幅边框',x-.42,y+.262,1.59,X,.31,'面框',.1155)
    check('挂幅背柱',x+.42,y+.167,1.59,(-1,0,0),.31,'石身',.1365)
 check('柱脚',x+.366,y,.204,D,.165,'底板',.102)
for x,y,z in plan['灯']:
 check('光源',x,y,z+.059,D,.14,'灯芯' if z<1 else '帽',.059)
for x,y in plan['排水']:check('水篦',x,y,.089,D,.087,'篦肋',.077)
# 铺石内点距离边缘大于 1 mm，排除落柱位置。
for x,y,nm in plan['铺装']:
 if any(abs(x-u)<.407 and abs(y-v)<.407 for u,v,h in plan['景柱']):continue
 if any(abs(x-u)<3.19 and abs(y-v)<2.21 for u,v,k in plan['亭']):continue
 if any(h>1 and abs(x-u)<.218 and abs(y-v)<.218 for u,v,h in plan['灯']):continue
 check('铺片',x,y,.019,D,.01,nm,.007,.00045)
# 东西向视线内 12 m，贴地、眼高、头顶及树冠下限。
for y in np.linspace(M-6,M+6,81):
 for z in [.103,.92,1.68,2.39,3.11]:
    check('中带通视',-109.78,y,z,X,49.28)
 for x in np.arange(-109.76,-60.52,2.94):
    check('中带落脚',x,y,.14,D,.16,'G02_PV' if abs(x+109.17)>.105 and abs(x+68.04)>.105 else 'G02_DR')
# 街界顺坡、坡口标高和两侧错位步行通路。
def local(u,v):return -116.07+(u+v)/math.sqrt(2),-28.47+(v-u)/math.sqrt(2)
for u in np.linspace(-9.08,9.08,47):
 for v in [6.06,6.583,6.618,6.99,7.362]:
    z=.028-.045*(v-6) if v<6.6 else .001+(v-6.6)*.011/.78
    check('门后顺接',*local(u,v),.133,D,.145,'G01_AP_入校顺坡' if v<6.6 else '门内过渡',.133-z)
for u in [-3.55,-2.51,-1.51,1.51,2.51,3.55]:
 for v in np.linspace(6.711,38.15,99):
    x,y=local(u,v)
    check('星带两侧净空',x,y,.031,U,2.23)
    check('星带两侧落脚',x,y,.047,D,.052,'G02_PV')
for v in np.linspace(33.82,36.68,13):
 for y in [v,2*M-v]:
    for x in [-67.23,-66.93,-66.536,-66.505,-65.33,-62.14,-59.82]:
        z=.001+(-66.52-x)*.011/.75 if x< -66.52 else (x+66.52)/15
        check('教学双坡',x,y,z+.213,D,.23,'教学坡口' if x< -66.52 else 'T06_EN_缓坡',.213)
for x in np.linspace(-115.661,-112.702,17):
 for y in [3.76,4.05,4.46,4.497,6.25]:
    z=.002+(4.48-y)*.010/.75 if y<4.48 else .002+(y-4.48)*.673/10.125
    check('西馆南坡',x,y,z+.108,D,.13,'图书馆坡口' if y<4.48 else 'L01_EN_南侧坡台',.108)
for y in np.linspace(27.12,61.68,58):
 check('西馆起步',-110.16,y,.211,D,.122,'L01_EN_前庭大阶',.061)
 check('西馆阶前',-110.02,y,.11,D,.125,'G02_PV')
for y in np.linspace(37.16,51.92,35):
 check('教学起步',-60.176,y,.21,D,.127,'T06_EN_三级广阶',.060)
 if 37.4<y<51.7:check('阶沿防滑条',-60.28,y,.21,D,.127,'T06_EN_阶沿防滑条',.058)
 check('教学阶前',-60.49,y,.11,D,.125,'G02_PV')
for x,y,sg in plan['亭']:
 for dx in np.linspace(-2.73,2.73,8):
    for dy in [-2.19,0,2.19]:
        z=3.817+(dy+2.5)*.018+.041
        check('亭顶玻璃',x+dx,y+sg*dy,z+.15,D,.215,'透光板',.15)
 for dx in np.linspace(-2.48,2.48,21):
    check('亭内通行',x+dx,y,.07,U,2.405)
 for dy in [-1.32,1.32]:check('亭内座板',x+.41,y+dy+.045,.55,D,.18,'座板',.094)
for x,y,ang,n in plan['展窗']:
 for j in range(n):
    xa=(j-(n-1)/2)*3.04
    for side in [1,-1]:
        cs=math.cos(math.radians(ang));sn=math.sin(math.radians(ang))
        check('展板玻璃',x+cs*xa-sn*.33*side,y+sn*xa+cs*.33*side,1.678,(side*sn,-side*cs,0),.31,'玻璃',.214)
for x in np.linspace(-.52,.52,9):
 check('星带镂空',-95.265+(-x+.49)/math.sqrt(2),-7.665+(-x-.49)/math.sqrt(2),2.292,(-1,1,0),.88)
for ix in [-1,1]:
 x0=-95.265+ix*.514;y0=-7.665-ix*.514
 check('花槽收边',x0,y0,.72,D,.22,'花槽台边',.155)
data.update(rays=records,errors=errors,by=dict(collections.Counter(i[0] for i in records)))
print(Z,len(records),'测线异常',len(errors),collections.Counter(i[0] for i in errors),errors[:3],flush=True)
