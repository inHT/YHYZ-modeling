from sheet import *
head('05','同一套材料，三种体量','局部立面与剖面    /    图间比例不同    /    色样为 sRGB 基色')
title(66,218,'D     阳台与竖向屏风')
title(646,218,'H01     上层球馆与下层池厅')
title(1270,218,'F01     连续的白色看台棚')
for i in [612,1242]:ln(i,205,i,822,light)
# 公寓三组开间
box(101,358,556,690,white,ink)
for i in range(3):
    for j in range(6):
        x=109+i*149;y=680-j*54
        box(x,y-48,x+131,y,'#B5B3A7',mute)
        box(x+2,y-47,x+129,y-36,'#817A6A')
        for aa in range(4):
            box(x+6+aa*27,y-35,x+31+aa*27,y,'#627A85',ink)
        if j:
            box(x,y-19,x+131,y,'#96ACA9',mute)
            for k in [0,33,66,99,131]:ln(x+k,y-19,x+k,y,white,1)
            ln(x,y-19,x+131,y-19,ink,2)
        if i<2 and j:
            box(x+117,y-49,x+140,y+5,'#865F40')
            for k in range(10):ln(x+117,y-46+k*5,x+140,y-46+k*5,'#D8B58F',2)
box(91,349,566,358,roof)
box(149,328,508,348,'#686E72',ink)
for i in range(62):ln(154+i*5.7,330,154+i*5.7,348,wood,2)
box(210,624,441,632,shade,ink)
ln(76,690,579,690,ink,2)
person(322,689,15)
para(72,744,['六层同高，首层留通道和入口雨棚。','每组玻璃栏板之间用木色屏遮住设备。','短翼减组数，保留端梯与单组宽度。'],35,19)
# 体育馆概念横剖
def Q(x,z):return (932+12.2*x,660-z*12.2)
def R(x,z,u,v,c):box(*Q(x,z),*Q(u,v),c,ink,1)
R(-17.8,.45,17.8,18,white)
R(-16.9,.45,16.9,6.6,'#D0DFDF')
for xx in range(-16,17,3):ln(*Q(xx,.45),*Q(xx,6.6),glass,1)
R(-17.8,6.6,17.8,7.6,shade)
R(-7.75,-1.65,7.75,.35,'#6EADB7')
R(11.3,12.25,17.8,12.8,shade)
R(-17.8,17.5,17.8,18,shade)
R(-17.8,7.6,-17,17.5,light)
R(17,7.6,17.8,17.5,light)
for a in [-1,1]:
    for xx in range(0,17,3):
        line([Q(a*xx,18),Q(a*(xx+1.5),18.5+.09*xx),Q(a*(xx+3),18)],mute,1.5)
    ln(*Q(a*.55,18.7),*Q(a*20.5,20.6),roof,8)
    ln(*Q(a*.55,18.3),*Q(a*20.5,20.2),wood,2)
ln(650,660,1210,660,ink,2)
tx(930,337,'双片折顶     +20.60',21,orange,True,'mm')
tx(923,494,'球场     +7.60',22,ink,True,'mm')
person(834,564,12.2)
tx(930,619,'池厅     +0.45',21,ink,True,'mm')
para(648,744,['两片屋面在中间收低，谷线预留排水。','边区平台不进入球场上空。池底、楼板','和桁架只表达空间关系，做法待核。'],35,19)
# 看台临场侧
box(1295,525,1704,680,white,ink)
for i in range(11):
    box(1301+i*37,526,1330+i*37,679,shade)
for i in range(4):
    x=1294+i*103
    poly([(x,413),(x+52,361),(x+103,413),(x+103,468),(x,468)],'#E2E5E2',mute,1.5)
    poly([(x,468),(x+52,361),(x+103,468)],white,mute,1.5)
    ln(x+52,361,x+52,468,light,2)
    ln(x,468,x+103,468,ink,3)
for j in range(5):
    x=1295+j*103
    ln(x,410,x,680,mute,5)
    if j!=4:ln(x,516,x+36,469,mute,3)
    if j!=0:ln(x,516,x-36,469,mute,3)
for j in range(9):
    y=542+j*15
    for x in [1290,1393,1496,1599]:
        box(x,y,x+92,y+10,'#537589' if (x+j)%5 else '#B07B54',ink)
    ln(1289,y+12,1696,y+12,mute)
ln(1272,680,1730,680,ink,2)
para(1270,744,['以棚脊、谷点和支架控制折面。','分片衔接，后柱落在附房一侧。','图示四片为局部节奏，实际数量待核。'],35,19)
ln(65,857,1734,857,light)
title(66,900,'主要色样    /    在同一光线下检验明暗关系')
import re
palette=dict(re.findall(r'\|(M\d\d) [^|]+\|(#\w{6})\|',(p/'Material_Library_Plan.md').read_text('utf8')))
for j,(i,n) in enumerate([(1,'细砂墙'),(2,'分格板'),(3,'基座'),(4,'窗框'),(5,'外窗'),(7,'百叶'),(9,'屋面'),(13,'棚布')]):
    key=f'M{i:02d}'
    x=66+j*210
    box(x,943,x+190,1022,palette[key],light)
    tx(x,1048,key+'   '+n,19,ink,True)
    tx(x,1083,palette[key],18,mute)
foot('05','实景    P003、033、043、054、055、060、099–101    /    材料种类与颜色均为视觉推断')
save('05_体量与材料')
