"""南院下行梯。按原模型首段朝北，半层折返向南，保留地下接口。"""
level('S1',0)
west,east=cx-wx,cx+wx
B('井底基础',west-.20,east+.20,-.16,back+.2,-4.83,-4.55,'基')
for x1,x2 in [(west-.2,west),(east,east+.2)]:B('井侧挡墙',x1,x2,-.16,back+.2,-4.55 ,-.16,'墙')
B('后挡墙',west,east,back,back+.2,-4.55 ,-.16,'墙')
# 区内只留门前进深，井壁与场地板上口精确拼接。
B('底层过梁',west,east,-.16,.02,-2.04 ,-.16,'墙')
for x1,x2 in [(west,cx+.15),(east-.15,east)]:B('底层墙肢',x1,x2,-.16,.02,-4.55,-2.04,'墙')
for xx in (cx+.19,east-.19):trim('门边框',xx,-.015,-4.55,.08,.16,2.51,'炭')
B('门上框',cx+.23,east-.23,-.095,.065,-2.125,-2.04,'炭')
for ii,xx in enumerate(mid(cx+.23,east-.23,2)):
 trim('地下接口门',xx,-.03,-4.55,(wx-.46)/2-.005,.075,2.425,'机')
 trim('擦脚板',xx,.016,-4.53,(wx-.46)/2-.011,.017,.226,'嵌')
 trim('推杆',xx,.091,-3.52,.602,.055,.068,'炭')
 for dx in (-.254,.254):trim('推杆托',xx+dx,.0355,-3.562,.049,.056,.149,'钢')
# 楼梯下方墙体截到踏步下，沿梯坡收口。中隔板将两个梯段分开。
def cap(xx,yy):return 1.02-2.10*(yy-start)/3.54
B('中隔',cx-.08,cx+.08,start,turn,-4.55,cap,'墙')
B('半层平台',west,east,turn,back,-2.515,-2.275,'浅石')
B('井底挡脚',west,cx-.08,start-.07,start,-4.55,-.49,'梁')
# 楼梯下口设低位连续踢脚。
for x1,x2 in [(west,west+.028),(east-.028,east)]:B('井底墙裙',x1,x2,.02,start-.07 if x1==west else start,-4.55,-4.42,'裙')
B('中隔压顶',cx-.105,cx+.105,start,turn,cap,lambda xx,yy:cap(xx,yy)+.051,'中石')
# 入口正对回程深井需设连续防护
B('回程井口挡水',cx+.08,east,start-.158,start,0,.166,'裙')
def guardline(x0,y0,x1,y1,steps):
 u=np.array([x0,y0]);v=np.array([x1,y1]);d=(v-u)/np.linalg.norm(v-u)
 for t in lin(0,1,steps):
    x,y=u+(v-u)*t
    trim('栏杆底板',x,y,.166,.128,.128,.027,'嵌')
    trim('栏杆方管',x,y,.193,.058,.058,1.041,'炭')
 for i in range(steps):
    s0=u+(v-u)*i/steps+d*.042;s1=u+(v-u)*(i+1)/steps-d*.042
    pts=[s0,s1];w0=.018 if d[0]==0 else abs(s0[0]-s1[0]);d0=.018 if d[1]==0 else abs(s0[1]-s1[1])
    m0=(s0+s1)/2
    trim('临空夹胶片',*m0,.273,w0,d0,.879,'清')
    for z in (.32,1.056):
        for pt in [s0,s1]:trim('夹件',*pt,z,.05,.05,.064,'钢')
 rod('栏顶扶手',(*u,1.237),(*v,1.237),.032,'炭')
guardline(cx+.155,start-.079,east-.074,start-.079,2)
for x0,x1 in [(west-.159,west),(east,east+.159)]:B('侧挡水',x0,x1,start,back,0,.166,'裙')
B('后挡水',west-.159,east+.159,back,back+.159,0,.166,'裙')
guardline(west-.079,start+.07,west-.079,back-.07,5)
guardline(east+.079,start+.07,east+.079,back-.07,5)
guardline(west-.079,back+.079,east+.079,back+.079,4)
# 井口内衬承接院地基层的裸边

