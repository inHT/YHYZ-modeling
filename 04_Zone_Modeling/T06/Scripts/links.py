"""南北三层西廊。保留 03 柱网及联系廊板的实际边界，用同截面的板端退让做独立伸缩缝。"""
def arms(y0,y1):
 return rect(A,A+5.10,y0,y1)|rect(A,X,y0+3,y1-3)
turn=A+5.1
west=A+.91;east=X-.91
def fence(n,aa,bb,c,z,along='X',seat=True):
 if along=='X':
    def beam(title,q1,q2,w,u,v,col):
        B(n+title,q1,q2,c-w/2,c+w/2,z+u,z+v,col)
 else:
    def beam(title,q1,q2,w,u,v,col):
        B(n+title,c-w/2,c+w/2,q1,q2,z+u,z+v,col)
 if seat:beam('下槛',aa,bb,.16,0,.65,'栏')
 beam('压座',aa,bb,.13,.65,.687,'钢')
 beam('扶手',aa,bb,.048,1.25,1.3,'铁')
 for q in mid(aa,bb,ceil((bb-aa)/.119)):
    beam('立杆',q-.012,q+.012,.035,.687,1.25,'铁')
def coping(outline):
 # 靠教学楼端的压顶沿交界截齐，给主楼立面留空。
 w=outline.buffer(.03,join_style=2)-outline.buffer(-.21,join_style=2)
 y0,y1=outline.bounds[1],outline.bounds[3]
 prism('折廊压顶',w&rect(A-1,X+1,y0,y1),12.63,12.688,'顶')
def shoe(n,x1,x2,y1,y2,z,h):
 B(n+'填缝',x1,x2,y1,y2,z-h,z-.018,'底')
 B(n+'盖板',x1,x2,y1,y2,z-.018,z,'钢')
# 在原主板边线内取 40 mm；不改主楼，不在邻区增添构件。
for i,z in enumerate(t[:3],1):
 f=f'F{i:02d}';level(i,z);head=t[i]-.23
 th=.45 if i==1 else .23
 replace('联系廊板',f=f)
 # 中厅两端的同层缝，保留 03 洞口轮廓及新下沉庭心。
 if i>1:replace('环廊楼板',f=f)
 else:
    del g.C['T06','F01',.45,'下沉庭框板','石']
 center=rect(A,E,a+.04,b-.04)-(hall if i>1 else hall.buffer(-.085,join_style=2))
 slab('环廊井板',center,z,th,'石')
 for j,(y0,y1) in enumerate([(a,a+.04),(b-.04,b)]):shoe('环廊LK1',A,E,y0,y1,z,th)
 for side,(y0,y1) in zip(('南','北'),gaps):
    l=y0+3;r=y1-3
    edge=lin(l+.45,r-.45,3)
    plate=arms(y0,y1)
    slab('联系廊端板',plate&rect(A,X,y0+.04,y1-.04),z,th,'石')
    for yy in (y0,y1-.04):shoe('连廊LK1',A,turn,yy,yy+.04,z,th)
    # 两端各三米收窄，所有返回栏杆沿板边闭合，朝主楼留出口。
    if i>1:
        fence(side+'西面',l,r,west,z,'Y',False)
        fence(side+'东面',l,r,east,z,'Y',False)
        for u,v in [(y0,l),(r,y1)]:
            fence('端口外侧',u,v,west,z,'Y')
            fence('端口内侧',u,v,turn-.09,z,'Y')
        for yy in (l+.086,r-.086):
            fence(side+'折返',turn-.17,east-.09,yy,z)
    # 横跨处边梁落在侧向柱列并接墙。窄段保留上空净高。
    for x in (A+.43,A+4.65,X-.43):
        for u,v in zip(edge,edge[1:]):
            B(side+'纵梁',x-.275,x+.275,u+.275,v-.275,head-.36,head,'墙')
        if x<X-1:
            for u,v in [(y0,edge[0]-.275),(edge[-1]+.275,y1)]:
                B('接楼边梁',x-.275,x+.275,u,v,head-.36,head,'墙')
    for yy in edge:
        for u,v in [(A+.705,A+4.375),(A+4.925,X-.705)]:
            B(side+'横梁',u,v,yy-.275,yy+.275,head-.36,head,'墙')
    # 西面沿 P004 连续排屏，立柱和收窄处按跨定长。首层保留透光。
    B(side+'西框上缘',A,A+.155,y0,y1,head-.39,head,'墙')
    B(side+'西框下缘',A,A+.155,y0,y1,z,z+.28,'墙')
    spans=[y0]+edge+[y1]
    for j,(u,v) in enumerate(zip(spans,spans[1:])):
        blades(side+'SC1跨'+str(j+1),A+.006,u+.115,v-.115,z+.28,head-.39,.208)
        for aa,bb in [(u,u+.115),(v-.115,v)]:
            B(side+'白框竖带',A,A+.155,aa,bb,z+.28,head-.39,'墙')
    # 层间白带外挑，墙端齐平收口。
    B('廊外包边',A-.12,A,y0,y1,head-.39,t[i],'瓷')
    B('分层阴线',A-.123,A,y0,y1,head-.425,head-.39,'铁')
    # 室外廊顶顺长向铺暖色条片，按吊梁分段。尽端露出接楼框架。
    for j,(u,v) in enumerate(zip(edge,edge[1:])):
        B(side+'吊顶衬',A+.705,A+4.375,u+.275,v-.275,head-.379,head-.36,'底')
        for x in mid(A+.705,A+4.375,26):
            B(side+'吊顶格栅',x-.034,x+.034,u+.275,v-.275,head-.445,head-.379,'暖')
    # 朝院外挑端梁与侧边，和下方柱列对位。
    for u,v in [(l,l+.175),(r-.175,r)]:
        B('端梁回包',turn,X,u,v,head-.39,head,'墙')
    B('院侧边带',X-.155,X,l+.175,r-.175,head-.39,head,'墙')
    if i==1:
        c=(l+r)/2
        g.flight(side+'庭院下阶',X+.6,c-2.38,4.76,0,.45,3,sg=-1,base=0,col='铺')
        for j in [0,2]:
            u,v=edge[j]+.275,edge[j+1]-.275
            B(side+'坐沿',X-.705,X-.155,u,v,.45,.87,'基')
            B(side+'坐沿帽',X-.74,X-.12,u,v,.87,.92,'暖')
