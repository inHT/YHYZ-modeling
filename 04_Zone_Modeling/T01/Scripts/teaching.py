"""W1、廊侧窗、门扇及朝院两层一组的框带。"""
def screen(n,a,b,f):
 # 两道错层压接的菱网，沿矩形边框收头，外机位只表现包络。
 y=N+.52;bt=f+.088;tp=f+.845
 frame=rect(a,b,bt,tp)
 inner=frame.buffer(-.039,join_style=2)
 patch(n+'网框',frame-inner,y-.04,y,'网')
 for sign in (1,-1):
    mesh=[]
    for x in np.arange(a-.8,b+.88,.145):
        strip=LineString([(x,bt),(x+sign*.81,bt+.81)]).buffer(.012,cap_style=2)
        q=strip.intersection(inner)
        if q.area>.000002:mesh.append(q)
    y0=y-.036 if sign<0 else y-.021
    for s in mesh:patch(n+('正斜' if sign>0 else '反斜'),s,y0,y0+.015,'网')
 for xx in lin(a+.04,b-.04,3):
    blade(n+'后撑',xx,y-.068,bt,.044,.056,tp,'铁')
 # 以通风板与底脚表达设备位，安装在各组两端。
 x=a+.66 if (a+b)/2<cx else b-.66
 for q in [x-.32,x+.32]:
    B(n+'减振垫',q-.043,q+.043,nw+.19,nw+.54,bt,bt+.071,'铁')
 B(n+'外机箱',x-.465,x+.465,nw+.16,nw+.555,bt+.071,bt+.701,'机')
 B(n+'风口衬',x-.40,x+.255,nw+.555,nw+.564,bt+.127,bt+.638,'影')
 for u in mid(bt+.13,bt+.635,10):B(n+'风叶',x-.384,x+.241,nw+.564,nw+.585,u-.007,u+.007,'机')
def framing(j,x):
 # 末跨扣除与 T05 共用墙段，外框分到各轴两侧。
 a=axes[j];b=min(axes[j+1],E)
 left=a+1.27;right=b-(.45 if j==4 else 1.27)
 for u,v in [(a,left),(right,b)]:
    span=rect(u,v,z,t)
    if stage>1:
        for xx in (axes[1],axes[3]):
            for base in (T[1],T[3]):
                span-=rect(xx-.784,xx+.784,base+.49,base+7.17)
    patch(n+'侧白框',span,N,N+.19,'墙')
 # 上下端分别退让外窗台和中间设备板。
 floorEdge=(.54 if i in [2,4] else .38 if i==1 else 0)
 topEdge=.68 if i in [1,3,5] else 0
 if floorEdge:B(n+'框下槛',left,right,N,N+.19,z,z+floorEdge,'墙')
 if topEdge:B(n+'框上槛',left,right,N,N+.19,t-topEdge,t,'墙')
 # 内框回包至墙，板厚范围里避免叠层。
 for xx in (left-.20,right):
    B(n+'侧壁',xx,xx+.20,nw,N,z,h,'瓷')
 if floorEdge:B(n+'下返',left,right,nw,N,z,z+floorEdge,'瓷')
 if topEdge:B(n+'上返',left,right,nw,N,t-topEdge,h,'瓷')
 lb=z+floorEdge;ub=t-topEdge
 if i in [3,5]:lb=z+.088
 B(n+'深灰带',x-.45,x+.45,nw,nw+.063,lb,min(ub,h),'影')
 if i in [2,4]:B(n+'带收口',x-.45,x+.45,N,N+.018,h,t-.13,'影')
 if i in (3,5):
    B(n+'设备台板',left,right,nw,N+.53,z,z+.088,'瓷')
    B(n+'板端',left,right,N,N+.53,z-.13,z,'墙')
    B(n+'分隔',x-.25,x+.25,nw+.063,N+.52,z+.088,z+.363,'墙')
    screen(n+'左',left+.027,x-.275,z);screen(n+'右',x+.275,right-.027,z)
 if i in [2,4]:
    # 分隔屏跨两层，材质与西廊同属 SC1。
    if j in [1,3]:
        xa=a-.784;xb=a+.784
        B(n+'屏衬',xa,xb,N,N+.018,z+.54,t+3.22,'底')
        for v in mid(xa,xb,8):B(n+'竖片',v-.035,v+.035,N+.018,N+.158,z+.54,t+3.22,'木')
        for u in [z+.49,t+3.22]:B(n+'横收头',xa,xb,N,N+.174,u,u+.05,'瓷')
for i in floors:
 z=T[i-1];t=T[i];h=t-.23
 level(i,z)
 for j in pairs:
    cx=centers[j];n=f'教室{j+1:02d}_'
    for sign,tag in [(-1,'西'),(1,'东')]:
        active={(1,1,1):0,(2,2,-1):3,(3,0,1):0,(3,3,-1):3,(4,4,-1):0,(4,2,1):3,(5,1,-1):0}.get((i,j,sign),-1)
        window(n+'W1'+tag,cx+sign*2.19,nw,z+.90,op=active)
        door(n+'DR1'+tag,cx+sign*3.65,cw,z,sg=-sign)
    window(n+'廊窗',cx,cw,z+1.05,h=1.85,facing=-1,lite=.405)
    # 窗墙内缘设窗板，内梁按分间墙净距截止。
    for sign in [-1,1]:
        v=cx+sign*2.19
        B(n+'内窗板',v-1.393,v+1.393,-7.298,-7.25,z+.862,z+.90,'陶')
    u=axes[j]+.15;v=min(axes[j+1],E-.15)
    for y in (-15.75,-7.59):B(n+'教室边梁',u,v,y,y+.34,h-.32,h,'墙')
    for xx in [(u+v)*.5]:B(n+'跨中梁',xx-.165,xx+.165,-15.41,-7.59,h-.355,h,'墙')
    framing(j,cx)
 if stage>1:
    door('东廊DR1',-13.57,E,z,axis='X',side=1)
    for j,x in enumerate(([-45.93] if i<4 else [-48.83,-47.38,-45.93])):
        window('梯间W2_'+str(j),x,nw,z+.45,w=.8,h=3,n=1,lite=.78)
