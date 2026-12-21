"""保留通高首跑和原有阅读板，闭合上两层的梯井边界，设置共享厅、阅览层及内部防护。"""
level('ST',1.35)
x0=W+3.30
for yi in [S+6,N-10]:
 for j,(z,h1) in enumerate(zip(H,H[1:])):
    ceilz=h1-.23
    for yy in [yi-.155,yi+3.75]:
        B('梯间侧墙',x0-.51,x0+7.8,yy,yy+.155,z,ceilz,'墙')
    x1=x0+(7.8 if j==0 else 5.7)
    if j==0:B('底部封墙',x0+7.8,x0+7.95,yi-.155,yi+3.905,z,ceilz,'墙')
    else:B('上端围墙',x0+5.7,x0+5.85,yi,yi+3.75,z,ceilz,'墙')
    # 首层半平台比其上方第二层梯洞长。二层背面保留平台上空，用跨洞梁承墙。
    if j==1:
        B('平台接板',x0+5.7,x0+7.8,yi,yi+3.75,z-.23,z,'板')
    if j>1:B('短跑补板',x0+5.7,x0+7.8,yi,yi+3.75,z-.23,z,'板')
    if j<3:
        count=20 if j==0 else 13
        run=(count-1)*.30;dh=(h1-z)/2;step=dh/count
        # 扶手紧贴两跑内侧。立柱按踏面逐级起算。
        for lane in [0,1]:
            yc=yi+(1.744 if not lane else 2.006)
            def val(t):return x0+(run-t if lane else t),yc,z+lane*dh+step*(t/.30+.5)
            for off,c,rad in [(.97,'橡木',.033),(.128,'嵌',.019)]:
                q0=list(val(.004));q1=list(val(run-.004));q0[2]+=off;q1[2]+=off
                rod('梯扶手' if off>.2 else '梯下横',q0,q1,rad,c)
            for k in range(count-1):
                xx,_,zz=val(.15+k*.30)
                pole('梯内小柱',xx,yc,zz,zz+.97,.014,'炭',10)
                plan['踏步'].append([xx,yi+.9+lane*1.95,zz])
        B('梯井收鼻',x0,x0+.1,yi+1.803,yi+1.947,z,z+.96,'嵌')
        B('半台防跌',x0+run-.1,x0+run,yi+1.803,yi+1.947,z+dh,z+dh+.96,'嵌')
    if j in [0,3]:
        xc=yi+2.836 if j==0 else yi+.9
        B('梯口端隔',x0-.16,x0,xc-.89,xc+.89,z,ceilz,'墙')
    # 掩护梯顶、梯脚处未贯通的小井缝
    if j>0:
        B('折返梯口嵌条',x0,x0+.103,yi+1.80,yi+1.95,z-.23,z,'板')
    if j<3:B('折返台嵌条',x0+run-.11,x0+run,yi+1.8,yi+1.95,z+dh-.23,z+dh,'板')
# 端区分隔的双通口，窗外梯口与北廊二者畅通。
level('AT',1.35)
for z,z1 in zip(H,H[1:]):
 for yy in [S+13,N-13]:
    shape=rect(W+.3,E-.31,z,z1-.23)
    for x in [W+5,E-4]:
        shape-=rect(x-1.05,x+1.05,z,z+2.7)
        doors('阅览分间门',x,z,yy+.013,yy+.138,'Y')
    prism('分间墙',shape,yy,yy+.15,'墙','Y')
    B('门楣收边',W+.3,E-.31,yy+.15,yy+.19,z+2.77,z+2.847,'暖木')
# 挑空处接高既有框架，不向中空区加板。
for yy in lin(S+1.4,N-1.4,13):
 if abs(yy-M)<13:
    post(W+12.6,yy,6.97,10.48,.58,.58,'通高接柱')
    B('高位联系梁',E-10,E-.17,yy-.23,yy+.23,10.48,10.87,'梁')
# 台口外共享前厅，北南两段均可通行。留中部对景。
for yy in [M-5.20,M+5.20]:
 trim('厅门包边',W+.361,yy,1.35,.122,.354,4.11,'暖木')
trim('厅口横饰',W+.361,M,5.46,.122,10.75,.253,'枣木')
for sign in [-1,1]:
 yy=M+sign*9.08
 trim('接待柜',-135.75,yy,1.35,1.024,4.84,.89,'橡木')
 trim('台面',-135.75,yy,2.24,1.106,4.94,.071,'浅石')
 for j in range(35):
    trim('柜面装条',-135.212,yy+(j-17)*.135,1.47,.052,.065,.736,'暖木')
# 二层挑空三边，护栏底槽避开旧柱及立面。近端回到临窗翼板。
fence('长廊',E-10.084,M-13.0,E-10.084,M+13.,7.2,7.2)
for sg in [-1,1]:
 yy=M+sg*13.074
 # 原立柱离孔边约 0.27 m，分设两段止于柱侧。
 fence('侧廊',E-10,yy,E-.095,yy,7.2,7.2)
 # 板端到门套挑板有高差，封闭门厅立面。
 y1,y2=sorted([M+sg*13,M+sg*16.5])
 glass('高厅隔窗',y1,y2,7.996,10.87,E+.05,E+.215,cols=3,rows=2)
# 主拱上方的横向玻璃幕与二层临空之间保留完整净高。
glass('高位幕',M-13,M+13,7.996,10.87,E-.17,E-.01,cols=18,rows=2)
B('檐下横口',E-.192,E,M-13,M+13,7.676,7.996,'炭')
# 退台与大厅侧区之间的内廊扶栏
for sg in [-1,1]:
 yy=M+sg*16.86
 trim('楼面分界',E-.032,yy,7.20,.064,.71,3.67,'墙')
