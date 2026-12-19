"""公寓长短翼、餐厅和低廊。"""
dorms=[]
for j,(a,b,ny) in enumerate([(7,108,210),(111,212,210),(7,108,274),(111,176,274),(7,108,338)]):
    a*=k;b*=k;ny*=k
    region('D0'+str(j+1),0,ny)
    n=6 if j==3 else 10;unit=5.60 if j==3 else 5.84
    l=(a+b-n*unit)/2;r=(a+b+n*unit)/2
    ap=rect(l,r,-10.95,10.95)
    ends=[rect(a,l,-8.76,8.76),rect(r,b,-8.76,8.76)]
    dp=union_all(ends+[ap])
    dorms.append(affinity.translate(dp,0,ny))
    for i,(z,z1) in enumerate(zip(D,D[1:]),1):
        level(i,z);h=z1-.23
        plate=dp
        for x in [a+.80,b-4.55]:
            if i>1:plate-=rect(x,x+3.75,2.25,7.65)
            if i<6:
                flight('端梯',2.25,x,1.8,z,1.8,12,axis='X')
                flight('端梯',5.55,x+1.95,1.8,z+1.8,1.8,12,axis='X',sg=-1)
                slab('折返平台',rect(x,x+3.75,5.55,7.65),z+1.8,col='阶')
        slab('公寓楼板',plate,z,.45 if i==1 else .23)
        for sg in [-1,1]:
            y=9.30*sg-.15
            holes=[]
            for m in mid(l,r,n):
                if i==1 and j==0 and sg<0:holes.append((m,4.42,0,2.95))
                else:holes.extend([(m-.96,1.10,0,2.4),(m+1.04,1.5,.10,3.15)])
            wall('阳台内墙',l+.3,r-.3,y,.30,z,h,holes)
            wall('内廊隔墙',l+.3,r-.3,sg*1.63-.075,.15,z,h,[(m,1.1,0,2.25) for m in mid(l,r,n)],col='内')
            for x in lin(l,r,n)[1:-1]:
                B('房间隔墙',x-.075,x+.075,min(sg*1.705,sg*9.15),max(sg*1.705,sg*9.15),z,h,'内')
                post(x,10.19*sg,z,h,.36,1.48,'阳台分户板')
            if i>1:
                for x in mid(l,r,n):B('阳台挡边',x-unit/2+.3,x+unit/2-.3,10.75*sg-.08,10.75*sg+.08,z,z+.21,'栏')
            for x1,x2 in [(a+.3,l),(r,b-.3)]:
                allow=i==1 and x1==a+.3 and j in [0,2,4] and (sg==-1 or j<4)
                holes=[(16*k,3.20,0,3.0)] if allow else [((x1+x2)/2+1.45*t,.8,.45,2.8) for t in [-1,0,1]]
                wall('梯厅窗墙',x1,x2,8.61*sg-.15,.30,z,h,holes)
        for x in [a,b-.3]:
            wall('端外墙',-8.76,8.76,x,.30,z,h,[(0,3.1,0,2.75)] if i==1 else [(m,.8,.45,2.8) for m in [-4.5,-3,3,4.5]],'X')
        for x in [l,r-.30]:wall('端部分隔',-10.95,10.95,x,.30,z,h,[(0,3.05,0,3.05)],'X')
        if i==1:
            for y in [-1,1]:
                if j<4 or y<0:flight('入院踏步',y*11.55,(l+r)/2-2.1,4.2,0,.45,3,axis='X',sg=-y,base=0)
    roof(22.05)
    slab('顶层封板',dp,22.05)
    for a1,b1,w,zr in [(a,l,8.76,23.43),(l,r,10.95,24.65),(r,b,8.76,23.43)]:
        profile=[(-w-.76,22.48),(-1.05,zr),(1.05,zr),(w+.76,22.48)]
        slope('分段中脊',profile,a1,b1,t=.26)
        zz=lambda y:np.interp(y,*zip(*profile))-.26
        for x in [a1,b1-.30]:edge('山墙上段',[(y,zz(y)) for y in (-w,-1.05,1.05,w)],x,x+.3,22.05)
        for y in (-w,w-.30):prism('封檐墙',rect(a1+.30,b1-.30,y,y+.30),22.05,lambda a,b:zz(b))
