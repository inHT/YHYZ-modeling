"""C04 只读。每段后栏落入原桥侧实板的宽度内；端台侧栏回接。"""
level('GD',5.65)
def protect(code,fix,a,b,axis,back=False):
    low=6.295 if back else 5.94
    md=6.392 if back else 6.026
    def blk(n,u,v,p1,p2,z,h,c):
        if axis=='X':B(code+n,fix+p1,fix+p2,u,v,z,h,c)
        else:B(code+n,u,v,fix+p1,fix+p2,z,h,c)
    blk('腰板',a,b,-.087,.087,5.65,low,'墙')
    blk('台帽',a,b,-.093,.093,low,low+.067,'瓷')
    blk('槽底',a,b,-.049,.049,low+.067,md,'铁')
    blk('压顶',a,b,-.024,.024,6.901,6.95,'轨')
    intervals=lin(a+.03,b-.03,ceil((b-a)/1.38))
    for y in intervals:blk('立挺',y-.02,y+.02,-.026,.026,md,6.901,'铁')
    for l,t in zip(intervals,intervals[1:]):
        if back:
            blk('玻璃',l+.02,t-.02,-.008,.008,md,6.901,'清')
        else:
            for s0 in mid(l+.02,t-.02,ceil((t-l-.04)/.12)):
                blk('细杆',s0-.007,s0+.007,-.009,.009,md,6.901,'轨')
    plan['防护'].append([code,axis,fix,a,b])
ys=[S+.186,5.28,12.24,38.86,54.58,82.66,89.62,N-.186]
for no,(a,b) in enumerate(zip(ys[::2],ys[1::2])):
    protect('桥间%d'%no,A+.093,a,b,'X',True)
for i,(a,b) in enumerate([(S,J),(K,N)]):
    protect('场边%d'%i,H-.093,a+.186,b-.186,'X')
    protect('端头%d'%i,A*0+(a+.093 if i==0 else b-.093),A,H,'Y')
    protect('梯侧%d'%i,b-.093 if i==0 else a+.093,D,H,'Y')
# 沿座后设低挡和纤细栏杆，楼梯口及中央台口断开。
for i,(a,b) in enumerate(rows):
    if i==3:continue
    x=D-.126
    B('座后挡边',x-.074,x+.074,a,b,5.65,5.824,'瓷')
    intv=lin(a+.028,b-.028,ceil((b-a)/1.4))
    for y in intv:pole('座后柱',x,y,5.824,6.683,.023,'轨',12)
    rod('座后横档',(x,a,6.704),(x,b,6.704),.023,'轨',12)
    for l,h in zip(intv,intv[1:]):
        for z,r0 in [(5.886,.016),(6.27,.014)]:rod('座后横档',(x,l+.021,z),(x,h-.021,z),r0,'轨',12)
        for y in mid(l+.03,h-.03,ceil((h-l-.06)/.133)):
            pole('座后细杆',x,y,5.902,6.256,.0075,'轨',8)
            pole('座后细杆',x,y,6.284,6.681,.0075,'轨',8)
# 平台铺面分缝沿柱网布置，避开桥头落点。
for t in lin(S+.3,N-.3,36):
    B('横向缩缝',36.59,D-.22,t-.007,t+.007,5.65,5.652,'嵌')
for a,b in [(S+.20,J-.20),(K+.20,N-.20)]:
    B('端台排水边',H-.375,H-.214,a,b,5.65,5.663,'轨')
    for y in mid(a,b,ceil((b-a)/.145)):
        B('端台箅缝',H-.35,H-.235,y-.012,y+.012,5.663,5.664,'底')
