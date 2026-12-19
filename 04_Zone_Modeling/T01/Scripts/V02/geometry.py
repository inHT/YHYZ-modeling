"""仅以 T01 v01 为底稿，替换西梯、楼板洞口与平台窗。使用宿主 Python。"""
from pathlib import Path
import csv,json,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
sys.argv=[sys.argv[0],'5']
from design import *
e=p/'Evidence/V02'
prior=json.loads((p/'Evidence/parts4.json').read_text('utf8'))
old=list(csv.DictReader((p/'Evidence/root.csv').open(encoding='utf-8-sig')))
stairs='上行梯扶手 上行直杆 井口围栏下梁 井口围栏握杆 井口围栏直杆 井口端栏下梁 井口端栏握杆 井口端栏直杆 井口角柱 井口边梁 到达柱 半层平台 回折护栏 回转内柱 平台北下梁 平台北握杆 平台北直杆 平台南下梁 平台南握杆 平台南直杆 平台底梁 平台承柱 平台端柱 平台西下梁 平台西握杆 平台西直杆 折返梯 梯下屏 梯后屏 止滑嵌条 起步柱 返身梯扶手 返身直杆 顶层封栏下梁 顶层封栏握杆 顶层封栏直杆'.split()
for b in old:
 name=b['对象'];f=name[4:7];title=name[8:]
 if f=='RF_':continue
 n=0 if f<'F04' else 2
 if title in stairs or title=='教室外墙' or (title=='楼板' and f!='F01') or title in [f'梯间W2_{n}'+m for m in ['框梃','窗台','玻璃']]:
    remove.add(name)
assert not any('教室0' in s for s in remove)
# L、U 之间为北行，V、R 之间为南返。南侧主楼层入口，北侧半层平台。
L,U,V,R=-46.83,-45.03,-44.85,-43.05
D=-15.65; B0=-12.95; P=-9.35; N0=-7.25
well=rect(L,R,B0,N)
def yz(n,pts,a,b,style):
 prism(n,Polygon(pts),min(a,b),max(a,b),style,'X')
def strip(n,pts,w,a,b,style):
 yz(n,pts+[(u,v+w) for u,v in reversed(pts)],a,b,style)
def rod(name,a,b,r,style,k=14):
 # 沿线段的圆截面实心杆，端头垂直于杆轴。
 a=np.array(a,dtype=float);b=np.array(b,dtype=float)
 axis=b-a;axis/=np.linalg.norm(axis)
 u=np.cross(axis,[1,0,0] if abs(axis[0])<.8 else [0,1,0]);u/=np.linalg.norm(u)
 v=np.cross(axis,u)
 ring=[r*(cos(2*pi*j/k)*u+sin(2*pi*j/k)*v) for j in range(k)]
 pts=np.array([q+d for q in (a,b) for d in ring])
 faces=[list(reversed(range(k))),list(range(k,2*k))]+[[j,(j+1)%k,(j+1)%k+k,j+k] for j in range(k)]
 g.C['T01',g.fl,round(g.datum,4),name,style].append((pts.round(6).tolist(),faces))
