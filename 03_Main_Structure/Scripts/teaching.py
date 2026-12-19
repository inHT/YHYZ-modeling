"""教学四翼、五层东廊、三座院地、三层门厅及桥群。"""
A=-71*k; E=18*k; X=37*k; Y0=-29*k; Y1=150*k
axes=[-19,34,86,140]
ay=[i*k for i in axes]
hal=10*k
for j,y in enumerate(ay):
    region('T0'+str(j+1),0,y)
    grid=[(i*15-56)*k for i in range(6)]
    cen=mid(grid[0],grid[-1],5)
    sx=A+8.4; sy=-.65
    well=rect(sx-5.7,sx,sy,sy+3.75)
    for i,(z,z1) in enumerate(zip(T,T[1:]),1):
        level(i,z)
        h=z1-.23
        slab('楼板',rect(A,E,-hal,hal)-(well if i>1 else Polygon()),z,.23 if i>1 else .45)
        if i<5:stairwell(sx,sy,z,3.9,13,-1)
        # 主窗墙对院，外廊在南，西梯两侧留纵向通路。
        win=[(m+dx,2.7,.9,2.1) for m in cen for dx in [-2.19,2.19]]
        win+=[(A+a,.8,.45,3) for a in (3,4.45,5.9)]
        if i<=3 and j<3:
            win=[w for w in win if abs(w[0]-(A+2.85))>1.98]+[(A+2.85,2.7,0,2.7)]
        if i==1 and j==3:win+=[(-59*k,2.9,0,2.75),(16*k,2.7,0,2.75)]
        wall('教室外墙',A+.30,E,hal-.68,.30,z,h,win)
        wall('梯厅山墙',-hal,hal,A,.30,z,h,[(-5,2.85,0,3.05)]+([(3.8,2.15,.70,2.1)] if i==5 else []),"X")
        holes=[(m+dx,1.1,0,2.25) for m in cen for dx in [-3.65,3.65]]+[(m,2.7,1.05,1.85) for m in cen]
        wall('外廊内墙',grid[0],E,-2.18,.30,z,h,holes)
        for x in grid[:-1]:
            B('分间墙',x,x+.15,-1.88,hal-.68,z,h,'内')
        wall('端跨分墙',-1.88,hal-.68,E-.15,.15,z,h,[(.3,1.1,0,2.25)],'X','内')
        for x in [A+1.3,A+5.6]+lin(grid[0]+.15,E-.33,10):
            if j==0 and -60*k<x<-52*k:continue
            post(x,-hal+.4,z,z1-.60)
        B('外廊边梁',A+.3,E,-hal+.1,-hal+.7,z1-.60,h)
        # 将栏板留在柱线之后，廊端空出低廊和南折廊的接口。
        gaps=[]
        if j==0 or (i<=3 and j==2):gaps=[(-56*k,6.2,0,1.5)]
        if j>0 and i<=3:gaps+=[(A+2.6,3.6,0,1.5)]
        wall('廊下实板',A+.3,E,-hal+.85,.16,z,z+.65,gaps,col='栏')
        for x in [A+.89, A+9.7]:
            post(x,4.9,z,h)
        if i==1:
            flight('院侧踏步',-hal-.6,-20,5,0,.45,3,axis='X',base=0)
    roof(T[-1])
    slab('顶层封板',rect(A,E,-hal,hal),19.95)
    # 主坡低端朝南，东侧另用纵向坡承接。
    f=lambda q:20.33+1.62*(hal+.86-q)/(2*hal+1.72)
    slope('长翼坡屋面',[(-hal-.86,f(-hal-.86)),(hal+.86,f(hal+.86))],A-.90,E)
    for x in (A,E-.30):
        edge('山尖封墙',[(-hal,f(-hal)-.24),(hal,f(hal)-.24)],x,x+.30,19.95)
    for q in (-hal,hal-.30):
        prism('坡顶垫墙',rect(A+.30,E-.30,q,q+.3),19.95,lambda a,b:f(b)-.24)
