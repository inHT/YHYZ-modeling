"""中院压顶坐凳、通风小品、柱灯及成片低篱。"""
level('L'+str(j),0)
for i,(x,y,w,d) in enumerate(seatlist):
 key='石凳%d'%(i+1)
 trim(key+'台脚',x,y,0,w-.24,d-.13,.065,'底')
 trim(key+'凳身',x,y,.065,w-.11,d-.062,.288,'裙')
 trim(key+'阴缝',x,y,.353,w-.15,d-.082,.021,'嵌')
 for tx in mid(x-w*.5,x+w*.5,round(w/.9)):trim(key+'石盖',tx,y,.374,w/round(w/.9)-.005,d,.079,'石')
 plan['坐沿'].append([j,x,y,w,.453])
def vent(n,x,y,w,d,z):
 # 磨石底座、内框、四角支承、带折边的通风百叶和出挑盖板。
 trim(n+'底座',x,y,0,w,d,.138,'基')
 prism(n+'暗框',pad(x,y,w-.25,d-.25)-union_all([pad(x+ix*(w-.16)/2,y+iy*(d-.16)/2,.16,.16) for ix in (-1,1) for iy in (-1,1)]),.138,z,'底')
 for i in (-1,1):
    for k in (-1,1):
        trim(n+'石角',x+i*(w-.16)/2,y+k*(d-.16)/2,.138,.16,.16,z-.138,'浅石')
    for h0 in mid(.158,z-.016,int((z-.15)/.069)):
        def prof(c):
            q=c+i*.094
            return Polygon([(c,h0+.013),(q,h0-.021),(q,h0-.009),(c,h0+.025)])
        panel(n+'长叶片',prof(y+i*(d-.25)/2),x-w*.5+.16,x+w*.5-.16,'嵌')
        panel(n+'端叶片',prof(x+i*(w-.25)/2),y-d*.5+.16,y+d*.5-.16,'嵌','Y')
 trim(n+'出挑盖',x,y,z,w+.29,d+.29,.133,'石')
 trim(n+'泛水帽',x,y,z+.133,w+.31,d+.31,.021,'浅灰')
 plan['小品'].append([j,n,x,y,z+.154])
if j==2:vent('庭心百叶台',-9.13,45.15,3.06,2.67,1.11)
if j==3:vent('低矮通风台',-14.13,82.73,2.18,2.05,.62)
for i,(x,y) in enumerate(lights):
 key='低灯%02d'%i
 pole(key+'脚',x,y,0,.043,.116,'铁')
 pole(key+'筒',x,y,.043,.354,.082,'铁')
 pole(key+'灯罩',x,y,.354,.474,.079,'光')
 for z in np.arange(.37,.46,.029):
    # 开缝护圈与灯罩同心，不穿入乳白芯。
    prism(key+'百叶',oval(x,y,.098,.098,24)-oval(x,y,.079,.079,24),z,z+.012,'铁')
 pole(key+'帽',x,y,.474,.508,.099,'铁')
 plan['灯'].append([j,x,y,.508])
# 低篱按种植边缘退距，给树穴、灯座和院口留空。以有限层次表现整形轮廓。
mask=grass.buffer(-.048)-union_all([Point(*v).buffer(.215) for v in lights])
for idh,(pts,wide,ht,cl) in enumerate(hedges):
 shape=clean(ribbon(pts,wide)&mask)
 for n0,r0 in enumerate(get_parts(shape)):
    if r0.area<.1 or r0.buffer(-.12).is_empty:continue
    nm='绿篱%02d段%02d'%(idh,n0)
    leaf=sh.set_precision(r0,0).buffer(-.092).buffer(.086,quad_segs=4).simplify(.002).buffer(0)
    addlayer(nm+'根部',leaf.buffer(-.065),0,.071,'树皮')
    addlayer(nm+'枝叶',leaf,.071,ht,cl)
    plan['绿篱'].append([j,pts,wide,ht,cl])
