"""沿街平梁、前庭对景、折檐图书馆、低厅和带棚看台。"""
region('G01',-159*k,-39*k,-45)
level('EN',0)
for sg in [-1,1]:
    a,b=sorted([sg*16.0,sg*25])
    sh=rect(a,b,-4.65,4.65)
    slab('侧体基座',sh,.45,.45)
    wall('门架侧体',a,b,-4.65,.32,.45,12.30,[(sg*20.5,3.6,.95,2.1)])
    wall('门架侧体',a,b,4.33,.32,.45,12.30,[(sg*20.5,2.1,0,2.7)])
    for x in [a,b-.32]:wall('侧墙',-4.33,4.33,x,.32,.45,12.30,[(0,2.9,.85,2.1)],'X')
    slab('门架压顶',sh,12.6,.3,'顶')
    for y in (-2.1,2.1):post(sg*10.5,y,0,7.2,.82,1.06,'门柱')
    flight('侧台踏步',4.65+.6,sg*20.5-1.5,3,0,.45,3,axis='X',sg=-1,base=0)
B('门额',-16,16,-3.05,3.05,7.54,11.10,'拱')
for y in (-2.25,2.25):B('门梁',-16,16,y-.42,y+.42,7.2,7.54,'梁')
# 图书馆宽弧与阅读条。整层楼板只到高条边界，门厅上空另留洞。
region('L01')
west=-194*k; east=-167*k; face=-159*k
lo=-k;hi=124*k
deck=rect(west,east,lo,hi)
porch=rect(east,face,ym-18,ym+18)
level('EN',1.35)
slab('大阶平台',rect(east,face+3.6,ym-18,ym+18),1.35,1.35)
flight('前庭大阶',face+6,ym-17.8,35.6,0,1.35,9,sg=-1,base=0)
d=arch(face-1,ym,1.35,24,4.80,.65,.98,7.68)
for sign in [-1,1]:
    for l in [d+.46,15,17.55]:post(face-.52,ym+sign*l,1.35,7.68,.94,.82,'拱脚')
    for a in [ym+sign*17.85]:
        B('门厅侧墙',east,face-1,a-.15,a+.15,1.35,7.68)
B('横额',face-.45,face,ym-18,ym+18,7.68,11.10)
slab('出挑顶板',rect(east,face-.45,ym-18,ym+18),8.05,.37)
for sign in [-1,1]:
    B('横额侧翼',east,face-.45,ym+sign*17.78-.22,ym+sign*17.78+.22,8.05,11.1)
slab('前框压顶',porch,11.34,.24,'顶')
for i,(z,z1) in enumerate(zip(L,L[1:]),1):
    level(i,z)
    plate=deck
    if i==2:plate-=rect(east-10,east+.1,ym-13,ym+13)
    for yy in [lo+6,hi-10]:
        if i>1:plate-=rect(west+3.3,west+11.1,yy,yy+3.75)
        if i<4:
            if i==1:
                flight('通高首跑',west+3.3,yy,1.8,z,2.925,20)
                flight('通高返跑',west+9,yy+1.95,1.8,z+2.925,2.925,20,sg=-1)
                slab('半层平台',rect(west+9,west+11.1,yy,yy+3.75),z+2.925)
            else:stairwell(west+3.3,yy,z,3.9,13)
    slab('阅读楼板',plate,z,1.35 if i==1 else .23)
    h=z1-.23
    for x in [west+2,west+12.6]:
        for y in lin(lo+1.4,hi-1.4,13):
            if i==2 and x>east-10 and abs(y-ym)<13:continue
            post(x,y,z,h,.58)
    for yy in [lo,hi-.3]:
        holes=[(west+6.5+1.55*t,.80,.45,3) for t in range(5)]
        if yy>lo and i==1:holes+=[(-181*k,3.25,0,3)]
        wall('端部外墙',west,east,yy,.3,z,h,holes)
    westholes=[(ym,10,0,4),(ym-26,2.5,0,2.7),(ym+26,2.5,0,2.7)] if i==1 else [(m,3.2,1.1,1.8) for m in mid(lo+1,hi-1,14)]
    wall('西侧内外墙',lo+.3,hi-.3,west,.3,z,h,westholes,'X')
    for a,b in [(lo+.3,ym-18),(ym+18,hi-.3)]:
        holes=[(q,1.05,.55,min(4.1,h-z-.8)) for q in mid(a+.6,b-.6,12)]
        wall('前庭竖窗墙',a,b,east-.3,.30,z,h,holes,'X')
    if i>2:wall('门厅上带窗墙',ym-18,ym+18,east-.3,.30,z,h,[(q,5.1,.93,1.32 if i==3 else 2.25) for q in mid(ym-18,ym+18,6)],'X')
    else:
        for y in [ym-16.5,ym-13.7,ym+13.7,ym+16.5]:post(east-.52,y,z,h,.86)
    for y in [lo+13,hi-13]:wall('分区墙',west+.30,east-.3,y,.15,z,h,[(west+5,2.1,0,2.7),(east-4,2.1,0,2.7)],col='内')
