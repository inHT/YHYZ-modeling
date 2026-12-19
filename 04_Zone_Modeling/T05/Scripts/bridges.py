"""三处二层接桥。T05 仅负责建筑内的台阶、侧缘和楼上退廊。"""
def railrun(n,y,side):
 # 握杆顶高取踏步前缘以上 0.95 m，沿平台延伸。端柱从踏面生根。
 x0=22.86;x1=24.89
 z0=4.5125+.95;z1=5.65+.95
 g0=y-.026;g1=y+.026
 line=[(x0-.29,z0),(x0,z0),(x1,z1),(x1+.42,z1)]
 patch(n+'斜扶手',Polygon(line+[(x,z-.052) for x,z in line[::-1]]),g0,g1,'栗')
 for x,z in [(x0-.22,4.35),(x0+.52,4.675),(x0+1.39,5.1625),(x1+.33,5.65)]:
    def tp(a,b):return z0+np.clip((a-x0)/2.03,0,1)*1.1375-.052
    prism(n+'立柱',rect(x-.023,x+.023,y-.023,y+.023),z,tp,'钢')
for j,(m,w) in enumerate(bridges):
 u=m-w/2;v=m+w/2
 n='桥口'+str(j+1)
 for i,z in enumerate(T[:-1],1):
    level(i,z);h=T[i]-.23
    # 楼层柱线贯通，并在格栅罩面留孔，柱直接接到梁板底。
    rows=[u+.52,v-.52]+([m-2.65,m+2.65] if j==1 else [])
    clear=union_all([rect(18.33,18.83,y-.25,y+.25) for y in rows])
    for y in rows:post(18.58,y,z,h,.50,.50,n+'贯通柱')
    if i==2:
        # 实景 P032 下层挑台外另有薄挑檐，屋面独立于桥面，悬挑避开桥口净高。
        l=X+.67;r=X+1.80
        def sheettop(x,y):return 8.215-(x-l)*.026
        prism(n+'挑檐面',rect(l,r,u+.035,v-.035),lambda x,y:sheettop(x,y)-.049,sheettop,'瓷')
        for ys in lin(u+.10,v-.10,ceil(w/1.55)):
            prism(n+'挑檐肋',rect(l,r-.05,ys-.029,ys+.029),lambda x,y:sheettop(x,y)-.145+.055*(x-l),lambda x,y:sheettop(x,y)-.049,'钢')
        B(n+'鼻口',r,r+.042,u+.035,v-.035,8.071,8.193,'钢')
        B(n+'檐口滴水',r+.006,r+.028,u+.035,v-.035,8.055,8.071,'铁')
    # 宽跨承柱与下方桥口承梁同线，分置桥孔投影两侧，保持扶手之间的通道。
    if i>1 and j==1:
        for y in [m-2.65,m+2.65]:
            post(X-.34,y,5.65 if i==2 else z,h,.48,.48,n+'挑台承柱')
            if i>2:clear=clear.union(rect(X-.58,X-.10,y-.24,y+.24))
    if i==1:
        if j==1:
            for y in [m-2.65,m+2.65]:post(X-.34,y,z,4.12,.58,.58,n+'承柱')
        # 避开上部短梯斜底，桥端梁由边柱落地。楼外台阶止于车道控制线以西。
        for y in [u+.31,v-.31]:post(X-.34,y,z,4.12,.58,.60,n+'承柱')
        flight(n+'路侧阶',X+.60,u+.75,w-1.5,0,.45,3,sg=-1,base=0,col='铺')
        for y in [u+.375,v-.375]:B(n+'台阶侧石',X,X+.60,y-.375,y+.375,0,.45,'基')
        for a in [u+.61,v-.77]:
            B(n+'板边护栏',X-.20,X-.06,a,a+.16,z,z+1.25,'瓷')
    if i==2:
        # 净高控制区不加垂梁，保留板底。中间握杆避开原有踏步复测线及桥孔。
        controls=[u+.135,v-.135]+([m-4.75,m-1.62,m+1.62,m+4.75] if j==1 else [m-1.18,m+1.18])
        for y in controls:railrun(n,y,0)
        for k0 in range(7):
            a=22.86+k0*.29;ht=z+.1625*(k0+1)
            for d in [.026,.057]:
                B(n+'踏步防滑',a+d,a+d+.012,u+.05,v-.05,ht,ht+.002,'影')
        B(n+'平台止滑',24.92,24.95,u+.10,v-.10,5.65,5.652,'影')
        for y in [u,v-.10]:
            B(n+'靠墙护脚',24.89,27.01,y,y+.10,5.65,5.84,'基')
        for y in [u+.23,v-.23]:
            B(n+'过桥角钢',X-.19,X,y-.035,y+.035,7.968,8.02,'钢')
    if i>=3:
        # P032 的上部开敞挑廊。顶层短挑，板下收白边；保留中部视线。
        ext=.67
        B(n+'挑台',X,X+ext,u,v,z-.23,z,'瓷')
        B(n+'外边梁',X+ext-.18,X+ext,u,v,z,z+.43,'墙')
        B(n+'外压顶',X+ext-.18,X+ext,u,v,z+.43,z+.477,'瓷')
        a=X+ext-.105
        B(n+'上扶手',a-.024,a+.024,u,v,z+1.25,z+1.3,'钢')
        for y in mid(u,v,ceil(w/.117)):B(n+'上栏竖杆',a-.017,a+.017,y-.013,y+.013,z+.477,z+1.25,'钢')
        for sg in [-1,1]:
            y=m+sg*(w/2-.065)
            B(n+'返栏下框',X,X+ext-.18,y-.065,y+.065,z,z+.477,'瓷')
            B(n+'返栏上框',X,X+ext-.129,y-.023,y+.023,z+1.25,z+1.30,'钢')
            for x in mid(X,X+ext-.18,5):B(n+'返栏',x-.012,x+.012,y-.016,y+.016,z+.477,z+1.25,'钢')
        # 此处顶面接通廊本体，伸出部分保留白色折边。
        if i==5:B(n+'挑檐',X,X+ext,u,v,h,h+.23,'瓷')
        prism(n+'檐下衬板',rect(D,X+.49,u,v)-clear,h-.058,h,'底')
        seats=union_all([rect(21.70,23.13,k0-.11,k0+.11) for k0 in mid(u,v,ceil(w/4.5))])
        prism(n+'灯具座',seats,h-.137,h-.058,'影')
        for y in mid(u,v,ceil(w/.172)):
            prism(n+'深色片',rect(D,X+.49,y-.036,y+.036)-clear-seats,h-.137,h-.058,'暖')
        B(n+'额框',X+.49,X+ext,u,v,h-.17,h,'瓷')
        for y in mid(u,v,ceil(w/4.5)):
            B(n+'灯盘',21.72,23.11,y-.091,y+.091,h-.18,h-.137,'光')
    if i in (1,2):
        # 接桥层净高仅 2.37 m，照明与衬顶退至起步外侧。
        prism(n+'起步衬顶',rect(D,22.5,u,v)-clear,h-.055,h,'底')
        seats=union_all([rect(19.24,20.60,k0-.12,k0+.12) for k0 in mid(u,v,ceil(w/4.0))])
        prism(n+'起步灯座',seats,h-.128,h-.055,'影')
        for y in mid(u,v,ceil(w/.16)):
            prism(n+'起步条片',rect(D,22.5,y-.031,y+.031)-clear-seats,h-.128,h-.055,'暖')
        for y in mid(u,v,ceil(w/4.0)):
            B(n+'起步照明',19.26,20.58,y-.1,y+.1,h-.163,h-.128,'光')
