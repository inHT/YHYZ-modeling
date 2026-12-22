"""两端梯、双大间及独立隔间，按 MC 楼层投影排门窗。"""
def double(tag,x,y,z,side=-1,width=2.1,opened=False):
 # 外框、上亮、门扇玻璃与压边分别装配。
 def box0(q,profile,a,b,sty):patch(tag+q,profile,y-side*a,y-side*b,sty)
 a,b=x-width/2,x+width/2
 main=rect(a+.072,b-.072,z,z+2.25)
 head=rect(a+.072,b-.072,z+2.33,z+2.63)
 box0('套',rect(a,b,z,z+2.70)-main-head,.032,.212,'铁')
 box0('上亮',head,.092,.105,'玻')
 for sg in [-1,1]:
    u=width*.5-.072
    x0=x+sg*u
    def leaf(q,shape,d1,d2,sty):
        if opened:
            # 内开至直角，止于墙厚之外。
            cut=affinity.translate(shape,yoff=0,xoff=-x0)
            cut=affinity.scale(cut,xfact=side*sg,yfact=1,origin=(0,0))
            cut=affinity.translate(cut,xoff=y-side*.087)
            l,r0=sorted((x0-sg*d1,x0-sg*d2))
            patch(tag+q,cut,l,r0,sty,'X')
        else:box0(q,shape,d1+.041,d2+.041,sty)
    l,r0=sorted((x0,x+sg*.004))
    cell=rect(l+.095,r0-.095,z+.32,z+2.118)
    leaf('扇',rect(l,r0,z+.014,z+2.246)-cell,.0,.068,'铁')
    leaf('玻',cell,.028,.04,'幕玻')
    loc=x+sg*.057
    for zz in [.97,1.35]:leaf('拉手座',rect(loc-.012,loc+.012,z+zz,z+zz+.019),.068,.119,'钢')
    leaf('拉手',rect(loc-.016,loc+.016,z+.944,z+1.402),.119,.143,'钢')
 plan['门'].append([i,tag,x,y,z,side,'通' if opened else '双'])
def shutters(n,a,b,y,z,h,sign=1):
 B(n+'背',a,b,min(y,y+.065*sign),max(y,y+.065*sign),z,h,'暗槽')
 screen(n,a,b,y+.065*sign,.133,z,h,sign)