# 菱形餐厅。四角截平，三个方向留入口。
rx=-61*k;ry=243*k;rd=42*k;tip=rd-2.7
region('R01',rx,ry)
rp=Polygon([(rd,0),(0,rd),(-rd,0),(0,-rd)]).intersection(rect(-tip,tip,-tip,tip))
rpworld=affinity.translate(rp,rx,ry)
for i,(z,z1) in enumerate(zip(R,R[1:]),1):
    level(i,z);h=z1-.23
    plate=rp
    for side in [-1,1]:
        x=side*12-2.4
        if i>1:plate-=rect(x,x+4.8,-2.85,2.85)
        if i<3:
            # 三跑矩形回转，第三跑后接返回平台。
            for f in range(3):flight('三跑楼梯',x if f!=1 else x+2.7,-2.85+f*1.95,1.8,z+1.5*f,1.5,10,sg=1 if f!=1 else -1)
            slab('中转平台',rect(x+2.7,x+4.8,-2.85,.9),z+1.5)
            slab('中转平台',rect(x-2.1,x,-.9,2.85),z+3)
            slab('到层平台',rect(x+2.7,x+4.8,1.05,2.85),z+4.5)
    slab('就餐楼板',plate,z,.45 if i==1 else .23)
    shell=rp-rp.buffer(-.30,join_style=2)
    # 不同高度的窗带在角部留实墙。
    openings=[]
    for dg in [45,135,225,315]:
        for m in mid(-17,17,7):
            for t in [-1,0,1] if i>1 else [0]:
                x=m+t*1.37;w=.83 if i>1 else 3.65
                openings.append(affinity.rotate(rect(x-w/2,x+w/2,20.8,22.4),dg,origin=(0,0)))
    apertures=union_all(openings)
    door=union_all([rect(-31,-26,-1.8,1.8),rect(26,31,-1.8,1.8),rect(-1.9,1.9,-31,-26),rect(-1.6,1.6,26,31)])
    sill=.45 if i>1 else 0
    if sill>0:prism('窗下墙',shell,z,z+sill)
    prism('餐厅外墙',shell-apertures-(door if i==1 else Polygon()),z+sill,z+sill+3.0)
    prism('窗上墙',shell,z+sill+3.0,h)
    for x in [-18,-12,-6,0,6,12,18]:
        for y in [-18,-12,-6,0,6,12,18]:
            if abs(x)+abs(y)>25 or (abs(x)==12 and y==0):continue
            post(x,y,z,h,.62)
    wall('备餐分隔',-15,15,13.50,.15,z,h,[(m,3,0,2.85) for m in [-10,0,10]],col='内')
    if i==1:flight('北侧踏步',tip+.60,-2,4,0,.45,3,axis='X',sg=-1,base=0)
roof(13.95)
slab('顶层封板',rp,13.95)
for t in [0,90,180,270]:
    region('R01',rx,ry,t);roof(13.95)
    base=rp.buffer(.85,join_style=2).intersection(Polygon([(0,0),(45,0),(0,45)]))
    def hip(x,y):return 16.25-1.87*(x+y)/(rd+.85*sqrt(2))
    prism('四坡顶',base,lambda x,y:hip(x,y)-.26,hip,'顶')
    prism('檐下封边',base.intersection(rp-rp.buffer(-.25,join_style=2)),13.95,lambda x,y:hip(x,y)-.26)
# 连廊及桥梁
def walk(q,pts,zroof,clip=None):
    region(q);level(1,.45)
    route=LineString(pts)
    sh=route.buffer(2.19,cap_style=2,join_style=2)
    if clip!=None:sh=sh-clip
    slab('连廊地坪',sh,.45,.45)
    slab('连廊顶',sh,zroof,.28,'顶')
    for m in lin(.63,route.length-.63,max(1,ceil((route.length-1.26)/5.6))):
        r=np.array(route.interpolate(m+.05).coords[0])-np.array(route.interpolate(m-.05).coords[0])
        for sg in [-1,1]:
            x,y=np.array(route.interpolate(m).coords[0])+sg*17.9*np.array([-r[1],r[0]])
            if sh.contains(rect(x-.23,x+.23,y-.23,y+.23)):post(x,y,.45,zroof-.28,.45)
xx=16*k
walk('C03',[(xx,Y1),(xx,338*k-8.76)],4.85,union_all(dorms))
walk('C03',[(rx+tip,ry),(xx-2.19,ry)],4.85)
for ny in [210,274]:walk('C03',[(108*k,ny*k),(111*k,ny*k)],4.85)
walk('C02',[(-59*k,Y1),(-59*k,181*k),(rx,190*k),(rx,ry-tip)],4.85)
# 北端转折坡梯，升 0.90。
lx=-181*k;ly=124*k
walk('C01',[(lx,ly+18),(lx,159*k),(-151*k,159*k),(-118*k,190*k),(-118*k,226*k),(-101*k,ry),(rx-tip,ry)],4.65)
region('C01');level('ST',.45)
for a,b,l,h in [(0,1.5,1.35,1.35),(1.5,8.25,1.35,.9),(8.25,9.75,.90,.90),(9.75,16.5,.90,.45),(16.5,18,.45,.45)]:
    slope('双段缓坡',[(ly+a,l),(ly+b,h)],lx-2.19,lx+.25,col='阶')
    slope('随坡廊顶',[(ly+a,l+4.20),(ly+b,h+4.20)],lx-2.19,lx+2.19)
    for x in (lx-1.9,lx+1.93):
        if a in [0,8.25,16.5]:post(x,ly+a+.75,l if x<lx or a==0 else .45,l+3.96,.4)
slab('高站台',rect(lx+.25,lx+2.19,ly,ly+1.5),1.35,.23)
flight('并行六级',ly+3,lx+.25,1.94,.45,.9,6,axis='X',sg=-1)
slab('低站台',rect(lx+.25,lx+2.19,ly+3,ly+18),.45,.23)
region('C05')
slab('西桥',LineString([(-210*k,245*k),(-154*k,189*k)]).buffer(3.4,cap_style=2),0,.68,'梁')
