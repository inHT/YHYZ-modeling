"""环廊洞沿、分片栏板、下沉庭心和采光顶。原 03 楼板、翻边、基座和主次梁沿用。"""
from shapely.ops import substring
replace('环廊楼板',f='F01')
replace('采光顶包络',f='RF')
level(1,.45)
core=hall.buffer(-.085,join_style=2)
prism('下沉庭框板',rect(A,E,a,b)-core,0,.45,'石')
prism('庭心底盘',core,0,.09,'基')
prism('环沟内缘',core.buffer(-.115),.09,.115,'砂')
prism('环沟外缘',core-core.buffer(-.035),.09,.115,'基')
prism('内环踢脚',hall.buffer(.15,join_style=2)-core,.45,.51,'铁')
prism('内环基座',hall.buffer(.15,join_style=2)-core,.51,.81,'暖')
# P025 所见两处外翻式种植浅盘。按截面旋转，银边内唇下沉。
def bowl(n,x,y,r,h):
 prof=[(.001,.115),(.28,.115),(.285,.215),(.32,.30),(.42,.38),(.6,.45),(.79,.51),(.92,.57),(.983,.65),(1,.71),(1,.746),(.975,.765),(.947,.748),(.945,.715),(.001,.715)]
 def body(label,pairs,style):
    v=[];faces=[];cnt=80
    for rad,z in pairs:
        v.extend([[x+rad*r*cos(i*tau/cnt),y+rad*r*sin(i*tau/cnt),.115+(z-.115)*h] for i in range(cnt)])
    for j in range(len(pairs)):
        for i in range(cnt):
            nxt=(i+1)%cnt;k=j*cnt;k1=(j+1)%len(pairs)*cnt
            faces.append([k+i,k+nxt,k1+nxt,k1+i])
    g.C['T06','F01',.45,label,style].append((v,faces))
 body(n+'种植钵',prof,'钢')
 prism(n+'内胆',oval(x,y,r*.944,r*.944,80),.115+.60*h,.115+.65*h,'坪')
bowl('南',X+.28,Y-2.94,2.29,1.15)
bowl('北',X-.67,Y+2.88,1.82,.81)
# 洞边沿周长均分。立夹板和上轨各自闭合，玻璃厚 16 mm。
def loop(d):return hall.buffer(d,join_style=2)
def strip(n,d0,d1,z,h,m):
 prism(n,loop(d1)-loop(d0),z,h,m)
def glass(z):
 strip('RA2底槽',.042,.134,z,z+.07,'钢')
 path=LineString(loop(.088).exterior.coords)
 count=32; pitch=path.length/count
 for i in range(count):
    def part(n,distance,w,start,end,style):
        seg=substring(path,i*pitch+distance,(i+1)*pitch-distance)
        prism(n,seg.buffer(w/2,cap_style=2,join_style=2),start,end,style)
    part('RA2夹层',.024,.016,z+.07,ff+1.25,'玻')
    x,y=path.interpolate(i*pitch).coords[0]
    prism('RA2夹柱',oval(x,y,.021,.021,12),z+.07,ff+1.25,'钢')
 strip('RA2扶手',.064,.112,ff+1.25,ff+1.3,'钢')
def pickets(n,x,beg,end,base,cap):
 B(n+'底框',x-.034,x+.034,beg,end,base,base+.035,'铁')
 B(n+'扶手',x-.03,x+.03,beg,end,cap-.05,cap,'钢')
 for yy in mid(beg,end,ceil((end-beg)/.115)):
    B(n+'立杆',x-.018,x+.018,yy-.012,yy+.012,base+.035,cap-.05,'铁')