def portal(i,z):
 # 相邻两组双扇门。左组开启，右组关闭，顶层仅开到达侧。
 head=z+2.36
 for a,b in [(L-.20,L),(U,V),(R,R+.20)]:B('梯口门垛',a,b,D,D+.22,z,head)
 B('梯口过梁墙',L-.2,R+.2,D,D+.22,head,z+3.67)
 for pair,(a,b) in enumerate([(L,U),(V,R)]):
    n='上行门' if pair==0 else '下行门'
    wall(n+'框',a,b,D-.012,.232,z,head,[((a+b)*.5,1.68,0,2.292)],col='套')
    op=(pair==0) if i<5 else (pair==1)
    for left in [True,False]:
        sg=1 if left else -1
        ax=a+.06 if left else b-.06
        ay=D-.041
        angle=radians((94 if left else (111 if pair==0 else 89)) if op else 0)
        def pos(u,v):
            return ax+sg*(u*cos(angle)+v*sin(angle)),ay-u*sin(angle)+v*cos(angle)
        def piece(tag,u1,u2,v1,v2,z1,z2,style):
            prism(n+tag,Polygon([pos(u,v) for u,v in [(u1,v1),(u2,v1),(u2,v2),(u1,v2)]]),z+z1,z+z2,style)
        # 铰轴后缘与框面用小连接片固定。
        piece('门扇',.012,.837,-.023,.023,.009,2.283,'枫')
        for h in (.21,1.19,2.03):
            prism(n+'轴套',oval(ax,ay,.012,.012,16),z+h,z+h+.118,'钢')
            B(n+'合页',ax-.008,ax+.008,ay+.012,D-.012,z+h,z+h+.118,'钢')
        for sign in [-1,1]:
            def face(tag,u1,u2,v1,v2,z1,z2):
                piece(tag,u1,u2,sign*v1,sign*v2,z1,z2,'钢')
            face('锁盘',.726,.782,.023,.034,.84,1.013)
            face('把颈',.745,.765,.034,.077,.953,.974)
            face('把手',.628,.765,.077,.097,.951,.976)
        piece('闭门器',.07,.318,-.077,-.023,2.199,2.268,'钢')
        x,y=pos(.137,-.05)
        # 传动臂只保留可见的上下两节。
        bx=ax+sg*.347;by=D-.102
        B(n+'顶座',bx-.04,bx+.04,by-.014,D-.012,z+2.336,z+2.358,'钢')
        pivot=(ax+sg*.212,ay-.265)
        prism(n+'传动轴',oval(x,y,.011,.011,16),z+2.268,z+2.306,'钢')
        for j,end in enumerate([(x,y),(bx,by)]):
            shape=LineString([end,pivot]).buffer(.011,quad_segs=4)
            prism(n+'闭门臂',shape,z+2.306+.015*j,z+2.321+.015*j,'钢')
        if not op and left:
            piece('铭牌',.563,.783,-.027,-.023,1.692,1.767,'瓷')
            piece('标记',.574,.623,-.029,-.027,1.706,1.754,'朱')
            for dh in (1.709,1.732):piece('铭牌细线',.636,.775,-.029,-.027,dh,dh+.006,'朱')
 # 门外露红色立管与抱箍。各楼层管端止于板底。
 x=R+.297;y=D-.096
 prism('梯口立管',oval(x,y,.056,.056,32),z,z+3.67,'朱')
 for h in (.31,2.84):
    prism('梯口抱箍',oval(x,y,.062,.062,32)-oval(x,y,.056,.056,32),z+h,z+h+.035,'钢')
    B('管卡支架',R+.187,x,y+.062,y+.087,z+h,z+h+.035,'钢')
    B('支架连接',R+.187,R+.2,y+.087,D,z+h,z+h+.035,'钢')
def skins(name,a,sign,ya,yb,z0,z1,step=0):
 # 沿踏面锯齿线落墙裙，扶手在墙体内侧。
 if step:
    points=[]
    for j in range(12):
        h=z0+(j+1)*.15 if step>0 else z0-(j+1)*.15
        points.extend([(ya+.3*j,h),(ya+.3*(j+1),h)])
    top=[(ya,z0+1.02),(yb,z1+1.02)]
 else:
    points=[(ya,z0),(yb,z1)];top=[(ya,z0+1.02),(yb,z1+1.02)]
 yz(name+'墙裙',points+top[::-1],a,a+sign*.013,'裙')
 strip(name+'压边',top,.021,a,a+sign*.018,'棕')
def grip(name,a,sg,z,up):
 # 木色抓杆靠中间实墙。金属托件、握杆和收端沿斜率安装。
 def ht(y):return z+1.10+.5*(y-B0) if up else z+4.85-.5*(y-B0)
 x=a+sg*.096
 y0=B0+.038;y1=P-.038
 yz(name+'木扶手',[(y0,ht(y0)-.055),(y1,ht(y1)-.055),(y1,ht(y1)),(y0,ht(y0))],x-.032,x+.032,'栗')
 for y in (B0+.10,B0+1.25,B0+2.39,P-.10):
    h=ht(y)
    ya,yb=y-.011,y+.011
    B(name+'扶手托',min(a+sg*.013,x+sg*.011),max(a+sg*.013,x+sg*.011),ya,yb,h-.168,h-.148,'钢')
    prism(name+'短撑',rect(x-.011,x+.011,ya,yb),h-.148,lambda xx,yy:ht(yy)-.055,'钢')
def backwindow(z):
 # 平台为窗的竖向基准，窗洞避开平台。分二列三排，外退与原北面一致。
 cx=-45.93;w=1.04;a=cx-w/2;b=cx+w/2;h=2.30
 cells=[rect(i,j,u,v) for i,j in [(a+.058,cx-.023),(cx+.023,b-.058)] for u,v in [(z+.06,z+.66),(z+.704,z+1.76),(z+1.804,z+h-.06)]]
 patch('半层窗框',rect(a,b,z,z+h)-union_all(cells),nw-.23,nw-.12,'铁')
 for q in cells:patch('半层窗玻璃',q,nw-.168,nw-.16,'窗')
 B('半层窗外台',a,b,nw-.12,nw+.048,z,z+.028,'钢')
 B('半层内窗板',a-.046,b+.046,N0-.072,N0,z-.045,z,'石')
