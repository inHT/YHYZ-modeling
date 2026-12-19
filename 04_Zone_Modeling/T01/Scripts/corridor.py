"""原样复用 T06 的 RA1 横纵栏杆。首层中央补门，柱距服从原梁柱。"""
def fence(n,aa,bb,c,z,along='X',seat=True):
 if along=='X':
    def beam(title,q1,q2,w,u,v,col):
        B(n+title,q1,q2,c-w/2,c+w/2,z+u,z+v,col)
 else:
    def beam(title,q1,q2,w,u,v,col):
        B(n+title,c-w/2,c+w/2,q1,q2,z+u,z+v,col)
 if seat:beam('下槛',aa,bb,.16,0,.65,'栏')
 beam('压座',aa,bb,.13,.65,.687,'钢')
 beam('扶手',aa,bb,.048,1.25,1.3,'铁')
 for q in mid(aa,bb,ceil((bb-aa)/.119)):
    beam('立杆',q-.012,q+.012,.035,.687,1.25,'铁')

entry=(-19.314-13.96)/2
replace(1,'廊下实板','院侧踏步')
left=entry-2.31;right=entry+2.31
level(1,.45)
g.flight('南口踏步',S-.60,left,right-left,0,.45,3,axis='X',base=0,col='铺')
for step in (0,1):
 y=S-.60+.30*step
 for off in (.036,.072):B('南口防滑条',left+.025,right-.025,y+off,y+off+.016,.15*(step+1),.15*(step+1)+.003,'铁')
