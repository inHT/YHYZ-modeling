"""复用 T01 v03 的分层试验，按翼轴平移探测起点，保留局部坐标及平移量。"""
tests=[];bad=[]
def cast(dg,pos,vec,distance):
 return s.ray_cast(dg,pos+Vector((0,dy,0)),vec,distance=distance)

def test(n,x,y,start,want,d=-1):
   hit,pos,_,_,obj,_=cast(dg,Vector((x,y,start)),Vector((0,0,d)),distance=60)
   height=round(pos.z,5) if hit else None
   row=[n,round(x,5),round(y,5),round(start,4),d,want,height,obj.name if hit else '']
   tests.append(row)
   if not (height==want or (height is not None and want is not None and abs(height-want)<.0006)):bad.append(row)
horizontal=[];glazing=[];heads=[]
def through(note,pt,vec,dist,expected=''):
   hit,pos,_,_,obj,_=cast(dg,Vector(pt),Vector(vec),distance=dist)
   horizontal.append([note,pt,vec,dist,obj.name if hit else '',expected])
def glass(note,pt,vec,expected,distance):
   hit,pos,_,_,obj,_=cast(dg,Vector(pt),Vector(vec),distance=2.)
   obs=round((pos-Vector((0,dy,0))-Vector(pt)).length,5) if hit else -1
   row=[note,pt,expected,obj.name if hit else '',distance,obs]
   glazing.append(row)
   if not hit or expected not in obj.name or abs(obs-distance)>.0003:bad.append(row)
# 核对每层门框在世界坐标中的轴线、宽度、侧墙中点、立管及其所有附属物。
portals=[]
for i in range(1,6):
   start=f'{q}_F{i:02d}_'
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
assert not any('南折' in o.name or '折廊口柱' in o.name for o in items)
data['门组']=portals;data['已移除管件']=0
# 专测北上南返、贴窗及全高围护。射线与实际物体名称同时核对。
west=[]
def check(x,y,z,vec,dist,note,need='',amount=None):
   hit,pos,_,_,ob,_=cast(dg,Vector((x,y,z)),Vector(vec),distance=dist)
   measured=round((pos-Vector((0,dy,0))-Vector((x,y,z))).length,5) if hit else None
   name=ob.name if hit else ''
   rec=[note,x,y,z,vec,need,name,amount,measured]
   west.append(rec)
   if (need and need not in name) or (not need and hit) or (amount!=None and (not hit or abs(measured-amount)>.00015)):bad.append(rec)
for i,z in enumerate([.45,4.35,8.25,12.15,16.05],1):
   for y in (-18.2,-17.05,-19.46):
       for x in (13.02,13.27):test('东廊',x,y,z+.6,z)
       for h in (.18,2.30):through('东廊'+str(i),(12.0,y,z+h),(1,0,0),2.4)
   if i<=3:
       for x in [-49.84,-49.17,-47.85]+([-43.03,-40.9,-38.5] if q=='T03' else []):
           for y in (-21.26,-21.09):test('接南廊',x,y,z+.6,z)
           for h in (.18,1.55,2.30):through('接南廊'+str(i),(x,-22.34,z+h),(0,1,0),4.33)
   for x in [-49.45,-40.92,-38.84]:
       if i>3 or (x>-45 and q!='T03'):test('应有南栏',x,-20.24,z+1.65,z+1.3)
   for h in (.18,2.30):
       for y in (-18.75,-17.1,-19.61):
           through('通廊'+str(i),(-51.35,y,z+h),(1,0,0),64.33)
   if i<=3 and q!='T04':
       for x in (-49.82,-49.1,-48.06):
           for y in (-6.66,-6.55,-6.47):test('接西廊',x,y,z+.68,z)
           for h in (.18,2.30):through('接西廊'+str(i),(x,-7.79,z+h),(0,1,0),2.44)
   if q=='T03' and i in (2,3):
       for y in [-19.74,-18.87,-17.88]:
           check(-50.67,y,z+.49,(-1,0,0),1.31,'西厅端墙','门厅端墙',.86)
       if i==3:glass('厅顶采光',(-51.18,-18.55,z+2.22),(-1,0,0),'玻璃',.482)
   elif i>1:test('西挑台',-52.64,-18.87,z+.63,z)
   test('外廊栏板',-10,-20.24,z+1.65,z+1.3)
   for j in range(5):
       cx=-35.405+j*10.95
       special=q=='T04' and i==1 and j==4
       for x in (4.91,8.04) if special else (cx-2.19,cx+2.19):
           glass('窗框',(x,-6.55,z+2.22),(0,-1,0),'框梃',.52)
           glass('内片',(x+.32,-6.55,z+2.22),(0,-1,0),'玻璃',.56)
       glass('廊窗',((6.5 if special else cx)-.32,-16.25,z+2.1),(0,1,0),'玻璃',.36)
       for x in ([4.15,8.86] if special else [cx-3.65,cx+3.65]):glass('门扇',(x,-16.25,z+1.59),(0,1,0),'门扇',.253)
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
               hit,pt,_,_,ob,_=cast(dg,Vector((x,y,tread+.002)),Vector((0,0,1)),distance=10.)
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
       if i==1 and q=="T04" and -42.72<xx<-41.06:continue
       for h in [.018,.12,.16,.37,1.48,2.33,2.91,3.28]:
           if q=='T04' and i==1 and xx==-42.75 and h==2.91:
               check(xx,-17.38,z+h,(0,1,0),1.8,'分流上口收边','教餐廊收边槽',1.304)
               continue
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
if q=='T02':
 for z in [.45,4.35,8.25]:
    for cx in [-37.595,-33.215]:
        check(cx,-6.44,z+1.078,(0,-1,0),.55,'护窗栏','环廊窗护栏',.142)
        check(cx,-6.44,z+.536,(0,-1,0),.55,'环廊脚','环廊窗下墙',.187)
    # 先核对柱前到窗面的净带，再穿过实测柱线，随后在柱北和东边检查转向。
    for ht in [.16,1.08,2.20]:
        for y in [-6.493,-6.355,-5.40,-4.95]:
            if z==.45 and ht==.16 and y>-6.0:
                check(-40.83,y,z+ht,(1,0,0),11.25,'首层窗台止点','T06_F01_庭侧窗台',11.15)
            else:check(-40.83,y,z+ht,(1,0,0),11.25,'窗前净空')
        check(-40.83,-6.184,z+ht,(1,0,0),11.25,'原柱定位','T06_F%02d_框架柱'%(1+round((z-.45)/3.9)),10.655)
        for x in [-31.66,-30.90,-30.48]:
            check(x,-6.44,z+ht,(0,1,0),2.50,'绕柱通行')
    for x in np.linspace(-50.19,-47.77,5):
        for ht in (.13,1.52,2.59):check(x,-6.03,z+ht,(0,-1,0),2.14,'环廊南口通行')
 for x in [-51.35,-48.42,-42.66,-39.31,-37.66,-33.73,-29.52]:
    test('低厅泛水盖板',x,-6.348,13.04,12.724)
 test('西侧管嘴正对檐后沟',-52.03,-6.93,9.72,8.704)
 check(-52.03,-6.93,8.925,(1,0,0),.25,'管口内径','雨落1出口套筒',.048)
