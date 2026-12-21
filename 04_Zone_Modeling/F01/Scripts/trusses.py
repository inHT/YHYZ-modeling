"""九组悬挑折棚。变截面下弦和分叉斜撑均按空间杆件布置。"""
W=34.19;F=51.66;L=F-W;C=35.985
pitch=(N-S)/9;half=pitch*.5
ridge=mid(S,N,9);gully=lin(S,N,9)
def crest(x):return 14.40-1.01*(x-W)/L
def valley(x):return 11.21+2.12*(x-W)/L
def basez(x):return 10.54+2.49*(x-W)/L
def fabric(x,f):
    return crest(x)*(1-f)+valley(x)*f-.102*sin(f*pi)
def seam(x,f):
    return crest(x)*(1-f)+valley(x)*f
def node(t,x,y,z,r,h,c):pole(t,x,y,z,z+h,r,c,28)
for i,y in enumerate(ridge):
    level('BR',5.65)
    pre='%02d_'%(i+1)
    # 钢柱轴与上部脊桁架对齐，柱脚比桥头外缘退后，通道从东侧绕过。
    trim(pre+'混凝土墩',C,y,5.65,.874,.908,.552,'瓷')
    trim(pre+'柱脚垫片',C,y,6.202,.792,.824,.042,'影')
    trim(pre+'钢基座',C,y,6.244,.768,.81,.056,'银')
    pole(pre+'钢管柱身',C,y,6.30,10.25,.239,'架',32)
    for k in range(8):
        ang=k*pi/4
        ax=np.array([cos(ang),sin(ang),0]);per=np.array([-sin(ang),cos(ang),0])
        corners=[(C,y,zz)+ax*u+per*v for v in [-.012,.012] for u,zz in [(.237,6.30),(.37,6.30),(.237,6.73)]]
        add(pre+'柱脚肋',corners,[[0,1,2],[5,4,3],[0,3,4,1],[1,4,5,2],[2,5,3,0]],'架')
    for v in [-.321,.321]:
        for u in [-.306,.306]:
            node(pre+'锚栓底',C+u,y+v,6.30,.043,.014,'轨')
            pole(pre+'六角帽',C+u,y+v,6.314,6.365,.031,'钢',6)
    level('RF',10.54)
    y0=W+.14;xf=F-.13
    def low(x):return (x,y,basez(x))
    def high(x):return (x,y,crest(x)-.187)
    # 上下弦、后横桁架、由柱脚分叉的双撑和道口一侧的水平联系。
    span(pre+'悬挑底弦',low(y0),low(xf),.128,'架',24)
    span(pre+'承脊管',high(y0),high(xf),.11,'架',24)
    span(pre+'后钢管',(y0,y,basez(y0)),high(y0),.14,'架',24)
    span(pre+'后斜撑',(C,y,7.12),low(y0),.131,'架',20,.33,.035)
    span(pre+'前斜撑',(C,y,7.38),low(41.66),.142,'架',20,.186,.063)
    span(pre+'钢柱套管',(C,y,10.25),(C,y,basez(C)-.061),.26,'架',32)
    for j,x in enumerate(lin(y0,xf,8)):
        if j>0:
            span(pre+'直腹管',low(x),high(x),.052 if j<8 else .069,'架',12,.091,.080)
            if j<8:
                p0,p1=(low(xl),high(x)) if j%2 else (high(xl),low(x))
                span(pre+'斜腹管',p0,p1,.052,'架',12,.105,.102)
        xl=x
    for j,x in enumerate(lin(W,F,9)[1:-1]):
        pole(pre+'脊托',x,y,crest(x)-.11,crest(x)-.048,.053,'架',12)
    # 背面桁架的三角分格在照片中最清楚。
    for d in [-1,1]:
        def rib(f,up):
            return (y0,y+d*f*half,seam(y0,f)-.273 if up else basez(y0))
        span(pre+'山形上弦',rib(0,1),rib(1,1),.095,'架',20)
        span(pre+'横下弦',rib(0,0),rib(1,0),.107,'架',20)
        for j in range(1,6):
            if j!=5 or d==1 or i==0:span(pre+'端直管',rib(j/5,0),rib(j/5,1),.037,'架',12,.088,.071)
            if j<5:
                p0,p1=(rib((j-1)/5,0),rib(j/5,1)) if j%2 else (rib((j-1)/5,1),rib(j/5,0))
                span(pre+'端斜管',p0,p1,.037,'架',12,.1,.092)
        for j,x in enumerate([W+4.1,W+8.33,W+12.56,F-.13]):
            # 折面横檩承托于纵向桁架之间，每折中段顺膜面弧度。
            def top(f):return (x,y+d*f*half,fabric(x,f)-.136)
            for k in range(4):
                span(pre+'折檩管',top(k*.25),top((k+1)*.25),.068,'架',16)
        if i in (0,4,8):
            span(pre+'抗风斜撑',low(W+4.10),(W+8.33,y+d*half,valley(W+8.33)-.226),.043,'架',12)
    plan['棚线'].append([i,y,W,F,C])
# 谷线纵向杆、下弦横拉杆和端部悬挑封边。每条谷线只生成一次。
for i,y in enumerate(gully):
    span('谷桁弦',(W+.12,y,valley(W+.12)-.246),(F-.13,y,valley(F-.13)-.246),.087,'架',20)
    if i in (0,9):
        span('端侧下弦',(W+.14,y,basez(W+.14)),(F-2.07,y,basez(F-2.07)),.086,'架',16)
        for x in lin(W+.15,F-2.07,8)[1:]:
            pole('端侧立管',x,y,basez(x),valley(x)-.239,.042,'架',12)
for i,(l,h) in enumerate(zip(ridge,ridge[1:])):
    for x in [W+4.10,W+8.33,W+12.56]:
        span('下弦横管',(x,l,basez(x)),(x,h,basez(x)),.063,'架',16,.11,.11)
        for f in [.25,.75]:
            y=l+(h-l)*f
            pole('吊管',x,y,basez(x)+.036,fabric(x,.5)-.143,.034,'架',12)
    # 两榀之间设一条斜连杆，避开中央视线。
    if i in [0,3,4,7]:
        span('下弦斜撑',(W+4.1,l,basez(W+4.1)),(W+8.33,h,basez(W+8.33)),.036,'架',12,.084,.084)
# 沿长边的檐底主照明构件。
for y in ridge:
    for x in [W+8.33,W+12.56]:
        z=basez(x)
        trim('灯吊座',x,y,z-.231,.18,.15,.13,'轨')
        trim('灯槽',x,y,z-.309,.245,1.458,.078,'银')
        trim('条形灯',x,y,z-.321,.187,1.324,.012,'光')
