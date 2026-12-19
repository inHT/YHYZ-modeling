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
    assert not [o.name for o in items if o.name.startswith(prefix) and ('门' in o.name or o.name.endswith(('廊墙','踢脚','压边接长','内墙裙接长')))]
    gates.append([i,n,cy-1.89,cy+1.89])
    for dy in (-1.86,-1.55,-.99,-.47,0,.47,.99,1.55,1.86):
        for h in (.025,.36,1.,1.46,2.19,2.39,3.12,3.46):ray('入口全宽净空',17.63,cy+dy,z+h,east,1.38)
        for x in [17.82,18.04,18.26]:
            ray('入口楼面齐平',x,cy+dy,z+.36,down,.65,'楼板',.36)
    for h in [.07,1.52,2.42,3.34]:ray('两侧连通',18.068,cy-1.86,z+h,north,3.72)
    for side in [-1,1]:
        if j==1 and side==-1:continue
        ray('入口侧墙收口',18.068,cy+side*1.70,z+2.44,(0,side,0),.35,'侧续墙',.19)
    for y in [cy-1.63,cy,cy+1.63]:
        ray('梯厅接板',20.89,y,z+.53,down,.85,'楼板',.53)
    for h in (.2,1.4,2.2):ray('平台转向',19.88,cy-1.69,z+h,north,3.38)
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

# 在屋面板中间、谷缘和脊缘测高。按 v01 读取的四翼实际顶点构成独立预期值。
endsRoof=[-22.03,-5.71,16.66,32.98,54.62,70.94,94.04,110.36]
assert [v[0] for v in geo['折点']]==endsRoof
for i,(a,b) in enumerate(zip(endsRoof,endsRoof[1:])):
 def target(y):return 20.33+1.62*((y-a) if i%2 else (b-y))/(b-a)
 for y in np.linspace(a+.23,b-.23,19):
    for x in [13.147,13.72,16.31,18.87,21.24,24.84,26.76,27.18]:
        ray('七面坡高',x,float(y),24,down,5,('院坡' if i%2 else '翼坡'),24-target(y),.019)
    if not i%2:
        ray('翼端接线',13.032,float(y),24,down,5,'T0'+str(1+i//2)+'_RF_',24-target(y),.019)
        for x in [13.137,13.143]:
            # T01 与 T05 南檐均有衬板，T04 北端现阶段只有主体屋面。
            reveal=(x>13.14 and (y<-21.17 or y>109.50)) or (x<13.14 and i==0 and (y<-21.17 or y>-6.57))
            ray('接口外露底面',x,float(y),20.016,up,2.32,'RF_',target(y)-(.273 if reveal else .24)-20.016,.00025)
            obj=s.objects['T05_RF_翼坡%d金属屋盖'%(1+i//2) if x>13.14 else ('T01_RF_单坡屋面' if i==0 else 'T0%d_RF_长翼坡屋面'%(1+i//2))].evaluated_get(dg)
            ok,pt,_,_=obj.ray_cast(obj.matrix_world.inverted()@Vector((x,y,20.016)),Vector(up),distance=2.32)
            measured=(obj.matrix_world@pt).z if ok else None
            rec=['接口结构板底',x,float(y),obj.name,target(y)-.24,measured]
            hits.append(rec)
            if not ok or abs(measured-target(y)+.24)>.00025:err.append(rec)
 for y in [a+.065,b-.065]:
    if target(y)>21.5:
        for x in [13.22,20.92,27.12]:ray('峰部压盖',x,y,24,down,5,'RF_',24-target(y),.001)
 for y in np.linspace(max(a+.12,-20.78),min(b-.12,109.12),33):
    if any(abs(c-y)<.50 for c,h in geo['方窗']):continue
    ray('东墙封顶',26.32,float(y),target(y)-.287,east,.63,'临场封墙',.39,.001)
    ray('院墙封顶',13.76,float(y),target(y)-.287,west,.62,'院面封墙',.32,.001)
for c,h in geo['方窗']:
 ray('高窗退深',27.63,c,h,west,1.,'方窗玻璃',.732)
 ray('高窗立框',27.63,c-.43,h,west,1.,'方窗外框',.694)
 ray('高窗穿墙开洞',26.5,c,h,east,.7,'方窗玻璃',.386)
for u in [-5.71,32.98,70.94]:
 for x in np.linspace(13.26,27.23,11):
    for y in [u-.125,u+.125]:
        ray('谷槽纵向找坡',float(x),y,23,down,4,'谷槽',23-(20.277-.0042*(x-13.14)))
 ray('谷口出水',27.35,u+.029,23,down,4,'引水舌',23-(20.277-.0042*(27.35-13.14)))
for y in geo['雨水管']:
 ray('落管支承',27.26,y,.35,down,.49,'落座',.17)
data.update(rays=hits,stairs=heads,bridge=headbridge,errors=err,doors=gates,by={'各类测线':dict(collections.Counter(r[0] for r in hits)),'梯上净高':len(heads),'桥口净高':len(headbridge)})
print('测线及净高',len(hits),len(heads),len(headbridge),'异常',len(err),collections.Counter(r[0] for r in err),err[:3])