# 每跑 13 个高差，净踏进 295 mm；板底斜线与平台相接。
for run,X0,X1 in [(0,west,cx-.08),(1,cx+.08,east)]:
 z0=-2.275*run
 sy=turn if run else start
 sign=-1 if run else 1
 profile=[]
 for k0 in range(12):
    yy=sy+sign*k0*.295;zz=z0-.175*(k0+1)
    profile.extend([(yy,zz),(yy+sign*.295,zz)])
    for gap in (.042,.074):
        u=yy+sign*(.295-gap)
        B('止滑条',X0+.046,X1-.046,u-.008,u+.008,zz,zz+.002,'嵌')
    plan['梯级'].append([run,k0,(X0+X1)*.5,yy+sign*.1475,zz])
 if run==0:
    profile.extend([(turn,-2.515),(start,-.415),(start,-.175)])
    panel('首跑梯板',Polygon(profile),X0,X1,'花岗')
    B('首段承肩',west,cx-.08,start-.14,start,-.49 ,-.16,'梁')
 else:
    profile.extend([(start,-4.55),(turn,-4.55)])
    panel('次跑梯板',Polygon(profile),X0,X1,'花岗')
 for x0,edge in [(X0+.095,X0),(X1-.095,X1)]:
    ztop=z0+.851
    rod('斜扶手',(x0,sy,ztop),(x0,sy+3.54*sign,ztop-2.10),.025,'钢')
    for dk in [.24,1.46,2.63,3.32]:
        y1=sy+dk*sign;zh=ztop-2.10*dk/3.54
        rod('扶手支臂',(x0,y1,zh-.068),(edge,y1,zh-.068),.011,'钢')
        pole('托颈',x0,y1,zh-.075,zh,.011)
        # 侧墙低于院地的位置，补护栏内接支柱。
        if run==0 and edge==west and zh>-.2:
            trim('栏内立脚',edge+.014,y1,z0-.175*(int(dk/.295)+1),.028,.028,zh-.058+.175*(int(dk/.295)+1),'铁')
# 半层墙面分色压条，转角处设置低位照明。
for i,(x1,x2) in enumerate([(west,west+.035),(east-.035,east)]):
 B('转角墙灯',x1,x2,turn+.63,turn+1.28,-1.88,-1.72,'光')
B('半层护面',west,east,back-.026,back,-2.275,-1.15,'裙')
B('平台墙腰线',west,east,back-.035,back,-1.15,-1.11,'炭')

level('R1',0)
# 轻钢柱、雨棚梁、玻璃压边、檐沟和落水管。向东侧单向排水。
ro=lambda x:3.19-(x-cx)*.045
xb=[cx-2.53,cx+2.53]; yb=[-.30,2.50,5.30,8.10]
for x in xb:
 for i,y in enumerate(yb):
    trim('柱基',x,y,0,.304,.304,.121,'中石')
    trim('柱底板',x,y,.121,.25,.25,.018,'炭')
    for dx in [-.089,.089]:
        for dy0 in [-.089,.089]:pole('锚栓',x+dx,y+dy0,.139,.161,.012,'钢',6)
    B('柱身',x-.066,x+.066,y-.066,y+.066,.139,lambda xx,yy:ro(xx)-.304,'炭')
 B('通长边梁',x-.082,x+.082,-.57,8.37,lambda xx,yy:ro(xx)-.304,lambda xx,yy:ro(xx)-.18,'炭')
for y in yb:
 B('钢横梁',cx-2.74,cx+2.74,y-.056,y+.056,lambda xx,yy:ro(xx)-.18,lambda xx,yy:ro(xx)-.052,'炭')
 for t in [-1,1]:
    # 斜角撑端头连接柱腹与横梁侧面
    x=cx+2.53*t;xx=x-.51*t
    rod('斜撑',(x,y,ro(x)-.684),(xx,y,ro(xx)-.144),.026,'嵌')
for i,x in enumerate(lin(cx-2.705,cx+2.705,5)):
 B('玻璃檩',x-.029,x+.029,-.64,8.44,lambda xx,yy:ro(xx)-.052,lambda xx,yy:ro(xx),'嵌')
 B('压条',x-.022,x+.022,-.64,8.44,lambda xx,yy:ro(xx),lambda xx,yy:ro(xx)+.042,'炭')
for i,y in enumerate(lin(-.61,8.41,6)):
 for x in mid(cx-2.705,cx+2.705,5):
    B('板间胶条',x-.519,x+.519,y-.018,y+.018,lambda xx,yy:ro(xx),lambda xx,yy:ro(xx)+.033,'炭')
