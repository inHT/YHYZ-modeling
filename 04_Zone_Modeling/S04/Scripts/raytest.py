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
        if max(pt.x for pt in bb)<-55 or min(pt.x for pt in bb)>59 or min(pt.y for pt in bb)>-17 or max(pt.y for pt in bb)<-163:continue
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



X=-40.88;Y=plan['车口']
T=plan['标高'];U=(0,0,1);D=(0,0,-1)
S=np.array([-40.88,-62.05])
fwd=np.array([128.,-127.]);fwd/=np.linalg.norm(fwd)
side=np.array([-fwd[1],fwd[0]])
def along(s,v):return S+s*fwd+v*side
def up(t):
    a=abs(t)
    if a<3.45:return .012
    if a<3.78:return .15
    if a<4.11:return .30
    return .45
def high(t):return 5.18-.166*np.clip(math.ceil((abs(t)-3.5)/.35),0,5)
def leg(label,x,y,z,feet=True):
 check(label+'净空',x,y,z+.014,U,2.346)
 if feet:check(label+'板顶',x,y,z+.224,D,.325,'S04_',.224,.0037)
def link(label,x,y,x2,y2,z):
 dx,dy=x2-x,y2-y;dist=np.hypot(dx,dy)
 for h in [.036,1.125,2.298]:check(label,x,y,z+h,(dx/dist,dy/dist,0),dist)
for i,z in enumerate(T[:-1],1):
 for x in np.linspace(-43.18,-38.58,17):
    link('T01接入',x,-20.10,x,-22.98,z)
    check('原廊接板',x,-20.943,z+.132,D,.21,'T01_',.132)
    check('南折接板',x,-21.306,z+.132,D,.21,'S04_',.132)
 for d in [-1.49,-.74,0,.74,1.49]:
    for y in np.linspace(-21.5,-61.88,82):
        a=y-Y;z0=up(a) if i==1 else high(a) if i==2 else z
        leg('直段',X+d,y,z0)
    for s0 in np.linspace(.03,124.25,204):
        leg('斜段',*along(s0,d),z)
    link('斜段纵贯',*along(2,d),*along(124.25,d),z)
    for a in np.linspace(0,1,12):
        pt=(1-a)*np.array([X+d,-60.02])+a*along(2,d)
        leg('折角',*pt,z)
 # S05 两道侧口，分别走过门洞。
 for q in [-.85,-.425,0,.425,.85]:
    link('塔西门',46.74,-152.61+q,49.07,-152.61+q,z)
    link('塔北门',50.56+q,-149.38,50.56+q,-151.13,z)
for i,j,x,m,lo,hi in plan['接口']:
 z=T[i-1]
 for y in np.linspace(lo+.14,hi-.14,15):
    link('南%d翼口'%j,x-.765,y,x+.925,y,z)
    check('翼楼原板',x-.083,y,z+.207,D,.22,'S0%d_'%j,.207)
    check('厅口接板',x+.083,y,z+.207,D,.22,'S04_',.207)
    check('接缝条',x+.021,y,z+.209,D,.24,'翼端接缝',.206)
for x in np.linspace(-43.091,-38.669,13):
 for sg in [-1,1]:
    for k in range(4):
        check('上桥踏步',x,Y+sg*(3.675+.35*k),5.27,D,1.16,'桥梯踏板',.09+.166*(k+1))
    for k in range(2):
        check('临路台阶',x,Y+sg*(3.615+.33*k),.62,D,.7,'下路踏步',.47-.15*k)
for t in np.linspace(-3.40,3.40,43):
    for h in [.04,1.32,2.88,4.42,4.59]:check('车行贯通',-46.1,Y+t,h,DX,10.46)
    for dx in [-2.71,-2.03,-1.181,.0,.43,1.667,2.71]:
        x=X+dx
        h=check('桥下标高',x,Y+t,.11,U,5.3,'S04_')
        if h is None or h<4.4897:errors.append(records[-1])
        else:soffit.append(h+.11)
        # 靠侧缘的落点位于窗台范围，另测其内侧板面。
        if abs(dx)>2.5:
            check('桥上边板',X+np.sign(dx)*2.27,Y+t,5.61,D,.64,'车口平板',.43)
            check('桥边反坎',X+np.sign(dx)*2.67,Y+t,5.67,D,.12,'窗下反沿',.078)
            check('桥侧底轨',X+np.sign(dx)*2.703,Y+t,5.732,D,.16,'格栅底轨',.076)
        else:check('桥上标高',x,Y+t,5.61,D,.64,'车口平板',.43)
for j,pos,w0 in plan['下庭']:
 a=np.array(plan['边界'][j]);b=np.array(plan['边界'][j+1]);v=(b-a)/np.linalg.norm(b-a)
 for off in [-1,0,1]:
    for k in [0,1]:
        pt=a+(pos+off)*v+(-.51+.34*k)*np.array([-v[1],v[0]])
        check('入庭踏步',*pt,.543,D,.61,'下庭踏步',.393-.15*k)
for i,j,x,y,h in plan['栏']:check('扶手顶',x,y,h+.114,D,.21,'扶手',.114)
for i,j,a,b,n,x,y in plan['栅']:
 v=np.subtract(plan['边界'][j+1],plan['边界'][j]);v=v/np.linalg.norm(v)
 d0=np.r_[-v[1],v[0]]
 for k0 in [0,n//2,n-1]:
    pt=np.r_[x,y]+v*k0*(b-a)/n
    check('竖栅深度',*(pt-.37*d0),T[i-1]+2.31,(*d0,0),.44,'木色竖片',.279)
for x,y,h in plan['照明']:check('廊灯',x,y,h-.16,U,.27,'光带',.16)
for j,s0,x,y in plan['排水']:check('屋面篦',x,y,20.27,D,.31,'斗篦',.263)
for ss in np.arange(1.5,124,.98):
 for off in [-1.11,0,1.11]:check('屋面',*along(ss,off),20.15,D,.23,'屋面',.131,.0045)
for j in [0,2,3,4,6,7,8,10,11,12,15,16,17,18]:
 a,b=np.asarray(plan['边界'][j:j+2]);d=(b-a)/np.linalg.norm(b-a)
 for frac in np.linspace(.06,.94,12):
    pt=a+(b-a)*frac+np.r_[-d[1],d[0]]*.104
    check('压顶',*pt,20.94,D,.6,'压顶',.29)
# 逐一实测双柱与端部补口，在两处高度，采每一段的内中外三点。
for j,idx,s0,w0,px,py in plan['收角']:
    v0=np.subtract(plan['边界'][j+1],plan['边界'][j]);v0=v0/np.linalg.norm(v0)
    vn=np.r_[-v0[1],v0[0]]
    for zz in T[1:5]:
        for off in [-.35,0,.35]:
            start=np.array([px,py])+off*w0*v0+.072*vn
            for h in [.65,1.222]:
                # 直角斜切：测点距斜接中心的剩余宽度小于半厚时，入射先触及斜切面。
                miter=(j in [11,15] and s0>1 and off>0) or (j in [12,16] and s0<1 and off<0)
                distance=.072-min(.058,(.5-abs(off))*w0) if miter else .014
                check('转角护边',*start,zz+h,(*(-vn),0),.10,'转角封边',distance)
data.update(rays=records,errors=errors,by=dict(collections.Counter(i[0] for i in records)),桥下最低标高=min(soffit))
print(Z,len(records),'异常',len(errors),collections.Counter(i[0] for i in errors),errors[:3],flush=True)
