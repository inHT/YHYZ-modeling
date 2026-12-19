from sheet import *
head('03','前庭两端的弧形入口','沿广场主轴相对而立    /    左右同一比例    /    单位 m')
title(70,212,'T06     教学门厅    ·    面向图书馆')
title(935,212,'L01     立春图书馆    ·    面向教学楼')
ln(900,201,900,825,light)
s=21
for cx,base,S,f,t,txt in [(461,728,10.8,4.2,.48,'教学门厅'),(1342,709,24,4.8,.65,'立春图书馆')]:
    L=S==24
    R=S*S/(8*f)+f/2
    def xy(x,h):return (cx+s*x,base-s*h)
    def r(a,h,b,v,c,e=None):box(*xy(a,h),*xy(b,v),c,e)
    def rule(a,h,b,v,c,w):ln(*xy(a,h),*xy(b,v),c,w)
    def mesh(w,h):
        r(-w,0,w,h,white,mute)
        for x in np.arange(-w,w,.0+1.5):rule(x,0,x,h,light,.7)
        for z in np.arange(0,h,.75):rule(-w,z,w,z,light,.7)
    if L:
        mesh(18,14.4)
        r(-18,10.65,18,11.8,glass,ink)
        for x in np.arange(-18,18,1.1):rule(x,10.65,x,11.8,ink,1.6)
        cap=[(-18,18.0),(0,20.25),(18,18.0)]
        poly([xy(-18,14.4)]+[xy(*q) for q in cap]+[xy(18,14.4)],'#654837')
        for x in np.arange(-17.95,18,.24):rule(x,14.4,x,20.25-abs(x)*.125,'#C49D73',2.3)
        line([xy(*q) for q in cap],roof,8)
        for j in range(9):r(-16-.18*j,-.15*j,16+.18*j,-.15*(j+1),shade,mute)
    else:
        for a in [-1,1]:
            r(a*11,0,a*17,18.7,white,mute)
            poly([xy(a*11,18.7),xy(a*17,18.7),xy(a*11,20.2)],shade,mute)
            rule(a*10.7,20.3,a*17.4,18.65,roof,5)
            for j in range(3):
                r(a*11,8.6+j*3.9,a*13,11.45+j*3.9,roof)
                r(a*11,8.6+j*3.9,a*13,9.55+j*3.9,shade,mute)
            for x in range(6):
                for z in range(6):r(a*(14+x*.29),15+z*.29,a*(14.2+x*.29),15.2+z*.29,dark)
        r(-10.99,7.9,10.99,11.7,shade,mute)
        for a in np.arange(-10.9,10.95,.23):rule(a,8.45,a,11.45,wood,2)
        rule(-11,11.7,11,11.7,roof,4)
        mesh(16.2,8.4)
        rule(-16.4,8.4,16.4,8.4,roof,6)
        for a in [1,-1]:
            for x in [13,13.7,14.4]:r(a*x,.25,a*(x+.35),5.75,dark)
        for j in range(3):r(-16-.18*j,-.15*j,16+.18*j,-.15*(j+1),shade,mute)
    hh=7.05 if L else 5.85
    w=17 if L else 10.8
    r(-w,0,w,hh,ink)
    for x in np.arange(-w+.5,w,.97 if not L else 1.95):
        r(x,0,x+(.64 if L else .42),hh,roof)
    if not L:
        for x in [-6.2,5.52]:r(x,0,x+.68,hh,white,mute)
    def arc(t):
        rw=math.sqrt((R+t)**2-(R-f)**2)
        return [xy(x,math.sqrt(max(0,(R+t)**2-x*x))-R+f) for x in np.linspace(-rw,rw,240)]
    poly(arc(t),roof,ink)
    poly(arc(0),glass if L else '#AFB5AE',ink)
    for x in np.arange(-S/2+.4,S/2,1.15):
        h=math.sqrt(R**2-x*x)-R+f
        if L:rule(x,0,x,h,dark,2)
    if not L:r(-3.44,3.06,3.44,3.53,roof)
    for x in [-2.1,0,2.1] if L else []:
        r(x-1.05,0,x+1.05,2.7,roof,ink)
        rule(x,0,x,2.7,shade,1.5)
    tx(cx,base-(9 if L else 7)*s,'立 春 图 书 馆' if L else '浙 江 省 杭 州 第 二 中 学 余 杭 学 校',20 if L else 16,'#987343',True,'mm')
    person(cx-46,base,21)
    ln(cx-400,738,cx+400,738,ink,2)
    dim(cx-S*.5*s,cx+S*.5*s,805,('净跨   %.2f'%S))
    tx(cx,851,('矢高   %.2f     /     矢跨比   %.2f     /     内弧半径   %.2f'%(f,f/S,R)),20,orange,True,'mm')
ln(65,893,1735,893,light)
title(65,937,'G01     街角保留水平门梁')
box(88,981,184,1085,white,ink);box(509,981,605,1085,white,ink)
box(152,992,541,1033,dark)
for x in range(155,541,5):ln(x,992,x,1033,roof,2)
ln(69,1085,625,1085,ink,2)
tx(351,1011,'杭 州 市 余 杭 第 一 中 学',16,'#DBC495',True,'mm')
tx(676,956,'街角平梁、教学高拱、图书馆缓弧，分别对应三种进入方式。',26,ink,True)
para(676,1012,['街角看横向标识，教学门厅透见后廊，图书馆弧后退入玻璃门幕。','两处弧线由净跨与矢高控制。校门为缩略示意，图书馆仅取中央段，字样仅示意。'],43,21)
foot('03','实景    P002、011、013、023、051、087、104     ·     弧带按饰面表达，结构体系未定')
save('03_入口对景')
