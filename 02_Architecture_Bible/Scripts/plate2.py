from sheet import *
head('02','一间教室，两组窗','T01    /    立面样段与窗墙剖面    /    尺寸为方案值，单位 m')
title(65,215,'A     连续两层的白框')
title(1170,215,'B     窗墙竖剖')
s=82;cx=610;y=951
def rect(x,z,u,v,c,e=None,w=1):box(cx+x*s,y-v*s,cx+u*s,y-z*s,c,e,w)
def win(x,z):
    a=x-1.35
    rect(a-.04,z-.055,x+1.39,z+2.14,ink)
    for i in range(4):
        q=a+.06+i*.66
        rect(q,z+.07,q+.59,z+1.61,['#67818D','#7894A0','#57737F','#637F8C'][i])
        rect(q+.025,z+.08,q+.05,z+1.6,shade)
        rect(q,z+1.49,q+.59,z+1.61,roof)
    for i in range(2):rect(a+.06+i*1.32,z+1.70,a+1.30+i*1.32,z+2.035,glass)
    rect(a-.08,z-.08,x+1.43,z,shade,ink)
rect(-5.475,0,5.475,7.8,white,ink,1.5)
rect(-5.12,.27,5.12,7.51,'#E4E4DD',mute)
rect(-5.12,7.23,5.12,7.50,shade)
rect(-5.12,.27,-4.9,7.50,shade)
rect(-.45,.27,.45,7.5,dark)
for off in [0,3.9]:
    for a in [-2.19,2.19]:win(a,.90+off)
rect(-5.12,3.82,5.12,3.96,white,mute)
for lo,hi in [(-5.1,-.45),(.45,5.10)]:
    rect(lo,3.97,hi,4.65,'#BFCBC8',dark)
    for start in np.linspace(lo,hi-.16,29):
        for row in range(4):
            x1=cx+(start+.08)*s;y1=y-(4.055+.16*row)*s
            poly([(x1-6.5,y1),(x1,y1-6.5),(x1+6.5,y1),(x1,y1+6.5)],None,dark,1.2)
    rect(lo,4.64,hi,4.69,dark)
rect(-5.55,7.80,5.55,7.89,roof)
person(969,950,82)
ln(108,951,1109,951,ink,2)
dim(cx-1.35*s-2.19*s,cx+1.35*s-2.19*s,286,'2.70')
dim(cx+(.84)*s,cx+3.54*s,286,'2.70')
dim(cx-5.475*s,cx+5.475*s,1012,'10.95     /     双窗单元')
for v in (0,3.9,7.8):
    ln(123,y-v*s,158,y-v*s,orange)
    tx(113,y-v*s,'+%.2f'%(v+4.35),19,orange,True,'rm')
tx(610,1068,'窗心距 4.38     /     中间深色带宽 0.90     /     菱形网屏仅在设备位出现',19,mute,False,'mm')
ln(1140,204,1140,1088,light)
tx(1215,284,'外侧',19,mute);tx(1650,284,'室内',19,mute)
# 以楼面为起点绘出完整一层
base=884; k=141; ox=1380
def cut(a,h,b,t,c,e=ink):box(ox+a*k,base-h*k,ox+b*k,base-t*k,c,e,1.4)
for h in [0,3.9]:
    cut(.30,h-.23,2.4,h-.07,shade)
    cut(.30,h-.07,2.4,h,white)
cut(0,-.23,.30,.9,white)
cut(0,3,.30,3.90,white)
cut(.3,3.23,.58,3.90,shade)
cut(-.04,.86,.30,.9,roof)
cut(.156,.9,.17,3,glass,sea)
for h in [.90,2.515,2.935]:cut(.12,h,.215,h+.065,dark)
cut(-.18,-.23,0,.25,white)
vertical(1525,base-.9*k,base,'0.90')
vertical(1525,base-3*k,base-.9*k,'2.10')
vertical(1655,base-3.9*k,base,'3.90')
line([(1402,511),(1325,474),(1190,474)],orange)
tx(1190,449,'玻璃退 0.16',19,orange,True)
line([(1399,751),(1318,710),(1190,710)],orange)
tx(1190,686,'框退 0.12',19,orange,True)
para(1170,975,['墙厚 0.30，板厚 0.16，面层 0.07。','窗台挑出 0.04，排水朝外。框与墙间留胶缝。','图示尺寸为开洞控制，五金、密封另行深化。'],41,20)
foot('02','取样    T01 二层门窗重复 15 BU     ·     实景    P006、029、088     ·     构件    E1 / B1 / W1 / M10')
save('02_教学窗组')
