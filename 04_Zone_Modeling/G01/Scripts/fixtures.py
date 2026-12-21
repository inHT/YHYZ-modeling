"""随大门的固定设施与可拆陈设。花木只表现建筑遮挡和种植槽占位。"""
level('FX',0)
def crown(n,x,y,z,rx,ry,ht,c):
 # 延用三院的种植体量，依据两张街照调节轮廓起伏。
 vv=[];ff=[];ns=13
 dev=[rng.uniform(.89,1.1) for t in range(ns)]
 ph=rng.random()*tau
 for k,(f,rr) in enumerate([(0,.37),(.14,.85),(.41,1),(.77,.94),(.93,.76),(1,.34)]):
    for i in range(ns):
        an=ph+tau*i/ns;sc=rr*dev[i]*rng.uniform(.934,1.075)
        vv.append((x+rx*cos(an)*sc,y+ry*sin(an)*sc,z+ht*(f+(rng.uniform(-.064,.056) if k not in (0,5) else 0))))
        if k:
            ii=k*ns+i;jj=k*ns+(i+1)%ns
            ff.extend([[ii-ns,jj-ns,jj],[jj,ii,ii-ns]])
 ff.extend([list(range(ns))[::-1],list(range(5*ns,6*ns))]);add(n,vv,ff,c)
for yy in [-13.59,-10.807]:
 for xx in np.linspace(sx-5.88,sx+5.88,25):crown('石前色带',xx,yy,.29,.322,.26,rng.uniform(.31,.466),'紫叶')
for xx in np.linspace(wx-5.62,wx+5.62,34):
 crown('矮花带'+str(int(xx<wx)),xx,-7.265,.423,.23,.34,rng.uniform(.133,.226),'花叶' if xx<wx else '紫叶')
# 两端低台花池，使用独立种植体量，不向街道范围延伸。
for sg in [-1,1]:
 bed=pad(15.47*sg,-4.65,11.7,2.68)-outer-affinity.scale(outer,-1,1,origin=(0,0))
 bed=bed.buffer(-.045,join_style=2)
 prism('台池基座',bed,h,.91,'面')
 prism('台池压顶',bed-bed.buffer(-.133,join_style=2),.91,1.024,'石')
 prism('台池种植面',bed.buffer(-.133,join_style=2),.91,.959,'砂缝')
 for kk,x0 in enumerate(np.linspace(10.46,20.37,12)):
    y0=(max(fold(x0)-.34,-5.94)-5.94)*.5
    dep=min(.95,5.94+y0-.18);rad=min(.69,dep*1.47)
    if rad<.12:continue
    crown('侧池冠幅'+str(int(kk%3==0)),sg*x0,y0,.959,rad,dep,min(rng.uniform(1.76,2.56),dep*3.6),'冬青' if kk%3 else '柏')
    crown('前缘修剪',sg*x0,y0-dep*.51,.959,.45,dep*.44,min(.74+rng.random()*.59,dep*2.3),'黄杨')
# P016 / 017 石球与镶条木花箱交错。
for ii,xx in enumerate([8.61,11.31,14.01,16.71,19.41,22.11,-7.48,-22.2]):
 yy=-10 if xx>0 else -9.29
 profile('球座',xx,yy,[(h,.32),(.083,.32),(.1,.296),(.135,.273),(.157,.186)],'花岗')
 profile('石球',xx,yy,[(.408+.285*sin(t),.285*cos(t)) for t in np.linspace(math.asin((.157-.408)/.285),1.545,17)],'浅灰')
 plan['设施'].append(['石球',xx,yy,.408+.285*sin(1.545)])
for xx in [9.96,12.66,15.36,18.06,20.76,-9.26]:
 yy=-10 if xx>0 else -9.29
 trim('箱脚',xx,yy,h,1.328,.576,.067,'炭')
 trim('木箱衬板',xx,yy,.095,1.36,.582,.606,'棕')
 for j in [-1,1]:
    for k,xt in enumerate(mid(xx-.72,xx+.72,14)):trim('排木'+str(k%2),xt,yy+j*.314,.095,.095,.046,.65,'橡木' if k%2 else '棕木')
    for yt in mid(yy-.291,yy+.291,6):trim('端木',xx+j*.701,yt,.095,.042,.09,.65,'棕木')
 for k,xt in enumerate(mid(xx-.61,xx+.61,5)):crown('箱植'+str(k%2),xt,yy,.701,.176,.243,rng.uniform(.24,.4),'柏' if k%2 else '冬青')
 plan['设施'].append(['木箱衬板',xx,yy,.701])