# 上层楼板下连续弧形挂边与吊顶。原柱脚占地从吊顶分片扣除。
sqx=[A+.6,E-.65];sqy=lin(a+.6,b-.6,3)
colshapes=[rect(x-.33,x+.33,y-.33,y+.33) for x in sqx for y in sqy]
rounds=[(X+5.85*cos(radians(i)),Y+8.36*sin(radians(i))) for i in np.arange(22.5,360,45)]
colshapes.extend(oval(x,y,.358,.358,40) for x,y in rounds)
# 分区切片留检修边框，减少重复细长几何。
for i,ff in enumerate(t[:3],1):
 level(i,ff)
 z=t[i]-.23
 if i>1:
    glass(ff+.23)
    pickets('前廊栏',A+.14,a,b,ff+.62,ff+1.3)
    B('内院栏座',E-.22,E-.05,a,b,ff,ff+.65,'栏')
    pickets('内院栏',E-.135,a,b,ff+.65,ff+1.30)
 else:
    glass(ff+.36)
    # 大阶在中间开间，保留两旁对院开口。
    g.flight('中院下阶',E+.6,40.6,6.4,0,.45,3,sg=-1,base=0,col='铺')
    for j in (0,2):
        h,k=sqy[j]+.325,sqy[j+1]-.325
        B('庭侧窗台',E-.48,E-.18,h,k,ff,ff+.33,'基')
        blades('庭侧SC1',E-.46,h,k,ff+.33,z-.35,.237)
 strip('环廊裙边',0,.22,z-.39,z,'瓷')
 strip('檐底阴边',.008,.215,z-.425,z-.39,'铁')
 # 洞边至柱心间的弧梁与圆柱相接，非悬空圆环。
 headroom=(loop(.91)-loop(.22))-union_all([oval(x,y,.35,.35,32) for x,y in rounds])
 prism('中庭环梁',headroom,z-.275,z,'墙')
 for x in sqx:
    for y0,y1 in zip(sqy,sqy[1:]):
        B('见光边梁',x-.325,x+.325,y0+.325,y1-.325,z-.35,z,'墙')
 for x,y in rounds:
    strip1=oval(x,y,.376,.376,48)-oval(x,y,.35,.35,32)
    prism('圆柱钢脚',strip1,ff,ff+.087,'钢')
 # 靠廊一侧深灰线与暖灰条顶，洞边收在弧檐上。
 lid=rect(A+.945,E-.99,a+.025,b-.025)-loop(.22)-union_all(colshapes)
 prism('吊顶内衬',lid,z-.315,z-.289,'底')
 for j,x in enumerate(mid(A+.95,E-1,133)):
    prism('条顶'+str(j//34+1),rect(x-.032,x+.032,a,b)&lid,z-.412,z-.315,'暖' if i>1 else '板')
 # 端缝处连续承托
 for yy in (a+.025,b-.025):
    B('端部封梁',A+.945,E-.99,yy-.025,yy+.025,z-.289,z,'墙')
 # 条顶分区吊梁。优先保持洞口完整。
 for y in (34.1,38.4,42.5,46.7,50.8,54.6):
    geom=rect(A+.945,E-.99,y-.042,y+.042)&(lid-loop(.91))
    prism('吊顶龙骨',geom,z-.289,z,'铁')
 # 东侧两道端柱封到楼板外沿。入口上方吊顶收口。
 if i==3:
    for j,(ya,yb) in enumerate(zip(sqy,sqy[1:])):
        blades('高窗SC1'+str(j),A+.05,ya+.325,yb-.325,ff+1.3,z-.35,.209)
        B('高窗梁',A,A+.275,ya+.325,yb-.325,z-.35,z,'墙')
# 采光顶主梁 y 步距 2.70，次梁 x 步距 2.50，分格在其间加密。
level('RF',12.15)
cap=loop(.28)
ys=[Y+d*1.35 for d in range(-5,6)]
xs=[X+d*1.25 for d in range(-4,5)]
hbars=union_all([rect(X-6,X+6,y-.032,y+.032) for y in ys])
vbars=union_all([rect(x-.032,x+.032,Y-9,Y+9) for x in xs])
rim=cap-cap.buffer(-.085,join_style=2)
frame=(cap&(hbars|vbars))|rim
for side in (-1,1):
 domain=rect(*sorted([X,X+side*6]),Y-9,Y+9)
 def H(x,y):return 12.95-.020*side*(x-X)
 # 框顶与玻璃顶相齐，外压条止于 12.95。
 prism('天窗铝肋',domain&frame,12.79,lambda x,y:H(x,y)-.016,'铁')
 prism('天窗盖片',domain&frame,lambda x,y:H(x,y)-.016,H,'钢')
 prism('天窗夹层玻璃',domain&(cap-frame),lambda x,y:H(x,y)-.028,lambda x,y:H(x,y)-.016,'天')
strip('天窗滴沿',.28,.35,12.79,12.816,'铁')
