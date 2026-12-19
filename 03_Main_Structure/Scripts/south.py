"""错位南翼、折廊及转轴体育馆。"""
wings=[]; feet=[]
for j,(a,b,yy) in enumerate([(-133,-60,-69),(-98,-23,-127),(-42,32,-185)]):
    a*=k;b*=k;yy*=k
    region('S0'+str(j+1))
    c=yy-23*k; d=yy; w=a+23.5; step=c-16*k
    tower=rect(a-2,w,step,c)
    mainwing=rect(a,b,c,d)
    wings.append(union_all([tower,mainwing]))
    feet.append((a,b,c,d))
    sx=a+2;sy=d-7
    for i,(z,z1) in enumerate(zip(T,T[1:]),1):
        level(i,z);h=z1-.23;plate=wings[-1]
        if i>1:plate-=rect(sx,sx+5.7,sy,sy+3.75)
        if i<5:stairwell(sx,sy,z,3.9,13)
        if j==0 and i==1:plate-=rect(a-3,a+8,step+1,step+7)
        slab('南翼楼板',plate,z,.45 if i==1 else .23)
        centers=mid(a+9,b-.4,4)
        wall('北侧窗墙',a+.3,b,d-.3,.3,z,h,[(m+dx,2.7,.9,2.10) for m in centers for dx in [-2.19,2.19]]+[(a+t,.8,.45,3) for t in [2.5,4,5.5]])
        for x in lin(a+9,b-.4,4)[:-1]:B('分间墙',x,x+.15,c+4,d-.3,z,h,'内')
        wall('外廊隔墙',a+9,b,c+3.70,.30,z,h,[(m+dx,1.10,0,2.25) for m in centers for dx in [-3.8,3.8]]+[(m,2.7,1.05,1.85) for m in centers])
        wall('端部交通墙',c,d,a,.30,z,h,[(c+2,2.9,0,3.00),(d-4,1.1,.6,2.5)],'X')
        for y in lin(c+4.3,d-.8,3):post(b-.2,y,z,h,.4)
        for x in lin(a+.9,b-.6,10):post(x,c+.42,z,z1-.60)
        B('挑廊边梁',a+.30,b,c+.12,c+.72,z1-.60,h)
        B('外廊下实板',w,b,c+.94,c+1.12,z,z+.65,'栏')
        wall('临街山墙',step,c,a-2,.30,z,h,[(step+4,6,0,3.35)] if j==0 and i==1 else [(c-2.6,3.45,0,2.9)],'X')
        wall('南端外墙',a-1.70,w,step,.30,z,h,[(m,2.7,.9,2.1) for m in mid(a+8 if j==0 and i==1 else a+1,w-1,2 if j==0 and i==1 else 4)])
        wall('东短墙',step+.3,c,w-.30,.3,z,h,[(m,1.5,.75,2.45) for m in mid(step+.3,c,3)],'X')
        wall('端横墙',a-1.70,w-.30,c-.30,.30,z,h,[(a+3.0,3.0,0,3),(w-3,2.1,0,2.7)],col='内')
        for x in (a+9,w-6):post(x,c-4,z,h)
    roof(19.95)
    slab('顶层封板',wings[-1],19.95)
    for ra,rb,rc,rd,zc,zd in [(a,b,c,d,21.8,20.36),(a-2,w,step,c,20.45,22.95)]:
        def topval(t):return zc+(zd-zc)*(t-rc)/(rd-rc)
        slope('错坡屋面',[(rc,zc),(rd,zd)],ra-.80,rb)
        for x in (ra,rb-.30):edge('山尖墙',[(rc,zc-.24),(rd,zd-.24)],x,x+.30,19.95)
        for y in (rc,rd-.3):prism('封檐墙',rect(ra+.3,rb-.3,y,y+.3),19.95,lambda a,b:topval(b)-.24)
# 折廊的几何边界扣掉三个相交翼，转角用三角形扩宽收口。
region('S04')
mx=-56*k;my=-85*k;ey=-212*k;ex=72*k
line=LineString([(mx,Y0),(mx,my),(ex,ey)])
endblock=rect(ex-4.4,ex+4.4,ey-4.4,ey+4.4)
path=line.buffer(4*k,cap_style=2,join_style=2)
for i,(a,b,c,d) in enumerate(feet):
    if i>0:path=union_all([path,Polygon([(b-.1,c),(b-.1,d),(-141*k-d+.1,d),(-141*k-c+.1,c)])])
