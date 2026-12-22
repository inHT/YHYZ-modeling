"""景观岛边界完全从铺装中扣出。灰石边与植土相接，在种植地内为展窗和树穴留位。"""
level('GD',0)
for j,q in enumerate(gardens):
 inside=q.buffer(-.136,join_style=2)
 prism('岛沿%02d'%j,q-inside,0,.188,'花岗')
 prism('岛土%02d'%j,inside,0,.145,'草')

# 树阵主干、骨干枝、枝梢和不等径树冠均为真实闭合网格；试光另复用 T07 的逐叶细化思路。
level('PL',0)
plan['冠幅']=[];plan['丛植']=[]
def tapered(n,a,b,r0,r1):
 co=np.array(b)-a;t=co/np.linalg.norm(co)
 u=np.cross(t,[0,0,1] if abs(t[2])<.97 else [0,1,0]);u/=np.linalg.norm(u)
 v=np.cross(t,u)
 ring0=np.array([u*cos(phi)+v*sin(phi) for phi in mid(0,tau,8 if r1>.03 else 6)])
 loft(n,[a+ring0*r0,b+ring0*r1],'树皮')
def tuft(n,center,dims,color,gen,dense=False):
 rr=gen.uniform
 phi0=rr(0,tau);rings=[];N=12 if dense else 8
 for theta in ([-1.42,-.98,-.54,0,.53,1.05,1.41] if dense else [-1.445,-.79,.12,.83,1.42]):
    arr=[]
    for phi in mid(phi0,phi0+tau,N):
        r0=rr(.79,1.164)*cos(theta)
        arr.append(center+np.array(dims)*[cos(phi)*r0,sin(phi)*r0,sin(theta)+rr(-.074,.074)*cos(theta)*(abs(theta)<1.4)])
    rings.append(arr)
 loft(n,rings,color)
def grow(tag,x,y,z,var,side):
 rng=random.Random(1717+var);rr=rng.uniform
 height=rr(7.04,8.24) if not side else rr(5.32,6.9)
 root=np.array([x,y,z]);base=.173 if not side else .116
 twig=tag+'分枝';branch=tag+'主杈'
 pts=[root]
 low=max(height*.328,2.87 if tag=='园11' else 0)
 for jj in range(1,15):
    pts.append(np.array([x+rr(-.057,.057)+.076*jj/14,y+rr(-.094,.094),z+(low if jj==1 else low+(height-low)*(jj-1)/14)]))
 radii=[base*1.25]+list(lin(base*.853,.047,14)[1:])
 sections=[]
 for j,(v,rad) in enumerate(zip(pts,radii)):
    sections.append(v+np.array([(rad*cos(t),rad*sin(t),0) for t in mid(0,tau,13)]))
 loft(tag+'主干',sections,'树皮')
 phi=rr(0,tau)
 for j in range(1,13):
    frac=(j-1)/11;phi+=rr(2.15,2.74)
    size=rr(1.36,1.84)*(1-frac**2*.63)*(1 if not side else .90)
    origin=pts[j]
    tip=origin+np.array([cos(phi)*size,sin(phi)*size,rr(.81,1.61)*(1-.55*frac)])
    crotch=origin*.48+tip*.52+np.array([rr(-.18,.18),rr(-.17,.17),-.125])
    tapered(branch,origin,crotch,.068-frac*.034,.047-frac*.023)
    tapered(twig,crotch,tip,.044-frac*.021,.017)
    for kk in [-1,0,1]:
        if kk:
            q=phi+kk*rr(.52,1.15)
            end=crotch+np.array([size*.41*cos(q),size*.41*sin(q),rr(.69,1.125)])
            tapered(twig,crotch,end,.03,.011)
        else:end=tip
        c=rng.choice(['绿荫','叶','松'] if j<5 else ['叶','叶亮','叶','绿荫'])
        dims=[rr(.491,.865),rr(.532,.778),rr(.683,1.089)]
        co=end+[0,0,.151]
        tuft(tag+'枝叶'+c,co,dims,c,rng,True)
        plan['冠幅'].append([*co,*dims,c,tag])
 plan['植穴'].append([x,y,z,tag,var])
for j,(x,y) in enumerate(pool):grow('乔%02d'%j,x,y,.325,j%5,False)
plan0=[(-102.5,4.26),(-100.88,10.76),(-94.66,6.3),(-82.13,-14.6),(-77.41,-11.41),(-77.53,-5.11),(-101.64,80.03),(-101.66,87.64),(-94.56,83.02),(-90.30,92.526),(-85.10,86.84),(-78.445,92.715),(-59.8,8.61),(-60.02,15.52),(-59.97,23.11),(-59.99,66.06),(-60.32,72.38),(-59.846,79.14)]
for j,(xx,yy) in enumerate(plan0):
 assert any(u.buffer(-.25).contains(Point(xx,yy)) for u in gardens),(j,xx,yy)
 grow('园%02d'%j,xx,yy,.145,5+j%4,True)
level('GD',0)
# 低矮弧形色带和灌木球不遮挡窗格、亭间通道及铭文。
avoid=union_all([Point(x,y).buffer(.34) for x,y in plan0]+[move(pad(0,0,n*3.04+1.45,.56),x,y,a) for x,y,a,n in plan['展窗']])
rng=random.Random(68001)
for j,q in enumerate(gardens):
    shape=q.buffer(-.34)
    part=shape-shape.buffer(-.78)-avoid
    for k,sec in enumerate(get_parts(part)):
        if sec.area<.11:continue
        c='紫叶' if (j+k)%3==1 else '冬青'
        prism('低篱'+c,sec,.145,.418,c)
        plan['丛植'].append([list(sec.exterior.coords),[list(ring.coords) for ring in sec.interiors],.418,c])
    lo,bot,hi,top=q.bounds
    planted=[]
    for k in range(66):
        x=rng.uniform(lo,hi);y=rng.uniform(bot,top);pt=Point(x,y)
        size=rng.uniform(.42,.94)
        if not shape.contains(pt) or pt.distance(avoid)<size*.77 or any(pt.distance(f)<size*1.42 for f in planted):continue
        planted.append(pt)
        c=rng.choice(['冬青','黄杨','叶','紫叶'])
        z=.145+size*.457
        tuft('灌丛'+c,np.array([x,y,z]),[size,size*.89,size*.469],c,rng,True)
        plan['冠幅'].append([x,y,z,size,size*.89,size*.469,c,'丛'])
level('FL',0)
# 校门的花槽保留可换花色，叶团和花球沿两侧错排。
def bloom():
 for i,xx in enumerate(mid(-5.12,5.12,46)):
    for side in [-1,1]:
        yy=side*rng.uniform(.23,.312)
        if abs(xx)>4.9:yy*=.55
        c=rng.choice(['棚','黄','花红','花叶','紫叶'])
        tuft('槽叶',np.array([xx,yy,.589]),[.163,.165,.122],'冬青',rng)
        tuft('花序'+c,np.array([xx+.018,yy,.705]),[.092,.086,.072],c,rng)
rotateparts(bloom,(-95.265,-7.665),225)