# 东侧通廊。桥层楼板在上升段后退，升至平台侧边齐平。
region('T05')
bridges=[(12*k,7.3),(64*k,16.06),(118*k,7.3)]
gaps=[(a+hal,b-hal) for a,b in zip(ay,ay[1:])]
for i,(z,z1) in enumerate(zip(T,T[1:]),1):
    level(i,z); h=z1-.23
    plate=rect(E,X,Y0,Y1)
    if i==2:
        for m,w in bridges:
            plate-=rect(X-4.15,X+1,m-w/2,m+w/2)
            flight('桥头八级',X-4.15,m-w/2,w,4.35,1.30,8,.29)
            slab('桥端平台',rect(X-2.12,X,m-w/2,m+w/2),5.65,.8)
            B('桥端承梁',X-.36,X,m-w/2,m+w/2,4.12,4.85,'梁')
    wells=[(E+8.95,ay[0]-.9),(E+8.95,ay[-1]-.9)]
    for x,y in wells:
        if i>1:plate-=rect(x-5.7,x,y,y+3.75)
        if i<5:stairwell(x,y,z,3.9,13,-1)
    slab('楼板',plate,z,.23 if i>1 else .45)
    for a,b in gaps:
        for yy in lin(a+.39,b-.39,4):post(E+.42,yy,z,z1-.60)
        B('院廊梁',E+.12,E+.72,a,b,z1-.60,h)
        if i>1:B('院廊下实板',E+.87,E+1.03,a,b,z,z+.65,'栏')
    for yy in (Y0,Y1-.3):
        wall('端墙',E,X,yy,.3,z,h,[(E+2.2,2.9,0,3.05)]+[(E+dx,.8,.45,3) for dx in (6,7.4,8.8)])
    holes=[]
    for a,b in zip([Y0+.4]+[m+w/2+.45 for m,w in bridges],[m-w/2-.45 for m,w in bridges]+[Y1-.4]):
        for c in mid(a,b,max(1,round((b-a)/5.65))):
            holes += [(c+dx,.8,.45,3) for dx in (-1.31,0,1.31)]
    for m,w in bridges:
        if i==2:holes.append((m,w,0,4.1))
        else:
            for c in mid(m-w/2,m+w/2,round(w/4)):holes.append((c,2.45,.9,2.1))
    wall('东侧洞墙',Y0+.3,Y1-.3,X-.30,.30,z,h,holes,'X')
    for a,b in zip([Y0+.7]+[m+w/2+.5 for m,w in bridges],[m-w/2-.5 for m,w in bridges]+[Y1-.7]):
        for c in lin(a,b,ceil((b-a)/6)):
            post(E+9.15,c,z,h)
            if min(abs(c-y) for y in ay)>8.1:post(E+4.35,c,z,h)
    for m,w in bridges:
        for c in lin(m-w/2+.36,m+w/2-.36,ceil(w/5.8)):
            post(E+4.35,c,z,h)
        if i==1:
            for c in [m-w/2+.36,m+w/2-.36]:post(X-.69,c,z,4.85,.64)
roof(19.95)
slab('顶层封板',rect(E,X,Y0,Y1),19.95)
ef=lambda x:21.95-1.6*(x-E)/(X+.9-E)
slope('纵廊坡屋面',[(E,21.95),(X+.9,20.35)],Y0-.86,Y1+.86,'Y')
for a in (Y0,Y1-.3):edge('山尖封墙',[(E,21.71),(X,ef(X)-.24)],a,a+.3,19.95,'Y')
for x in (E,X-.3):prism('顶层垫墙',rect(x,x+.3,Y0+.3,Y1-.3),19.95,lambda a,b:ef(a)-.24)
region('C04')
for j,(m,w) in enumerate(bridges):
    level('B0'+str(j+1),5.65)
    bridge=rect(X,48*k,m-w/2,m+w/2)
    if j==1:
        hole=oval(42.5*k,m,2.55,4.38)
        bridge-=hole
        prism('内环翻边',hole.buffer(.16)-hole,5.65,5.87,'栏')
    slab('跨路桥面',bridge,5.65,.8)
    for y in (m-w/2,m+w/2-.17):B('桥侧矮缘',X,48*k,y,y+.17,5.65,5.92,'栏')