# 屋面横向 2% 找坡至两侧沟槽，围护包络不越 12.95。暗排只做集水端。
level('RF',12.15)
def falls(sh,x0,x1,y0,y1,n):
 midpoint=(x0+x1)/2
 for sig in [-1,1]:
    edge=x0 if sig<0 else x1
    channel=edge-sig*.17
    slabedge=sh&rect(*sorted([midpoint,channel]),y0,y1)
    prism(n+'找坡',slabedge,12.15,lambda x,y:12.184+.02*sig*(channel-x),'基')
    ditch=rect(*sorted([edge,channel]),y0,y1)&sh
    prism(n+'集水沟',ditch,12.15,12.165,'铁')
    for yc in np.arange(y0+1.20,y1-.3,5.9):
        grid=rect(*sorted([edge-sig*.01,channel+sig*.01]),yc-.125,yc+.125)&ditch
        prism(n+'沟箅',grid,12.165,12.174,'钢')
for y0,y1 in gaps:
 outline=arms(y0,y1);coping(outline)
 sh=outline.buffer(-.18,join_style=2)
 # 尽端槽接横向沟，低廊宽段在柱线变宽处独立分水。
 for u,v,x in [(y0+.18,y0+3.18,turn-.18),(y0+3.18,y1-3.18,X-.18),(y1-3.18,y1-.18,turn-.18)]:
    falls(sh,A+.18,x,u,v,'边廊')
foot=rect(A,E,a,b)
prism('门厅女儿墙',foot-foot.buffer(-.18,join_style=2),12.15,12.63,'墙')
prism('门厅压顶',(foot.buffer(.03,join_style=2)-foot.buffer(-.21,join_style=2))&rect(A-1,E+1,a,b),12.63,12.688,'顶')
curb=hall.buffer(.32)
prism('采光井环槽',curb.buffer(.16)-curb,12.15,12.168,'铁')
falls(foot.buffer(-.18,join_style=2)-curb.buffer(.16),A+.18,E-.18,a+.18,b-.18,'中庭')
# 前框压顶维持原上缘标高，薄檐内侧向后落坡。
replace('前框压顶')
level('EN',.45)
B('挑檐结构',F-.25,A,M-16.38,M+16.38,8.62,8.685,'顶')
frame=rect(F-.25,A,M-16.38,M+16.38)
prism('檐顶折边',frame-frame.buffer(-.16,join_style=2),8.685,8.85,'顶')
B('檐后排水槽',A-.35,A-.16,M-16.22,M+16.22,8.685,8.704,'铁')
prism('前檐缓坡',rect(F-.09,A-.35,M-16.22,M+16.22),8.685,lambda x,y:8.718+.02*(A-.35-x),'基')