for i,z in enumerate(T[:-1],1):
 level(i,z);h=z+3.67
 if i>1:slab('楼板',rect(A,E,S,N)-well,z,.23,'石')
 # 北侧原门、主教室窗、四五层西侧两樘窗原位保留。
 win=[(m+dx,2.7,.9,2.1) for m in centers for dx in [-2.19,2.19]]
 win+= [(-48.98,2.7,0,2.7)] if i<4 else [(-48.83,.8,.45,3),(-47.38,.8,.45,3)]
 wall('教室外墙',A+.30,L,N0,.30,z,h,win)
 wall('教室外墙',R,E,N0,.30,z,h,win)
 for x,sg in [(L,-1),(R,1)]:
    B('梯间侧墙',min(x,x+sg*.20),max(x,x+sg*.20),D+.22,N0,z,h)
 # 井口贯通。窗墙、内芯墙在半层标高以外连续。
 B('梯间中墙',U,V,B0,P,z,h if i==5 else z+3.90)
 if i in (1,5):
    a,b=(V,R) if i==1 else (L,U)
    cap=z+1.95-.23 if i==1 else h
    if i==1:
        # 与首层返程跑斜底密接。
        prism('首层梯下封墙',rect(a,b,B0,B0+.18),z,lambda x,y:z+3.67-(y-B0)*(1.95/3.60),'墙')
    else:B('顶层井口封墙',a,b,B0,B0+.18,z,cap)
 portal(i,z)
 for x,sg in [(L,1),(R,-1)]:skins('层厅',x,sg,D+.22,B0,z,z)
 if i==1:
    # 北窗在半层平台上方，保持窗台到平台的高度。
    wall('西梯北窗墙',L,R,N0,.30,.45,19.72,[(-45.93,1.04,t-.45+1.95+.82,2.30) for t in T[:4]])
 if i==5:continue
 m=z+1.95
 g.flight('北上梯段',B0,L,1.8,z,1.95,13,axis='X')
 g.flight('南返梯段',P,V,1.8,m,1.95,13,axis='X',sg=-1)
 slab('贴窗半层平台',rect(L,R,P,N0),m,col='阶')
 B('平台承梁',L,R,P,P+.20,m-.48,m-.23)
 backwindow(m+.82)
 for a,sg in [(L,1),(U,-1)]:skins('北行',a,sg,B0,P,z,m,1)
 for a,sg in [(V,1),(R,-1)]:skins('南返',a,sg,B0,P,z+3.9,m,-1)
 for a,sg in [(L,1),(R,-1)]:skins('平台',a,sg,P,N0,m,m)
 grip('北行',U,-1,z,True);grip('南返',V,1,z,False)
 for j in range(12):
    for a,y,r,sg in [(L,B0+.30*j,z,1),(V,P-.30*j,m,-1)]:
        hi=r+(j+1)*.15
        for offset in (.027,.047):
            u=y+sg*offset
            B('梯级防滑纹',a+.05,a+1.75,u-.004,u+.004,hi,hi+.0018,'陶')
 # 照片西墙的三幅窄挂框，留白，不编造标语。
 for j,y in enumerate([B0+.63,B0+1.96,B0+3.16]):
    b=z+1.44+.50*(y-B0)
    plate=rect(y-.246,y+.246,b,b+.735)
    patch('梯间窄框',plate-plate.buffer(-.022,join_style=2),L,L+.032,'栗','X')
    patch('梯间框芯',plate.buffer(-.022,join_style=2),L,L+.019,'瓷','X')
# 保存本次差异和整区的可复查装配定义。
diff={'parts':[[*key,val] for key,val in g.C.items()],'remove':sorted(remove)}
intact=[row for row in prior['parts'] if '_'.join([row[0],row[1],row[3]]) not in remove]
full={'parts':intact+diff['parts'],'remove':sorted(set(prior['remove'])|{s['对象'] for s in old if s['版本']=='03.1' and s['对象'] in remove})}
for name,obj in [('delta',diff),('parts5',full)]:
 (e/(name+'.json')).write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')),'utf8')
print('换件',len(remove),'新件',len(diff['parts']),'保留',len(old)-len(remove),'全区',len(old)-len(remove)+len(diff['parts']))