roof(18.90)
slab('顶层封板',deck,18.90)
profile=[(lo-1,19.47),(ym-19,20.09),(ym,21.60),(ym+19,20.09),(hi+1,19.47)]
slope('折檐',profile,west-.85,east+2.5,t=.30)
for x in [west,east-.30]:
    edge('折檐封墙',[(a,b-.30) for a,b in profile],x,x+.30,18.90)
for y in [lo,hi-.3]:prism('檐端',rect(west+.3,east-.3,y,y+.30),18.90,lambda a,b:np.interp(b,*zip(*profile))-.30)
region('L02')
ol=Polygon([(west,7*k),(-209*k,7*k),(-236*k,34*k),(-236*k,90*k),(-209*k,116*k),(west,116*k)])
level('B1',-1.95)
pit=rect(-230*k,west-4,ym-14,ym+14)
slab('下沉底板',pit,-1.95,.40)
prism('下沉挡墙',pit.buffer(.32,join_style=2)-pit,-2.35,1.12)
B('舞台',-230*k,-230*k+5,ym-11,ym+11,-1.95,-1.2,'阶')
flight('阶梯席基座',west-4-16.8,ym-11,22,-1.95,3.30,11,1.68,base=-1.95)
for dy in [-14,11]:flight('厅侧梯段',west-4-6.3,ym+dy,3,-1.95,3.3,22,base=-1.95)
level(1,1.35)
slab('环厅平台',ol-pit,1.35)
shell=(ol-ol.buffer(-.30,join_style=2))-rect(west-.31,west+1,-1,100)
for z,h in [(1.35,4.05),(4.05,7.2),(7.2,11.07)]:
    cut=rect(-180,-169,ym-1.1,ym+1.1) if z==1.35 else Polygon()
    if z==7.2:
        cut=union_all([rect(-180,-169,y-.60,y+.60) for y in mid(26,64,14)])
    prism('折角外墙',shell-cut,z,h)
for y in [ym-18,ym+18]:
    wall('厅侧分隔',-234*k,west,y,.2,1.35,11.07,[(west-3,2.1,0,2.7)],col='内')
    slab('侧台夹层',ol.intersection(rect(-164,west,y-5 if y<ym else y+.2,y if y<ym else y+5.2)),7.2)
for yy in lin(ym-12,ym+12,4):
    B('跨厅主梁',-236*k+.30,west,yy-.25,yy+.25,9.82,11.07,'梁')
roof(11.3)
slab('低厅屋盖',ol,11.3,.23,'顶')
parapet(ol,11.3)
# 看台后部房间、中央通道、坡阶、折棚。
region('F01')
fa=48*k; fb=fa+5.42; fd=fb+9.9; fy=-28*k; gy=150*k
level(1,.45)
slab('附房底板',rect(fa,fb,fy,gy),.45,.45)
holes=[]
for j,y in enumerate(mid(fy,gy,22)):
    holes.append((y,2.10 if j%3==1 else 2.7,0 if j%3==1 else .9,2.7 if j%3==1 else 2.1))
    if j%3==1:flight('路侧踏步',fa-.6,y-1.25,2.5,0,.45,3,base=0)
wall('附房外墙',fy,gy,fa,.30,.45,4.85,holes,'X')
B('附房后墙',fb-.3,fb,fy,gy,.45,4.85)
for y in lin(fy+.12,gy-.12,11):
    B('附房分隔',fa+.3,fb-.3,y-.12,y+.12,.45,4.85,'内')
level('PL',5.65)
slab('看台平台',rect(fa,fb,fy,gy),5.65,.80)
walk=lin(fy+1.25,gy-1.25,6)
for y in walk:flight('场边阶梯',fd,y-1.2,2.4,0,5.65,34,.3,sg=-1,base=0)
for a,b in zip(walk,walk[1:]):
    flight('看台阶座',fd,a+1.2,b-a-2.4,0,5.65,12,.9,sg=-1,base=0,col='板')
roof(14.4)
# 棚片连续起伏，后低前高。柱间上弦沿谷线布置。
w=lin(fy,gy,12)
for y in w:
    prism('背柱',rect(fa+2.21,fa+2.79,y-.20,y+.20),5.65,lambda x,b:10.64+1.4*(x-fa+.85)/(fd-fa+2.15))
    edgepts=[(fa-.85,11.2),(fd+1.3,12.6)]
    slope('挑梁',edgepts,y-.20,y+.20,'Y','梁',.56)
    slope('斜撑',[(fa+2.8,8.65),(fa+7.7,10.64+1.4*8.55/(fd-fa+2.15))],y-.16,y+.16,'Y','梁',.37)
for a,b in zip(w,w[1:]):
    for j,(y1,y2) in enumerate([(a,(a+b)/2),((a+b)/2,b)]):
        def fold(x,y):
            return 11.36+1.40*(x-(fa-.85))/(fd+1.3-fa+.85)+1.64*((y-y1) if not j else (y2-y))/(y2-y1)
        prism('连续折棚',rect(fa-.85,fd+1.3,y1,y2),lambda x,y:fold(x,y)-.16,fold,'棚')