def rooms(i,z):
 h=z+3.67
 # 大间各自两扇门，中央小间独立。第五层也沿用相同层距。
 cells=[(15.05,29.02),(34.94,W-4.28)]
 for l,r0 in [(9.31,9.49),(14.85,15.05),(29.02,29.22),(34.74,34.94)]:
    B('分间墙',l,r0,4,N0,z,h)
 openings=[];back=[]
 for t0 in [1,2]:
    base=4.28 if t0==1 else 9.49;end=9.31 if t0==1 else 14.85
    cx=(base+end)/2
    for v0 in [-1.11,0,1.11]:
        back.append((cx+v0,.80,1.62,1.61))
        win('小间北窗',cx+v0,N,z+1.62,.8,1.61,1)
    openings.append((cx,1.38,0,2.48))
    B('隔间前挡',cx-1.39,cx+1.39,5.52,5.66,z,z+2.54,'瓷')
    # 每侧单元分四个隔间，中部保留通道。
    l1=base if t0==1 else end-1.73
    for k in range(5):
        y0=8.08+k*1.68
        B('隔间侧板',l1,l1+1.73,y0,y0+.075,z,z+2.19,'中框')
        if k==4:continue
        xu=l1+1.73 if t0==1 else l1-.12
        wall('隔间门框',y0,y0+1.68,xu,.12,z,z+2.19,[(y0+.88,.866,0,2.09)],'X','瓷')
        B('隔间门扇',xu+.03,xu+.074,y0+.447,y0+1.313,z+.118,z+2.085,'枫')
        B('隔间锁',xu+.074,xu+.095,y0+1.18,y0+1.24,z+.97,z+1.05,'钢')
    plan['房间'].append([i,cx,6.81])
 for k,(a0,b0) in enumerate(cells):
    cx=(a0+b0)/2
    for m0 in [cx-2.42,cx+2.42]:
        back.append((m0,2.70,.90,2.10))
        win('北窗组',m0,N,z+.9,op=0 if i in [2,4] and k==idx%2 and m0<cx else -1)
        openings.append((m0,2.70,1.05,1.85));win('廊侧窗组',m0,3.7,z+1.05,2.70,1.85,4,-1)
    for n0,xx in enumerate([a0+1.36,b0-1.36]):
        openings.append((xx,1.1,0,2.25));dr('前后门',xx,3.70,z,sg=1 if not n0 else -1)
    for x0 in [a0+.84,b0-.84]:
        shutters('北侧窄栅',x0-.56,x0+.56,N,z+.48,h-.32)
    B('窗间肋',cx-.47,cx+.47,N,N+.24,z,h,'肋')
    B('北窗遮檐',cx-4.32,cx+4.32,N+.24,N+.64,h-.16,h,'瓷')
    for x1,x2 in [(cx-4.32,cx-.47),(cx+.47,cx+4.32)]:
        B('遮檐背托',x1,x2,N,N+.24,h-.16,h,'瓷')
    for x0 in [a0+.11,b0-.11]:
        B('内墙柱',x0-.096,x0+.096,9.93,10.42,z,h,'墙')
    B('内顶横梁',a0+.206,b0-.206,9.93,10.42,h-.334,h,'板')
    for xx in mid(a0+.54,b0-.54,3):
        for yy in [6.04,8.45,11.96,14.72]:light('教室',xx,yy,h,.698,.068)
    plan['房间'].append([i,cx,8.00])
 # 中段窄间北面开成组合窗。
 back.append((31.98,2.70,.90,2.10));win('中室北窗',31.98,N,z+.90)
 openings.extend([(30.32,1.1,0,2.25),(32.72,1.97,1.05,1.85)])
 dr('中室门',30.32,3.7,z);win('中室窗',32.72,3.7,z+1.05,1.97,1.85,3,-1)
 wall('走廊内墙',4.28,W-4.28,3.7,.30,z,h,openings)
 wall('北窗墙',4.08,W-4.08,N0,.30,z,h,back)
 for cx in [6.79,12.16,31.98]:
    for yy in [7.18,11.56,14.94]:light('内间',cx,yy,h,.58,.06)
 # 独立楼梯间入口退至前厅，穿越式过道与外廊相接。
 for L in wells:
    wall('楼梯前墙',L,L+3.78,7.21,.30,z,h,[(L+1.89,2.1,0,2.7)])
    double('楼梯入口',L+1.89,7.21,z,opened=True)
    B('楼梯前梁',L,L+3.78,3.70,4,h-.43,h,'瓷')
    light('梯厅',L+1.89,5.44,h,.65,.06)
 # 外廊柱、栏杆及分缝。首层单独留台阶。
 line=lin(E+.27,W-.40,6)
 for x0 in line:
    B('廊柱',x0-.25,x0+.25,.055,.565,z,h-.34)
    B('廊柱外皮',x0-.25,x0+.25,-.111,.055,z,h-.34,'瓷')
 B('外廊边梁',E,W,-.111,.615,h-.34,h,'瓷')
 B('外廊板缘',E,W,-.111,0,h,h+.23,'瓷')
 B('梁缝',E,W,-.133,-.111,h-.245,h-.208,'中框')
 for j,(x1,x2) in enumerate(zip(line,line[1:])):
    a0=x1+.25;b0=x2-.25
    if i>1:guard('外廊',a0,b0,.389,z)
    elif j==[2,1,3][idx]:
        g.flight('入庭阶',-.66,a0,b0-a0,0,.45,3,g=.33,axis='X',base=0,col='阶')
        plan['台阶'].append([(a0+b0)/2,-.49,.15])
        for k in range(2):B('阶缘防滑',a0+.05,b0-.05,-.63+k*.33,-.614+k*.33,.15*(k+1),.15*(k+1)+.002,'嵌')
    else:guard('底层',a0,b0,.389,z)
 # 北面以贯通白框统一。柱脚、檐下和窗间深带分层。
 for x0 in [.235,4.08,14.95,29.12,34.84,W-4.18,W-.242]:
    B('外窗白框',max(0,x0-.22),min(W-.081,x0+.22),N,N+.682,z,h,'瓷')
 B('北面板头',0,W-.081,N,N+.682,h,h+.23,'瓷')
 B('北面分界',0,W-.081,N+.682,N+.705,h+.022,h+.054,'中框')
 striplight('端廊天花',-1.80 if i>1 else 0,E,.02,3.65,h,5)
 if i==1:striplight('西口天花',-2,0,.43,3.42,h,1)
 striplight('长廊天花',E,W-.12,.681,3.65,h,6)
for i,z in enumerate(T[:-1],1):
 level(i,z);rooms(i,z)