level('BS',0)
# 门口两侧收拢的伸缩门。滚轮对应原地面，中心车道留净。
for sg in [-1,1]:
 for xx in [-7.28,-5.01]:
    tx=sg*7.43
    pole('护柱座',tx,xx,h,.093,.128,'嵌')
    pole('护柱',tx,xx,.093,1.012,.078,'炭')
    pole('护柱圆环',tx,xx,1.012,1.092,.078,'钢')
    pole('护柱顶',tx,xx,1.092,1.13,.078,'炭')
 yy=3.77
 trim('驱动底',sg*7.36,yy,h,.49,.61,.146,'铁')
 trim('驱动立柜',sg*7.36,yy,.174,.425,.499,1.244,'钢')
 trim('驱动面',sg*7.36,yy-.271,.614,.389,.043,.691,'墨')
 trim('驱动帽',sg*7.36,yy,1.418,.464,.534,.054,'炭')
 xs=sg*np.linspace(7.691,8.95,8)
 for k,xt in enumerate(xs):
    trim('门扇底脚',xt,yy,.168,.085,.546,.083,'铁')
    trim('门扇帽',xt,yy,1.354,.078,.49,.056,'钢')
    for sy0 in [-1,1]:
        trim('伸缩骨',xt,yy+sy0*.212,.251,.054,.06,1.103,'饰')
        if k%2==0 or k==7:rod('滚轮',(xt,yy+sy0*.18,.098),(xt,yy+sy0*.25,.098),.07,'墨')
        if k%2==0:
            for a0 in [-1,1]:
                y0=yy+sy0*(.151+.015*a0)
                rod('门剪撑',(xt,y0,.839-.489*a0),(xs[k+1],y0,.839+.489*a0),.015,'机',10)
            for x0 in [xt,xs[k+1]]:
                for z0 in [.35,1.328]:
                    rod('剪撑轴',(x0,yy+sy0*.125,z0),(x0,yy+sy0*.213,z0),.012,'钢',10)
 trim('门扇固定座',sg*9.098,yy,.28,.104,.285,.984,'嵌')
 trim('门扇收口',sg*9.0115,yy,.722,.069,.455,.078,'炭')
# P104 临街檐下两只挂灯。两个灯座对准竖肋中心，拆分独立集合。
level('LN',0)
for xx in [-4.35,4.35]:
 yy=-4.709
 pole('吊座',xx,yy,7.096,7.212,.119,'古铜')
 pole('吊线',xx,yy,6.871,7.096,.015,'铁')
 pole('灯冠',xx,yy,6.765,6.871,.204,'古铜')
 # 铜色纵骨沿灯身分片，内侧与红罩共用相邻两条经线。
 tt=np.linspace(-math.asin(.424/.459),math.asin(.424/.459),17)
 vv=[];ff=[];steps=96
 for it,t in enumerate(tt):
    for kk in range(24):
        for a0 in [-.018,.018,.091,.171]:
            angle=tau*kk/24+a0
            vv.append((xx+.635*cos(t)*cos(angle),yy+.635*cos(t)*sin(angle),6.341+.459*sin(t)))
            j=len(vv)-1;jn=it*steps+(j+1)%steps
            if it:ff.append([j-steps,jn-steps,jn,j])
 ff.extend([list(range(steps))[::-1],list(range(len(vv)-steps,len(vv)))])
 add('灯身',vv,ff,'灯红')
 for kk in range(24):
    vb=[];fb=[]
    for it,t in enumerate(tt):
        for radius,offset in [(.635,-.018),(.65,-.009),(.65,.009),(.635,.018)]:
            angle=tau*kk/24+offset
            vb.append((xx+radius*cos(t)*cos(angle),yy+radius*cos(t)*sin(angle),6.341+.459*sin(t)))
            j=len(vb)-1;jn=it*4+(j+1)%4
            if it:fb.append([j-4,jn-4,jn,j])
    fb.extend([[3,2,1,0],list(range(len(vb)-4,len(vb)))])
    add('灯笼骨',vb,fb,'红印')
 pole('灯托',xx,yy,5.842,5.917,.20,'古铜')
 pole('流苏座',xx,yy,5.776,5.842,.064,'标金')
 for j in range(9):
    theta=tau*j/9
    pole('流苏',xx+.045*cos(theta),yy+.045*sin(theta),5.478+(j%2)*.016,5.776,.012,'灯红',10)
 plan['灯笼'].append([xx,yy,5.478])