B('门厅止口',left,right,S+.03,S+.13,.45,.453,'钢')
for i,z in enumerate(T[:-1],1):
 level(i,z);t=T[i];h=t-.23;under=t-.60
 # 西端与折廊留出 5.84 m 过廊。不跨到 S04 建墙。
 units=[(A+.3,-43.98),(-37.78,E)]
 if i==1:units=[units[0],(-37.78,left),(right,E)]
 for j,(l,r) in enumerate(units):fence('RA1段'+str(j+1),l,r,-20.24,z,'X',i==1)
 for x in (-44.16,-37.60):
    blade('折廊口柱',x,-20.77,z,.55,.55,under,'墙')
 # 柱下沿、层间与主框。梯口只在不影响通行的高度收边。
 for x in columns:
    B('廊面竖框',x-.275,x+.275,S-.083,S+.125,z,under,'墙')
 B('梁底横框',A+.30,E,S-.083,S+.1,under,h,'瓷')
 for a,b in [(A+.30,-43.8),(-37.96,E)]:B('浅色板端',a,b,S-.083,S,h,t,'瓷')
 for d in (.043,.185):B('双分层线',A+.30,E,S-.124,S-.083,under+d,under+d+.067,'墙')
 if i in (2,4):
    for l,r in [(A+.3,-44.435),(-37.325,E)]:
        # 在双层大框下边加实，回避已有外柱。
        for a,b in zip(columns,columns[1:]):
            u=max(l,a+.275);v=min(r,b-.275)
            if v>u:B('双层下框',u,v,S-.083,S+.19,z,z+.33,'墙')
 # 木色条顶在梁间，结构梁从墙面到外廊边梁。
 for x in columns:
    B('外廊横梁',x-.15,x+.15,-20.47,cw,under+.036,h,'墙')
 # 暖色条片与框分开，分跨留出条形灯槽。
 for j,(x1,x2) in enumerate(zip(columns,columns[1:])):
    a=x1+.15;b=x2-.15
    if b-a<1.5:continue
    key='廊顶'+str(j+1).zfill(2)
    B(key+'底衬',a,b,-20.47,cw,h-.116,h,'底')
    for y in mid(-20.47,cw,28):
        if abs(y+18.26)<.15:continue
        B(key+'条片',a,b,y-.031,y+.031,h-.212,h-.116,'暖')
    B(key+'灯槽',a,b,-18.375,-18.145,h-.16,h-.116,'影')
    w=min(.68,(b-a)/2-.06)
    B(key+'面板',(a+b)/2-w,(a+b)/2+w,-18.312,-18.208,h-.187,h-.16,'光')
 # 接东廊同标高，盖片限在 T01 这侧。折廊端与教学翼共用一组平接线。
 B('东接面条',E-.04,E,-20.14,-16.08,z,z+.003,'钢')
 B('南折接条',-43.80,-37.96,S,S+.04,z,z+.003,'钢')
 # 西端挑台、首层西阶和山墙上的实际开洞花格。
 if i==1:
    g.flight('西口台阶',A-.60,-20.345,2.95,0,.45,3,base=0,col='铺')
 else:
    B('西廊台板',A-1.68,A,-20.63,-17.11,h-3.9,z,'瓷')
    B('西侧板端',A-1.725,A-1.68,-20.63,-17.11,z-.225,z-.063,'瓷')
    for y in [-20.53,-17.21]:B('悬挑承托',A-1.68,A,y-.10,y+.10,z-.37,z-.23,'墙')
    def bars(n,v,a,b,axis):
        def run(aa,bb,d,l,r,style):
            if axis=='X':B(n+style,aa,bb,v-d,v+d,z+l,z+r,style)
            else:B(n+style,v-d,v+d,aa,bb,z+l,z+r,style)
        run(a,b,.064,0,.128,'墙')
        run(a,b,.028,1.25,1.30,'钢')
        for q in mid(a,b,ceil((b-a)/.115)):run(q-.014,q+.014,.018,.128,1.25,'钢')
    bars('西台外栏',A-1.60,-20.63,-17.11,'Y')
    for y in (-20.56,-17.18):bars('西台返栏',y,A-1.536,A,'X')
 # 窄窗与三层西廊交界带保留白墙，小开口通向 T06 既有楼板。
 # 西廊洞口护角止于窗墙内侧。
 if i<=3:
    for yy in [-50.33,-47.63]:
        B('西廊门洞护角',yy-.042,yy+.042,-7.32,-7.25,z,z+2.72,'钢')
    B('西廊头框',-50.372,-47.588,-7.32,-7.25,z+2.72,z+2.81,'钢')
 # 东侧梯间与教室间的实墙补 SC1，顺着廊顶断开。
 for l,r in [(-44.84,-42.34)]:
    B('梯端暗底',l,r,nw,nw+.065,z,h,'影')
    for x in mid(l,r,12):B('梯端SC1竖片',x-.034,x+.034,nw+.065,nw+.225,z,h,'木')
 # 原山墙只在顶层开一处方孔。首层至四层局部换用带花格的通风墙。
 if i<5:
    replace(i,'梯厅山墙')
    wall('通风山墙',S,N,A,.30,z,h,[(-18.87,2.85,0,3.05),(-10.07,2.15,.70,2.10)],'X')
 # 每层方孔五金框、方孔花格。高层原洞与下层同轴。
 hole=rect(-11.145,-8.995,z+.70,z+2.8)
 apertures=[rect(y-.098,y+.098,q-.095,q+.095) for y in mid(-11.105,-9.035,8) for q in mid(z+.74,z+2.76,8)]
 patch('SC1山墙花格',hole-union_all(apertures),A+.055,A+.205,'影','X')
 # 避免阴雨直接进入，格后设退进采光玻璃。
 patch('格后玻璃',hole,A+.245,A+.253,'窗','X')
 # 踢脚与防撞带在门洞两侧断开。
 cuts=union_all([rect(x-.55,x+.55,z-.1,z+.5) for x0 in centers for x in [x0-3.65,x0+3.65]])
 patch('廊侧踢脚',rect(-40.88,E,z,z+.15)-cuts,cw-.025,cw,'基')
# 西端挑台上部独立小檐，保持山墙坡线可读。
level('RF',19.95)
B('西台挑檐',A-1.83,A,-20.78,-16.96,19.66,19.95,'墙')
B('西台封檐',A-1.86,A-1.83,-20.768,-16.972,19.74,19.92,'顶')