# 西低廊和中庭。
cx=-52*k;cy=61.5*k
hall=oval(cx,cy,5.10,7.65)
for j,(a,b) in enumerate(gaps):
    region('T06'); center=j==1
    if center:shape=rect(A,-40*k,a,b)
    else:shape=union_all([rect(A,A+5.1,a,b),rect(A,-52*k,a+3,b-3)])
    for i,(z,z1) in enumerate(zip(T[:3],T[1:]),1):
        level(i,z)
        slab('环廊楼板' if center else '联系廊板',shape-(hall if center and i>1 else Polygon()),z,.45 if i==1 else .23)
        if center:
            if i>1:B('上廊下实板',A+.05,A+.23,a,b,z,z+.62,'栏')
            for t in np.arange(22.5,360,45):
                xx=cx+5.85*cos(radians(t)); yy=cy+8.36*sin(radians(t))
                prism('中庭圆柱',oval(xx,yy,.35,.35,32),z,z1-.23)
            for x in (A+.6,-40*k-.65):
                for y in lin(a+.6,b-.6,3):
                    post(x,y,z,z1-.23,.65)
            if i>1:prism('环口翻边',hall.buffer(.18)-hall,z,z+.23,'栏')
        else:
            for x in [A+.43,A+4.65,-52*k-.43]:
                for yy in lin(a+3.45,b-3.45,3):post(x,yy,z,z1-.23)
            for x in [A+.82,-52*k-1]:
                if i>1:B('廊侧下实板',x,x+.18,a+3,b-3,z,z+.65,'栏')
    roof(12.15)
    slab('廊顶',shape-(hall if center else Polygon()),12.15,.23,'顶')
    if center:
        prism('天窗基座',hall.buffer(.32)-hall,12.15,12.79,'墙')
        slab('采光顶包络',hall.buffer(.28),12.95,.16,'光')
        strips=union_all([rect(cx-6,cx+6,cy+t-.095,cy+t+.095) for t in [-5.4,-2.7,0,2.7,5.4]])
        prism('采光顶主梁',hall.intersection(strips),12.46,12.79,'梁')
        for dx in (-2.5,0,2.5):
            prism('采光顶次梁',(hall-strips).intersection(rect(cx+dx-.065,cx+dx+.065,cy-8,cy+8)),12.59,12.79,'梁')
    else:parapet(shape,12.15,.48)
    region('T07')
    slab('庭院'+str(j+1),rect(-40*k if center else -52*k,E,a,b),0,.16,'院')
def arch(x,y,z,span,rise,wt,dep,up):
    r=span**2/(8*rise)+rise/2
    def arc(d):
        t=acos((r-rise)/(r+d))
        return [(y+(r+d)*sin(a),z+(r+d)*cos(a)-(r-rise)) for a in lin(-t,t,80)]
    top=arc(wt)
    prism('入口弧带',Polygon(arc(0)+top[::-1]),x,x+dep,'拱','X')
    for i in range(13):
        a=top[0][0]+(top[-1][0]-top[0][0])*(i+.5)/13
        lo=lambda q:z+sqrt((r+wt)**2-(q-y)**2)-(r-rise)
        prism('弧上支肋',rect(a-.095,a+.095,z,up)-Polygon(top),x+.14,x+dep-.14,'拱','X')
    return top[-1][0]-y
region('T06')
ym=61*k; front=-79*k
level('EN',.45)
slab('入口基座',rect(front,A,ym-16.2,ym+16.2),.45,.45)
flight('正面踏步',front-.6,ym-10.8,21.6,0,.45,3,base=0)
prism('侧坡道',Polygon([(front-6.75,0),(front,0),(front,.45)]),ym+11,ym+13.8,'阶','Y')
dist=arch(front+.10,ym,.45,10.80,4.2,.48,.88,6.30)
for sg in (-1,1):
    for d in [dist+.39,10.55]:post(front+.63,ym+sg*d,.45,6.30,.82,.7)
    for d in [7.45,8.49,9.53]:post(front+.91,ym+sg*d,.45,6.30,.36,.32,'通高肋','拱')
    a,b=sorted([ym+sg*10.91,ym+sg*16.2])
    wall('门厅侧翼',a,b,front+.10,.98,.45,6.30,[(ym+sg*d,.48,0,5.82) for d in [12.4,13.53,14.66]],'X')
    post(A-.48,ym+sg*15.65,.45,6.30,.86)
B('横额',front,A,ym-16.2,ym+16.2,6.30,8.62)
slab('前框压顶',rect(front-.25,A,ym-16.38,ym+16.38),8.85,.23,'顶')