path=(path-union_all(wings+[endblock])).simplify(.001)
yy=-49*k
passage=rect(mx-4,mx+4,yy-4,yy+4)
for i,(z,z1) in enumerate(zip(T,T[1:]),1):
    level(i,z)
    sh=path
    if i==1:sh=sh-passage
    if i==2:
        sh=sh-rect(mx-4,mx+4,yy-10,yy+10)
        for a,b,l,r in [(-10,-4,4.35,5.18),(-4,4,5.18,5.18),(4,10,5.18,4.35)]:
            slope('车口折板',[(yy+a,l),(yy+b,r)],mx-4*k,mx+4*k,col='板',t=.58 if l==r else .23)
    slab('折廊楼板',sh,z,.45 if i==1 else .23)
    for a in lin(0,line.length,ceil(line.length/5.25)):
        center=line.interpolate(a)
        r=np.array(line.interpolate(a+.1).coords[0])-np.array(line.interpolate(max(0,a-.1)).coords[0])
        if np.linalg.norm(r)<.01:continue
        normal=np.array([-r[1],r[0]])/np.linalg.norm(r)
        for sg in [-1,1]:
            x,y=np.array(center.coords[0])+normal*sg*2.39
            if not path.contains(rect(x-.28,x+.28,y-.28,y+.28)):continue
            if abs(y-yy)<10.5 and abs(x-mx)<4 and i<=2:continue
            post(x,y,z,z1-.23)
    if i<=2:
        for sg in [-1,1]:
            for side in [-1,1]:
                xx=mx+sg*2.48; y=yy+side*4.45
                q=lambda a,b:5.18-.83*(abs(b-yy)-4)/6
                prism('车口边柱',rect(xx-.32,xx+.32,y-.42,y+.42),.45 if i==1 else q,(lambda a,b:q(a,b)-.23) if i==1 else 8.02)
    for j,(a,b,c,d) in enumerate(feet[1:]):
        for y in lin(c+1.1,d-1,4):
            for x in np.arange(b+1, -141*k-y-3.3,5.2):
                if path.contains(rect(x-.3,x+.3,y-.3,y+.3)):post(x,y,z,z1-.23)
roof(19.95)
slab('折廊顶板',path,19.95,.23,'顶')
prism('矮墙',(path-path.buffer(-.18,join_style=2))-rect(mx-4,mx+4,Y0-.9,Y0+.2),19.95,20.65)
region('S05')
for i,(z,z1) in enumerate(zip(T,T[1:]),1):
    level(i,z)
    slab('端塔楼板',endblock,z,.45 if i==1 else .23)
    for x in (ex-4.4,ex+4.1):
        wall('端塔侧墙',ey-4.4,ey+4.4,x,.30,z,z1-.23,[(ey+2.15,2.6,0,2.70)] if x<ex else [(ey+dt,.80,.45,3) for dt in (-1.5,0,1.5)],'X')
    for y in (ey-4.4,ey+4.1):wall('塔正墙',ex-4.1,ex+4.1,y,.30,z,z1-.23,[(ex-2,2.6,0,2.7)] if y>ey else [(ex+dt,.8,.45,3) for dt in (-1.5,0,1.5)])
roof(19.95)
slab('塔顶基板',endblock,19.95)
parapet(endblock,19.95,6.15,.30,'局部高起')
slab('塔冠',endblock.buffer(.28,join_style=2),26.4,.30,'顶')
# 体育馆。沿长边为局部 x，八角轮廓对应斜放后四角削切。
region('H01',38.5*k,-114.5*k,-45)
hl=43.3;hw=18.15
def chamfer(l,w,r):
    return Polygon([(-l,-w+r),(-l+r,-w),(l-r,-w),(l,-w+r),(l,w-r),(l-r,w),(-l+r,w),(-l,w-r)])