if q=='T04':
 for a,b in [(-42.72,-41.06),(10.15,12.77)]:
    for x in np.linspace(a+.13,b-.13,7):
        for h in (.10,1.58,2.27):
            check(x,-18.23,.45+h,(0,1,0),11.92,'首层分流')
        for y in [-16.26,-13,-9,-6.65,-6.55]:
            test('北低廊齐平',x,y,1.18,.45)
 for x in [-42.51,-42.17,-41.82]:
    for h in (.10,1.58,2.27):check(x,-6.49,.45+h,(0,1,0),3.2,'西低廊通行')
 for x in [10.54,11.46,12.31]:
    for h in (.10,1.58,2.27):check(x,-6.49,.45+h,(0,1,0),3.2,'东低廊通行')
for y in np.linspace(-21.91,-5.8,27):
 for x in (13.113,13.165):
    test('接缝扣片',x,y,22.7,20.33+1.62*(-5.71-y)/16.32+(.018 if -21.71<y<-6.0 else 0))
 for x in (13.004,13.24):
    if q!='T04' and x>13.2 and abs(y+5.8)<1.e-5:
        # 交接端最后一段已进入 T05 谷底，按从西向东的实际找坡测量。
        for ix in [13.24,14.05,15.31,16.69,17.96]:
            test('谷槽纵坡',ix,y,22.7,20.277-.0042*(ix-13.14))
            if '谷槽' not in tests[-1][-1]:bad.append(tests[-1])
    else:test('坡板接缝两侧',x,y,22.7,20.33+1.62*(-5.71-y)/16.32)
data['west']=west
print('专项射线',len(west),'异常',len(bad),bad[:2])
for sign in (-1,1):
   for off,z in [(-.82,0),(-.45,.15),(-.15,.30),(.16,.45)]:
       test('西厅平接' if q=='T03' else '西阶',-51.83+off,-18.87+sign*.83,1,.45 if q=='T03' else z)
       test('南阶',-16.637+sign*1.24,-21.17+off,1,z)
for x in (-18.66,-16.637,-14.62):
   through('南门开口',(x,-22.57,1.22),(0,1,0),4.1)
for y in (-19.55,-18.72,-17.8):through('西门开口',(-53.5,y,1.22),(1,0,0),4.1)
for x in [-51.58,-36,-10,12.87]:
   for y in [-21.99,-14,-5.78]:
       test('屋盖',x,y,23,round(20.33+1.62*(-5.71-y)/16.32,6))
data['坐标']='测点沿用 T01 局部坐标，实际世界 Y 为记录值加平移量'
data['Y平移']=dy
data.update(glazing=glazing,headroom=heads,checks=len(tests)+len(glazing)+len(horizontal)+len(heads))
print('检查总数',data['checks'],'净高最小值',min(r[4] for r in heads))
data.update(tests=tests,verticalIssues=bad,passage=horizontal,obstructions=[q for q in horizontal if q[-2]!=q[-1]])
print('射线',len(tests),len(horizontal),len(bad),data['obstructions'][:3])