for i,x in enumerate(mid(cx-2.705,cx+2.705,5)):
 for ii,y in enumerate(mid(-.61,8.41,6)):
    B('夹胶板%02d'%i,x-.519,x+.519,y-4.51/6+.018,y+4.51/6-.018,lambda xx,yy:ro(xx),lambda xx,yy:ro(xx)+.022,'雾玻')
rx=cx+2.746;rz=ro(rx)
B('集水槽底',rx,rx+.155,-.64,8.44,rz-.14,rz-.125,'炭')
for xx in [rx,rx+.14]:B('沟折边',xx,xx+.015,-.64,8.44,rz-.125,rz+.019,'炭')
for y in [-.64,8.425]:B('沟端板',rx+.015,rx+.14,y,y+.015,rz-.125,rz+.019,'炭')
pole('落管',rx+.078,8.125,0,rz-.14,.047,'嵌')
for z in [.56,2.27]:B('管箍',xb[-1]+.066,rx+.08,8.098,8.14,z,z+.034,'炭')
for y in yb:
 dy1=y if y<8 else y-.094
 B('沟托',cx+2.52,rx+.14,dy1-.026,dy1+.026,rz-.223,rz-.189,'炭')
 B('沟下托片',rx+.07,rx+.14,dy1-.026,dy1+.026,rz-.189,rz-.14,'炭')
plan['小品'].append([j,'雨棚',cx,3.90,3.212])
level('W1',0)
# 三次曲线按实际弧长排竖片，折返处保留与玻璃棚的检修间距。
curves=[
 [(-26.22,3.77),(-22.97,3.73),(-22.56,1.78),(-18.18,1.83)],
 [(-18.18,1.83),(-12.85,1.88),(-14.69,6.03),(-12.48,8.07)],
 [(-12.48,8.07),(-10.44,9.98),(-7.29,9.68),(-5.12,9.38)],
 [(-5.12,9.38),(-.53,8.74),(-2.85,4.43),(-1.67,2.02)]]
pts=[]
for arr in curves:
 u,v,w,o=np.array(arr)
 for t in np.arange(0,1,.025):pts.append((1-t)**3*u+3*t*(1-t)**2*v+3*t*t*(1-t)*w+t**3*o)
pts.append(o);line=LineString(pts);L=line.length;n0=round(L/1.24)
def at(s):return np.array(line.interpolate(s).coords[0])
def plank(tag,v,w,wid,z,hgt,col):
 d=w-v;d=d/np.linalg.norm(d)
 q=wid/2*np.array([-d[1],d[0]])
 prism(tag,Polygon([v+q,w+q,w-q,v-q]),z,z+hgt,col)
for zz in [.183,1.71]:prism('屏腰梁',line.buffer(.0225,cap_style=2,join_style=2),zz,zz+.058,'深木')
for ix,d in enumerate(lin(0,L,n0)):
 x,y=at(d);hh=2.67+.335*math.cos(2*pi*(d/L+.214))
 trim('屏脚',x,y,0,.176,.176,.081,'花岗')
 trim('屏钢骨',x,y,.081,.064,.064,hh-.19,'炭')
 if ix==n0:break
 dx=L/n0

 # 曲屏排片，底部留通风和排水缝。
 for ix0,q0 in enumerate(mid(d,d+dx,8)):
    v0=at(q0-.046);v1=at(q0+.046)
    vdir=(v1-v0)/np.linalg.norm(v1-v0);off=np.array([-vdir[1],vdir[0]])*.117
    col=['赤木','棕木','赤木','赤木','深木','棕木','赤木','棕木'][ix0]
    ht=2.67+.335*math.cos(2*pi*(q0/L+.214))
    plank('屏片%02d'%ix0,v0+off,v1+off,.108,.117,ht-.117,col)
    x0,y0=at(q0);x1,y1=(v0+v1)/2+off
    # 横梁走弦线，底部托舌落到直梁上。
    uv=at(q0)
    for z in [.21,1.738]:
        if np.linalg.norm(uv-[x1,y1])>.006:rod('挂件',(*uv,z),(x1,y1,z),.012,'嵌',8)
plan['屏线']=[n0,8*n0,round(L,3)]