level('RD',7.2)
def bookcase(x,y,z,tag):
 trim('书架底',x,y,z,.638,3.68,.081,'枣木')
 for sg in [-1,1]:
    trim('书架端',x,y+sg*1.816,z+.081,.638,.048,1.80,'橡木')
 trim('书架背',x,y,z+.081,.036,3.584,1.8,'木')
 for j in range(5):
    for sg in [-1,1]:trim('书板',x+sg*.169,y,z+.405+j*.36,.302,3.584,.036,'暖木')
 for sy in [-.59,.59]:
    for sg in [-1,1]:trim('书架中隔',x+sg*.169,y+sy,z+.081,.302,.026,.324,'橡木')
 # 稀疏书组保留空格。分层书脊与书架板分开。
 for j in range(5):
    for sg in [-1,1]:
        for k in range(3):
            if (j+k+tag+sg)%7==0:continue
            c=['书蓝','典籍','书绿','书米','书棕'][(tag+sg+j+2*k)%5]
            wid=.72+((j+tag)%3)*.136
            hh=.234+.023*((j+sg*k)%4)
            cy=y+(k-1)*1.18
            trim('书组'+c,x+sg*.154,cy,z+.081+j*.36,.24,wid,hh,c)
            if tag%3==0 or (k==1 and tag%2==1):
                for jt,yt in enumerate(mid(cy-wid/2,cy+wid/2,13)):
                    col=['书米','典籍','书蓝','书棕','书绿','羊皮','书蓝'][(k+j+jt)%7]
                    trim('书脊'+col,x+sg*.279,yt,z+.081+j*.36,.01,wid/13-.003,hh-.006*((jt+tag)%5),col)
 plan['书架'].append([x,y,z])
def desk(x,y,z):
 for sx in [-.46,.46]:
    for sy in [-1.01,1.01]:trim('桌脚',x+sx,y+sy,z,.074,.081,.713,'炭')
 trim('阅览台面',x,y,z+.713,1.342,2.52,.054,'暖木')
 for sx in [-.95,.95]:
    for sy in [-.57,.57]:
        trim('椅腿座',x+sx,y+sy,z,.292,.351,.396,'枣木')
        trim('坐垫',x+sx,y+sy,z+.396,.482,.477,.068,'书绿')
        trim('靠背',x+sx*1.2,y+sy,z+.464,.053,.477,.38,'木')
for j,z in enumerate(H[:-1]):
 for k,yy in enumerate([16.4,22.5,66.3,72.37]):
    for ii,xx in enumerate([-136.72,-134.31,-131.91]):
        bookcase(xx,yy,z,k+j+ii)
    desk(-125.52,yy,z)
    if j<3:desk(-119.13,yy,z)
 if j>=2:
    for k,yy in enumerate([30.62,36.5,42.44,49.23,56.11]):
        bookcase(-136.1,yy,z,k)
        desk(-125.52,yy,z)
 # 统一吊灯模块，避免跨越首层中空。
 for yy in np.arange(15.5,77,4.28):
    for xx in [-136.5,-132.9,-125.57]:
        if abs(yy-M)<14.2 and xx>-131.91 and j in [0,1]:continue
        trim('线灯座',xx,yy,H[j+1]-.32,.149,2.21,.09,'嵌')
        trim('线灯',xx,yy,H[j+1]-.333,.12,2.145,.013,'光')

# 夹层幕墙挪到柱列外，底槛落在外伸窄台，封闭边缘开口。
level('AT',1.35)
for sg in [-1,1]:
 y1,y2=sorted([M+sg*13,M+sg*16.5])
 B('侧窗槛',E,E+.216,y1,y2,7.056,7.2,'板')
 B('隔窗转角',E,E+.216,y1,y2,7.2,7.68,'炭')
for yy in [M-12.6,M+12.6]:
 trim('横梁衬柱',-132.225,yy,1.35,.416,.419,5.62,'砂岩')

# 挑空上方的线性吊顶在梁侧收口。两道灯槽与中庭方向平行。
for t,yy in enumerate(mid(M-12.93,M+12.93,96)):
 if min(abs(yy-yy1) for yy1 in lin(S+1.4,N-1.4,13))<.332:continue
 for j,(x1,x2) in enumerate([(-131.9,-129.48),(-129.48,-122.13)]):
    B('厅顶格条',x1,x2,yy-.043,yy+.043,10.613,10.87,'暖木')
 if t%6==0:trim('厅顶灯',-125.88,yy,10.595,3.6,.055,.018,'光')
# 书籍交接工作台，保留中轴步行带。
for sg in [-1,1]:
 yy=M+sg*9.08
 for off in [-1.13,1.13]:
    trim('终端底脚',-135.75,yy+off,2.311,.30,.27,.022,'嵌')
    trim('终端杆',-135.75,yy+off,2.333,.052,.061,.183,'铁')
    trim('终端',-135.75,yy+off,2.516,.045,.524,.342,'炭')
    trim('终端面',-135.775,yy+off,2.537,.005,.49,.30,'窗')
# 为梯间增设连续木扶与墙侧短托。
level('ST',1.35)
for yi in [S+6,N-10]:
 for j,z in enumerate(H[:3]):
    run=5.70 if j==0 else 3.6;dh=(H[j+1]-z)/2
    for sg in [1,-1]:
        ya=yi if sg==1 else yi+3.75
        yy=ya+sg*.084
        z0=z+(.15 if j else .14625)*.5+(.96 if sg==1 else 2*dh+.96)
        rod('墙梯木扶',(x0,yy,z0),(x0+run,yy,z0+sg*dh),.027,'橡木')
        for k in mid(0,1,5):
            zz=z0+sg*dh*k
            rod('梯扶短托',(x0+run*k,ya,zz),(x0+run*k,yy,zz),.014,'钢')
