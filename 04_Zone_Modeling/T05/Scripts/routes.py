"""按修改器求值后场景测线。楼层起点均为设计完成面。"""
geo=json.loads((e/'layout.json').read_text('utf8'))
err=[];hits=[];heads=[];headbridge=[];gates=[]
up=(0,0,1);down=(0,0,-1);east=(1,0,0);west=(-1,0,0);north=(0,1,0)
def ray(note,x,y,z,vec,dist,need='',value=None,tol=.00025):
 start=Vector((x,y,z))
 ok,pos,_,_,obj,_=s.ray_cast(dg,start,Vector(vec),distance=dist)
 d=round((pos-start).length,6) if ok else None
 name=obj.name if ok else ''
 row=[note,round(x,5),round(y,5),round(z,5),vec,need,name,value,d]
 hits.append(row)
 if (need and need not in name) or (not need and ok) or (value is not None and (not ok or abs(value-d)>tol)):err.append(row)
def overhead(x,y,z,out):
 ok,pt,_,_,ob,_=s.ray_cast(dg,Vector((x,y,z+.003)),Vector(up),distance=11)
 d=round(pt.z-z,5) if ok else None
 row=['梯上净高',round(x,4),round(y,4),round(z,4),d,ob.name if ok else '']
 out.append(row)
 if d is None or d<2.30:err.append(row)
for i,z in enumerate(geo['楼层'][:-1],1):
 # 长廊的控制净宽，以及翼端平接处的实板、柱线和开口。
 for x in (14.345,15.13,16.37,16.88):
    for dh in (.08,1.55,2.30):ray('纵向通廊',x,-20.69,z+dh,north,129.75)
 for yy in geo['翼轴']:
    for dy in (-5.46,-4.45,-2.67):
        for h in (.08,1.60,2.28):ray('翼廊通行',11.48,yy+dy,z+h,east,5.38)
        for x in (13.082,13.209):ray('翼端楼板',x,yy+dy,z+.55,down,1,'楼板',.55)
        ray('平接条',13.16,yy+dy,z+.35,down,.65,'翼端平接',.347)
 for j,cy in enumerate(geo['东梯'],1):
    n='东梯'+str(j);prefix='T05_F%02d_'%i+n
    doors=[o for o in items if o.name.startswith(prefix) and o.name.endswith('门框')]
    centers=sorted(round(ob.location.y,4) for ob in doors)
    assert centers==([round(cy-.99,4),round(cy+.99,4)] if i==1 else [cy]),(centers,i,cy)
    gates.append([i,n,centers])
    for dy in (-.61,0,.61):
        for h in (.07,1.45,2.19):ray('梯门通行',16.62,cy+dy+(.99 if i==1 else 0),z+h,east,4.1)
    for y in [cy-1.63,cy,cy+1.63]:
        ray('梯厅接板',20.89,y,z+.53,down,.85,'楼板',.53)
    for h in (.2,1.4,2.2):ray('门内转向',19.88,cy-1.69,z+h,north,3.38)
    if i==5:continue
    for k0 in range(12):
        for dx,y,base,trig in [(21.16+.3*k0,cy+.99,z,'东上梯段'),(24.46-.3*k0,cy-.99,z+1.95,'西返梯段')]:
            elev=base+.15*(k0+1)
            for offset in [-.64,0,.64]:
                ray('踏面步高',dx,y+offset,elev+.6,down,.77,n+trig,.60)
                overhead(dx,y+offset,elev,heads)
            for sign in [-1,1]:
                dh=elev+1.59
                typ='中墙' if (y-cy)*sign<0 else '楼板' if 3.67<dh-z<3.90 else '端山墙' if (j==1 and sign<0) else '侧墙'
                # 首端整片南墙保持同一内表面，孔处应能命中花格或背后玻璃。
                if typ=='端山墙' and dx>21.41:
                    start=Vector((dx,y-.894,dh))
                    ok,pt,_,_,ob,_=s.ray_cast(dg,start,Vector((0,-1,0)),distance=.35)
                    row=['南梯围护',dx,y,dh,ob.name if ok else '']
                    hits.append(row)
                    if not ok or not ('南端' in ob.name or '楼板' in ob.name):err.append(row)
                elif typ=='侧墙' and sign==1:
                    # 墙上有等厚装饰框，直接从求值后的北侧实体墙验证内表面，不把框芯计作墙。
                    wall=s.objects[prefix+'北侧墙'].evaluated_get(dg)
                    eye=Vector((dx,y+.86,dh))
                    ok,pt,_,_=wall.ray_cast(wall.matrix_world.inverted() @ eye,Vector((0,1,0)),distance=.10)
                    got=round((wall.matrix_world@pt-eye).length,6) if ok else None
                    row=['画框后实墙',dx,y,dh,wall.name,got]
                    hits.append(row)
                    if not ok or abs(got-.04)>.00025:err.append(row)
                else:ray('实墙围护',dx,y+.894*sign,dh,(0,sign,0),.08,typ,.006)
    for y in (cy-1.68,cy-.99,cy,cy+.99,cy+1.68):
        for x in (24.621,25.61,26.708):ray('半层平台',x,y,z+2.4,down,.62,'贴窗半层平台',.45)
        ray('平台贴东墙',26.20,y,z+2.38,east,.85,n+'东窗墙',.51)
    for x in (25.0,25.78,26.40):
        for h in (.07,1.5,2.3):ray('贴窗折返',x,cy-1.62,z+1.95+h,north,3.24)
 for j,(a,b) in enumerate(geo['院口']):
    if i>1:
        for yy in np.linspace(a+.58,b-.58,8):
            ray('院廊护栏',14.09,float(yy),z+1.7,down,1.5,'RA1扶手',.40)
    else:
        l,r0=geo['院阶'][j];mid=(l+r0)/2
        for dx,h in ((-.76,0),(-.45,.15),(-.15,.30),(.21,.45)):
            ray('院阶高度',13.14+dx,mid,1.,down,1.2,'庭院' if not h else '下院踏步' if dx<0 else '楼板',1.-h)
        for dh in (.1,1.55,2.3):ray('院口通行',12.1,mid,z+dh,east,4.6)
