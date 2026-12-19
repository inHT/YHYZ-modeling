"""按实际渲染帧、项目实景和重开记录排版。"""
import csv,json
from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
p=Path(__file__).resolve().parents[1];e=p/'Evidence';v=p/'Preview'
root=p.parents[1]
rows={x['对象']:x for x in csv.DictReader((e/'root.csv').open(encoding='utf-8-sig'))}
def bounds(name):return [float(rows[name][k]) for k in ('西','东','南','北','底','顶')]
def render(j):return next(v.glob('%02d_*.png'%j))
def sheet(w,h):
 global out,d
 out=Image.new('RGB',(w,h),'#f9faf8');d=ImageDraw.Draw(out)
def label(x,y,s,n=28,c='#21383d',bold=False,align='lm'):
 f=ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',n)
 d.text((x,y),s,fill=c,font=f,anchor=align)
def photo(f,x,y,w,h):
 with Image.open(f) as im:
    a=ImageOps.exif_transpose(im).convert('RGB')
    a.thumbnail((w,h),Image.Resampling.LANCZOS)
    out.paste(a,(x+(w-a.width)//2,y+(h-a.height)//2))
teal='#06625b';red='#b94f29';gray='#52696e'

import sys
sys.path.insert(0,str(p.parent/'T01/Scripts'))
from proof import photos
data=json.loads((e/'root.json').read_text('utf8'))
def write(fn):
 out.save(e/(fn+'.jpg'),quality=95,subsampling=0)
def title(w,t,rt):
 label(52,71,'T05     /     '+t,48,teal,True)
 label(w-52,77,rt,28,gray,False,'rm')
 d.line((52,142,w-52,142),fill='#a7bdb9',width=2)
sheet(2340,1788)
title(2340,'教学东侧通廊','分区建模     ·     v01     /     建筑检查')
photo(render(1),52,184,1462,984)
photo(render(5),1544,184,744,520)
photo(render(13),1544,732,744,436)
for j,(i,txt) in enumerate([(8,'东西向封闭梯'),(10,'二层短梯与桥口'),(32,'院侧柱廊')]):
 x=52+754*j
 photo(render(i),x,1201,726,470)
 label(x+363,1725,txt,31,teal,True,'mm')
write('分区总览')
sheet(2260,2906)
title(2260,'教学东廊的实景依据','左列为校园照片    /    右列为模型试光')
for j,(k,i,txt) in enumerate([(60,6,'南端山墙的窄宽花格与下部门洞'),(32,2,'路侧竖窗、外悬窗扇、挑廊与桥下车道'),(12,32,'庭院的双层白框、灰色栏板和条片吊顶')]):
 y=182+j*887
 d.rectangle((52,y,1113,y+777),fill='#e8eeed')
 d.rectangle((1148,y,2208,y+777),fill='#e8eeed')
 photo(photos[k],52,y,1061,777)
 photo(render(i),1148,y,1060,777)
 label(52,y+823,'P%03d     /     '%k+txt,29,teal,True)
 label(1148,y+823,'视图 %02d     /     '%i+render(i).stem[3:],29,gray)
label(52,2852,'院落编号、门窗数量及开启角度无实测依据。桥面、看台与相邻三翼仅展示现有主体。',26,gray)
write('实景对照')
sheet(2238,3212)
title(2238,'同机位建模前后','左列为 T01 确认时的东廊    /    右列为 T05 v01')
for j,(k,txt) in enumerate([(1,'南端楼梯间与端墙花格'),(5,'三联窄窗、上悬扇、挑台和檐口'),(10,'桥头短梯与扶手'),(13,'院侧栏杆、吊顶与东梯门厅')]):
 y=179+j*757
 for x,fn in [(52,next(e.glob('Old%02d_*.png'%k))),(1134,render(k))]:
    photo(fn,x,y,1052,677)
 label(1119,y+712,txt,30,teal,True,'mm')
write('阶段对读')
# 在同一页核对四翼东梯、首层与标准层入口。
sheet(2300,2184)
title(2300,'东梯逐翼核对','首层两组双开门    /    二至五层各一组居中')
for j,(k,txt) in enumerate([(8,'一翼东梯    /    首层向东上行'),(9,'二翼东梯    /    半层转身处紧邻三联窗'),(38,'三翼东梯    /    二层门厅与廊墙'),(39,'四翼东梯    /    首层两组门')]):
 x=52+(j%2)*1114;y=168+(j//2)*804
 photo(render(k),x,y,1082,714)
 label(x+541,y+752,txt,30,teal,True,'mm')
d.line((52,1802,2248,1802),fill='#a7bdb9',width=2)
for j,t in enumerate([.45,4.35,8.25,12.15]):
 x=80+560*j
 label(x,1880,'第 %d 座东梯'%(j+1),28,gray,True)
 levels=[]
 for i in range(1,5):
    w0=bounds('T05_F01_东梯%d东窗墙'%(j+1))
    b=bounds('T05_F%02d_东梯%d贴窗半层平台'%(i,j+1))
    assert abs(b[1]-w0[0])<.00001 and abs(b[1]-b[0]-2.1)<.00001
    levels.append(b[-1])
 label(x,1948,'Y   %+.2f m'%((b[2]+b[3])*.5),34,teal,True)
 label(x,2010,'半层平台标高 / m',23,gray)
 label(x,2066,'   ·   '.join('%.2f'%z for z in levels),25,gray)
label(80,2134,'四座梯间均沿 X 轴折返，平台东边与窗墙内面同在 X = 26.71 m。',26,gray)
write('四座东梯')
sheet(2350,1880)
title(2350,'二层接桥与桥下车道','视图 31、37 的剖切位置分别穿过桥面实带及中央孔')
for j,(k,txt) in enumerate([(31,'实体带    /    八级至桥面'),(37,'中孔    /    保留上下通透')]):
 x=54+1138*j
 photo(render(k),x,186,1104,547)
 label(x+550,780,txt,31,teal,True,'mm')
for j,k in enumerate([11,20]):photo(render(k),54+1138*j,845,1104,690)
for j,(a,b) in enumerate([('二层楼面','+4.35 m'),('三处桥面','+5.65 m'),('桥口最小采样净高','%.2f m'%min(x[4] for x in data['bridge'])),('桥下车道采样净高','4.85 m')]):
 x=73+577*j
 label(x,1628,a,28,gray)
 label(x,1700,b,42,teal,True)
label(73,1810,'剖面取自存盘工程。T05 负责梯段、平台与桥口构架。C04 桥面、桥孔和 F01 看台保留主体版。',27,gray)
write('接桥核对')
sheet(2620,3530)
title(2620,'40 张审阅图索引','39 个审查机位    /    1 张接楼线框')
for index,i in enumerate([1,6,2,5,3,17,36,4,32,14,13,33,7,8,9,38,39,10,11,12,15,20,34,35,16,18,19,26,27,21,22,23,24,25,28,29,30,31,37,40]):
 x=50+505*(index%5);y=175+416*(index//5)
 d.rectangle((x,y,x+486,y+344),fill='#e9eeed')
 photo(render(i),x,y,486,344)
 label(x+8,y+375,render(i).stem.replace('_','    '),25,teal,True)
write('审阅索引')
