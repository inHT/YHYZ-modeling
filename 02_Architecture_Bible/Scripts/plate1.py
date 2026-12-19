from sheet import *
head('01','从原始表面到校园轴线','左为模型取样    /    右为等比例定位示意    /    上方 +Y，右方 +X')
title(65,211,'A     原始水平面投影')
title(938,211,'B     保留四翼三院、南部折线和五栋公寓')
def point(x,y):return cx+x*1.19,749-y*1.19
def path(points,c,w=1):line([point(*a) for a in points],c,w)
def rect(x,y,u,v,c):box(*point(x,y),*point(u,v),c)
def facet(points,c):poly([point(*a) for a in points],c)
boundary=np.loadtxt(p.parent/'01_Building_Analysis/Evidence/perimeter.csv',delimiter=',',skiprows=1)
for cx in [458,1330]:
    facet(boundary,pale)
    path([*boundary,boundary[0]],'#94A5A6',1.3)
    x0,y0=point(-240,-222)
    ln(x0,y0,x0+1.19*50/.73,y0,ink,4)
    tx(x0,y0-22,'50 m',18,mute)
cx=458
xx,yy,zz,_=np.load(p/'Evidence/surface.npy').T
for lo,hi,color in [(-41.99,-39,'#D1D6CE'),(-39,-32,'#AFBFB7'),(-32,-18,'#849B99'),(-18,-10,'#426972'),(-10,5,'#244153')]:
    m=(zz>lo)&(zz<=hi)
    for x,y in zip(xx[m].tolist(),yy[m].tolist()):
        rect(x-.5,y-.5,x+.5,y+.5,color)
X,Y,Z,u,v,w,A,k=np.load(p/'Evidence/types.npy').T
keys=json.loads((p/'Evidence/names.json').read_text('utf8'))
m=(Z==-42)&(k==keys.index('red_terracotta'))
for x,y in zip(X[m].tolist(),Y[m].tolist()):rect(x-.5,y-.5,x+.5,y+.5,'#CE9580')
tx(71,306,'越深越高',18,mute)
for i,c in enumerate(['#D1D6CE','#AFBFB7','#849B99','#426972','#244153']):box(72+i*24,334,94+i*24,352,c)
ln(895,204,895,1080,light)
cx=1330
apt='#557D82';learn='#264D60';pub='#99613F';link='#BC5735'
for x,y,u in [(7,210,108),(111,210,212),(7,274,108),(111,274,176),(7,338,108)]:
    rect(x,y-16,u,y+16,apt)
facet([(-103,243),(-61,285),(-19,243),(-61,201)],pub)
for y in (-19,34,86,140):rect(-75,y-11,38,y+11,learn)
rect(18,-30,37,151,learn)
rect(-70,-11,-54,132,learn)
rect(-78,45,-41,77,learn)
oval(*point(-52,61.5),9,13,white)
rect(-190,-3,-161,125,pub)
facet([(-194,3),(-236,45),(-236,78),(-194,121)],pub)
path([(-181,-17),(-137,-61)],pub,19)
for x,y in [(-135,-88),(-100,-146),(-44,-204)]:
    rect(x,y-18,x+19,y+19,learn)
    rect(x+19,y-11,x+78,y+11,learn)
path([(-56,-27),(-56,-85),(71,-212)],learn,13)
for x,y in [(-22,-146),(34,-204)]:path([(x-1,y),(-141-y,y)],learn,14)
rect(65,-218,78,-206,learn)
facet([(-15,-88),(14,-59),(88,-133),(59,-162)],pub)
rect(48,-30,70,152,apt)
for j in range(6):
    x1,y1=point(69+j*2,188-j*2);x2,y2=point(193-j*2,-52+j*2)
    d.rounded_rectangle(pt((x1,y1,x2,y2)),radius=round((x2-x1)*K/2),outline='#B87459',width=K*2)
rect(195,9,226,185,'#98B2A8');rect(102,-174,162,-57,'#98B2A8')
for a in [[(-178,125),(-178,159),(-119,199),(-119,227),(-93,253)],[(-59,150),(-59,204)],[(16,150),(16,330)],[(-19,243),(16,243)],[(-220,210),(-178,168)],[(108,210),(111,210)],[(108,274),(111,274)]]:
    path(a,link,5)
for j in [12,64,118]:path([(36,j),(50,j)],link,6 if j!=64 else 14)
path([(-161,61),(-78,61)],link,3)
path([(-159,-39),(-118,2),(-118,61)],link,3)
def tag(x,y,s,c=white):
    tx(*point(x,y),s,17,c,True,'mm')
for a,b,c in [(56,338,'D05'),(56,274,'D03'),(143,274,'D04'),(56,210,'D01'),(161,210,'D02'),(-61,243,'R01'),(-18,140,'T04'),(-18,86,'T03'),(-18,34,'T02'),(-18,-19,'T01'),(36,-110,'H01'),(-100,-88,'S01'),(-65,-146,'S02'),(-9,-204,'S03')]:tag(a,b,c)
for a,b,c in [(-119,81,'前庭'),(130,68,'F02'),(-194,-58,'G01'),(-200,144,'L01'),(134,303,'短翼 D04'),(-157,222,'C01'),(96,-224,'S05'),(126,-193,'F04')]:tag(a,b,c,ink)
tx(947,319,'深蓝    教学与南翼',18,learn,True)
tx(947,351,'青灰    住宿与看台',18,apt,True)
tx(947,383,'棕色    公共建筑',18,pub,True)
tx(947,415,'橙线    联系路径',18,link,True)
tx(80,1085,'水平面按面心落格，含树木与附属物。红色取自运动场面层分类。',19,mute)
tx(940,1085,'定位采用 0.73 m/BU。路径为连接关系，不能据图放样墙体。',19,mute)
foot('01','原始参照    共享图集分块版 / 调查副本     ·     实景    P004、007、010     ·     围界取 18 点估计')
save('01_校园定位')
