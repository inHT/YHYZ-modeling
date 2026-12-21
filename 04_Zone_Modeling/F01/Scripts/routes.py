"""重开后对实际求值场景测量。命中名称和距离全部写盘，保留可重跑坐标。"""
import numpy as np,collections,math
plan=json.loads((e/'layout.json').read_text('utf8'))
errors=[];records=[];soffit=[]
U=(0,0,1);D=(0,0,-1);X=(1,0,0);Y=(0,1,0)
def check(note,x,y,z,direction,length,goal='',value=None,tol=.00025):
 start=Vector((x,y,z))
 ok,pt,nrm,idx,obj,matrix=s.ray_cast(dg,start,Vector(direction),distance=length)
 dist=round((pt-start).length,6) if ok else None
 name=obj.name if ok else ''
 row=[note,round(x,6),round(y,6),round(z,6),list(direction),name,dist,goal,value]
 records.append(row)
 if (goal and goal not in name) or (not goal and ok) or (value is not None and (not ok or abs(value-dist)>tol)):errors.append(row)
 return dist

for bi,(W,E,u,v,m,w) in enumerate(plan['桥']):
    for y in np.linspace(u+.47,v-.47,17):
        for x in [E-.006,E+.006,E+.31]:
            check('东缝标高',x,y,6.17,D,.69,'看台平台' if x>E else '跨路桥面',.52)
        for z in (5.78,6.41,7.78):check('过缝',E-.35,y,z,X,.78)
    # 由直桥或中央桥孔外侧走向平台，避开有实体支承的柱位。
    for y in ([u+1.46,v-1.46] if bi==1 else [u+1.24,m,v-1.24]):
        for z in (5.79,6.93,7.89):check('桥头入场',34.78,y,z,X,3.55)
for x in [36.96,37.63,38.68,39.74]:
    for z in (5.74,6.6,7.85):check('后排纵向通行',x,-19.99,z,Y,128.94)
for x in np.linspace(28.19,34.30,18):
    for z in [.02,1.14,3.19,4.83]:check('车道纵通',x,-20.4,z,Y,129.86)
for i,j,x,y,z in plan['台阶']:
    for sy in (-.4,.4):
        check('上下梯级',x,y+sy,z+.23,D,.41,'直梯',.23)
        check('梯道净空',x,y+sy,z+.012,U,2.3)
    if j==32:
        for sy in (-.4,.4):
            check('末级接板',40.44,y+sy,6.,D,.42,'看台平台',.35)
            for z0 in (5.74,6.58,7.88):check('梯头通行',38.26,y+sy,z0,X,2.36)
for k,j,i,x,y,z,c in plan['座椅']:
    check('椅面',x+.04,y,z+.78,D,.51,c+'椅')
    check('排前踏面',x+.314,y,z+.45,D,.54,'阶座',.45)
for no,x,y,z,w,h,sg in plan['窗口']:
    for t in [.137,.859]:
        check('实体窗片',x+.21*sg,y+(t-.5)*w,z+.822,(-sg,0,0),.54,'玻璃',.36)
    check('窗框',x+.21*sg,y-w/2+.024,z+.92,(-sg,0,0),.54,'框料',.318)
for no,x,y,z,w,h,sg in plan['门']:
    for a in [-.39,.39]:check('双门门芯',x-.126,y+a,z+1.35,X,.56,'门芯',.262)
    check('门外标高',x+.053,y,z+.28,D,.4,'底板' if no!='03' else '平段',.28)
for x in np.linspace(35.62,41.81,16):
    height=.015+.435*(x-35.59)/6.27
    for y in [-1.405,-.725,-.045]:
        check('升降地坪坡度',x,y,height+.22,D,.28,'入口坡道',.22)
        check('升降坡道净空',x,y,height+.02,U,2.29)
for z in [5.65,.45]:
    check('升降门前地坪',43.08,-.72,z+.23,D,.31,'端台防水面' if z>1 else '南附房底板',.23)
    for y in [-1.01,-.45]:
        check('升降门',43.21,y,z+1.42,X,.70,'升降门扇',.56)
        check('升降入口通行',41.91,y,z+.68,X,1.68)
for y in [85.29,85.88,86.45]:
    for z in [.48,.95,1.54,2.69,3.21]:check('穿过北通道',33.85,y,z,X,17.04)
    for x in np.linspace(34.46,50.34,43):
        val=.15 if x<34.74 else .3 if x<35.04 else .45 if x<41.36 else .012+.438*max(0,49.19-x)/7.83
        check('通道地坪',x,y,val+.5,D,.62,'F01_',.50)
for i,y,W,F,C in plan['棚线']:
    check('柱脚肋',C+.34,y,6.72,D,.61,'柱脚肋',.323008)
    check('柱脚',C+.34,y+.128,6.72,D,.61,'钢基座',.42)
    check('背柱',C+.68,y,8.18,(-1,0,0),.54,'钢管柱身',.441)
    for dx in [.17,2.55,6.85,11.4,15.7,17.22]:
        x=W+dx
        for t in [-.965,-.58,-.06,.06,.58,.965]:
            u=abs(t);r0=dx/(F-W)
            val=(14.4-1.01*r0)*(1-u)+(11.21+2.12*r0)*u-.102*math.sin(u*math.pi)
            check('折面高度',x,y+129.94/18*t,15.5,D,5.2,'折棚',15.5-val,.009)
for j,seq in enumerate(plan['排水']):
    x1,y,z=seq[0]
    for x in [34.60,38.14,42.,46.67,51.12]:
        check('天沟底',x,y,15,D,5.1,'底盘',15-(11.21+2.12*(x-34.19)/17.47-.126))
    x,y,z=seq[-1]
    check('落水接管',x+.12,y,8.07,(-1,0,0),.10,'落水管',.059)
for tag0,axis,fix,l,h in plan['防护']:
    for t in np.linspace(l+.06,h-.06,12):
        xx,yy=(fix,t) if axis=='X' else (t,fix)
        check('平台防护',xx,yy,7.17,D,.37,'压顶',.22)
data.update(rays=records,errors=errors,by=dict(collections.Counter(i[0] for i in records)))
print('F01 实测',len(records),'异常',len(errors),collections.Counter(i[0] for i in errors),errors[:3],flush=True)
