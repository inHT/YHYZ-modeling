"""按直段、廊桥、转折和斜向连廊分开排吊顶。条板间露出深底，照明与阵列横接。"""
M=np.array([-40.88,-62.05])
axis=np.array([128.,-127.]);axis/=np.linalg.norm(axis)
trans=np.r_[-axis[1],axis[0]]
theta=math.degrees(math.atan2(axis[1],axis[0]))
def local(i,x0,y0,angle):
 g.region(Z,x0,y0,angle);datum(0,i)
def boxlight(n,x,y,z,l,d,i):
 B(n+'灯盒',x-l/2,x+l/2,y-d/2,y+d/2,z-.034,z,'铝')
 B(n+'光带',x-l/2+.017,x+l/2-.017,y-d/2+.009,y+d/2-.009,z-.04,z-.034,'光')
 plan['照明'].append([*(g.origin+x*g.u+y*g.v),z-.04])
def ceiling(i,n,a,b,w,count):
 z=T[i]-0.23
 # 按跨分段，留阴缝。灯嵌于两道横档之间。
 for kk,(l,h) in enumerate(zip(lin(a,b,count),lin(a,b,count)[1:])):
    l+=.011;h-=.011
    B(n+'吊顶背板',l,h,-w+.043,w-.043,z-.095,z,'暗槽')
    for sign in [-1,1]:
        B(n+'边轨',l,h,sign*w-.043,sign*w+.043,z-.195,z,'天花')
    for x in [l+.033,h-.033]:
        B(n+'嵌档',x-.033,x+.033,-w+.043,w-.043,z-.214,z-.095,'嵌')
    for yc in mid(-w+.043,w-.043,32):
        B(n+'木条',l+.066,h-.066,yc-.026,yc+.026,z-.212,z-.095,'格栅')
    # 穿过条板间隙，成对短吊件直接接到吊顶背板。
    for sg in (-1,1):
        yy=sg*(w-.043)*5/16
        trim(n+'灯吊件',(l+h)*.5,yy,z-.212,.059,.045,.117,'嵌')
    boxlight(n,(l+h)/2,0,z-.212,.088,1.81,i)
    plan['顶棚'].append([*(g.origin+((l+h)/2)*g.u),z-.212])
for i in range(1,6):
 z=T[i]-0.23
 local(i,X,Ny,-90)
 entry=Ny-Y
 if i==1:
    ceiling(i,'桥北',.267,entry-4.91,2.105,1)
    ceiling(i,'桥南',entry+4.91,39,2.105,5)
 else:ceiling(i,'北廊',.267,39,2.105,8)
 local(i,*M,theta)
 # 端塔前挑台转角，末跨提前收口，避开两向边梁。
 ceiling(i,'斜廊',2.07,124.22,2.105,23)
 # 三个转角使用平顶收边，留维护分格。
 reset(i)
 for j,(xx,yy) in enumerate([(-40.9,-61.13),(-9.2,-103.96),(-14.42,-99.42),(30.66,-141.35),(34.9,-146.31),(29.62,-148.68)]):
    if j==0:dx,dy=1.31,.62
    else:dx,dy=.82,.82
    q=pad(xx,yy,dx*2,dy*2)
    if not outline.buffer(-.77).contains(q):continue
    if any(q.intersects(pad(x0,y0,.56,.56)) for x0,y0,zz,h in plan['柱'] if zz==T[i-1]):continue
    B('转角吊架',xx-.215,xx+.215,yy-.215,yy+.215,z-.214,z,'嵌')
    B('转角灯盘',xx-dx,xx+dx,yy-dy,yy+dy,z-.268,z-.214,'天花')
    boxlight('转角',xx,yy,z-.268,dx*1.6,.116,i)
 # 三处翼口上端及实体转角的墙体收边；室内楼层各自可单独编辑。
 for j,(x,hi,y,lo) in enumerate(walls):
    hh=T[i-1]
    for d0 in [.55,2.87]:
        B('翼墙收边',x+.212,x+.218,y+.51,hi-.66,hh+d0,hh+d0+.014,'中框')
    for k0 in mid(y+.73,hi-.85,4):
        B('墙面竖缝',x+.212,x+.217,k0-.004,k0+.004,hh+.565,hh+2.868,'中框')