outline=chamfer(hl,hw,10)
lower=outline.buffer(-1.4,join_style=2)
pool=rect(-23.75,23.75,-7.75,7.75)
level('B1',-1.65)
slab('池底',pool.buffer(.3,join_style=2),-1.65,.32)
prism('池壁',pool.buffer(.30,join_style=2)-pool,-1.65,.14)
slab('池面控制',pool,.35,.04,'水')
level(1,.45)
slab('池岸楼板',lower-pool,.45,.31)
# 将每条立面边展开开洞，截到角点接缝。
def shellwall(tag,outline,z,h,upper=False):
    global origin,u,v
    orig,uu,vv=origin.copy(),u.copy(),v.copy()
    coords=list(orient_polygons(outline).exterior.coords)
    for a,b in zip(coords,coords[1:]):
        dx=b[0]-a[0];dy=b[1]-a[1];length=hypot(dx,dy)
        origin=orig+a[0]*uu+a[1]*vv;u=(dx*uu+dy*vv)/length;v=(-dy*uu+dx*vv)/length
        count=max(1,round(length/6.4))
        if upper:
            holes=[(x+dt,.80,1.7 if j%3==1 else .95,6.0 if j%3==1 else 7.9) for j,x in enumerate(mid(.8,length-.8,count)) for dt in (-.81,.81)]
        else:
            holes=[(x,(length-1.4)/count-.65,0 if j==count//2 else .55,5.65) for j,x in enumerate(mid(.7,length-.7,count))]
        wall(tag,.15,length-.15,0,.3,z,h,holes)
    origin,u,v=orig,uu,vv
    
    # 角点垂直收口
    for ii,(x,y) in enumerate(coords[:-1]):
        aa=np.array(coords[ii-1 if ii else -2]);bb=np.array(coords[ii+1]);o=np.array([x,y])
        vec=aa-o;vec=vec/np.linalg.norm(vec);vec2=bb-o;vec2=vec2/np.linalg.norm(vec2)
        sh=Polygon([o,o+vec*.15,o+vec*.15+np.array([vec[1],-vec[0]])*.3,o+vec2*.15+np.array([-vec2[1],vec2[0]])*.3,o+vec2*.15])
        prism('转角封墙',sh,z,h)
shellwall('退进柱廊',lower,.45,7.02)
for x in lin(-31,31,10):
    for y in [-15.8,15.8]:post(x,y,.45,6.08,.85)
    B('球场底梁',x-.30,x+.30,-16.40,16.40,6.08,7.02,'梁')
for x in (-32,32):wall('池厅分隔',-12.8,12.8,x-.10,.2,.45,7.02,[(t,2.1,0,2.7) for t in [-9,0,9]],'X','内')
for x in (-15,15):flight('入馆踏步',-hw+1.4-.60,x-3,6,0,.45,3,axis='X',base=0)
level(2,7.6)
for sg in [-1,1]:
    stairwell(32.52*sg,-1.875,.45,7.15,23,sg)
upperplate=outline-rect(32.52,41.22,-1.875,1.875)-rect(-41.22,-32.52,-1.875,1.875)
slab('球场楼板',upperplate,7.6,.58)
shellwall('上馆窄窗墙',outline,7.60,18,True)
for x in lin(-31,31,10):
    for y in [-17.35,17.35]:post(x,y,7.6,18,.78)
    B('跨厅顶梁',x-.28,x+.28,-17.8,17.8,18,18.98,'梁')
    for y in [-17.15,17.15]:prism('顶托',rect(x-.24,x+.24,y-.275,y+.275),18.98,lambda a,b:19.14+1.14*(abs(b)-.18)/19.72,'梁')
level('M',12.8)
for sign in [-1,1]:
    a,b=sorted([sign*35,sign*40])
    slab('端部夹台',rect(a,b,-10.6,10.6),12.8)
    for x in [a+.5,b-.5]:
        for y in [-9,-3,3,9]:post(x,y,7.6,12.57)
roof(18)
big=outline.buffer(1.75,join_style=2)
for sign in [-1,1]:
    sh=big.intersection(rect(-48,48,.18,22) if sign>0 else rect(-48,48,-22,-.18))
    def ht(x,y):return 19.46+1.14*(abs(y)-.18)/(19.90-.18)
    prism('双片折顶',sh,lambda x,y:ht(x,y)-.32,ht,'顶')
    strip=(outline-outline.buffer(-.26,join_style=2)).intersection(sh)
    prism('檐下封墙',strip,18,lambda x,y:ht(x,y)-.32)
B('中央沟',-hl-1.75,hl+1.75,-.18,.18,19.12,19.30,'梁')