for n,y,z,h in geo['窗']:
 ray('窗框退深',27.81,y-.37,z+.34,west,1.4,n+'框梃',.92)
 ray('下窗退深',27.81,y,z+.32,west,1.4,n+'玻璃',.96)
for n,y,z in geo['房门']:ray('廊门安装',17.41,y,z+.75,east,.9,n+'DR1门扇',.553)
for j,(m,w) in enumerate(geo['短梯']):
 for dy in [-w/2+1.14,0,w/2-1.14]:
    y=m+dy
    ray('首层穿行',16.82,y,1.89,east,11.47)
    for k0 in range(7):
        x=22.86+.29*(k0+.5);z=4.35+.1625*(k0+1)
        ray('短梯踏步',x,y,z+.41,down,.61,'桥头八级',.41)
        overhead(x,y,z,headbridge)
    for x in (24.99,26.32,27.007):
        ray('桥端平台',x,y,6.2,down,.90,'桥端平台',.55)
        overhead(x,y,5.65,headbridge)
    for x in [27.012,27.81]:
        ray('桥端跨缝',x,y,6.23,down,.93,'跨路桥面',.58)
    for h in (.10,1.56,2.30):ray('跨缝通行',24.945,y,5.65+h,east,2.9)
 for y in [m-w/2+.48,m+w/2-.48]:
    for x in [27.8,29.4,31.1,33.6,34.22]:ray('车道净空',x,y,.1,up,6.,'跨路桥面',4.75)
 for z in geo['楼层'][2:5]:
    for y in [m-2.22,m,m+2.22]:
        ray('挑廊护栏',27.575,y,z+1.6,down,1.35,'上扶手',.30)
for x in [27.85,29.7,31.14,33.94]:
 for h in [.07,2.23,4.83]:ray('南北车道',x,-20,h,north,129)
ray('中桥孔',31.025,46.72,.10,up,80.)
for x in [13.72,16.31,24.84,27.56]:
 for y in np.linspace(-21.67,110,35):
    ray('坡顶标高',x,float(y),24.,down,5.,'纵廊',24-(21.95-1.60*(x-13.14)/14.77),.019)
for y in geo['雨水管']:
 ray('落管支承',27.26,y,.35,down,.49,'落座',.17)
data.update(rays=hits,stairs=heads,bridge=headbridge,errors=err,doors=gates,by={'各类测线':dict(collections.Counter(r[0] for r in hits)),'梯上净高':len(heads),'桥口净高':len(headbridge)})
print('测线及净高',len(hits),len(heads),len(headbridge),'异常',len(err),collections.Counter(r[0] for r in err),err[:3])
