"""西梯核对页。直接引用实景与本轮渲染，方向图来自复验清单中的坐标。"""
import csv,json
from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V03';v=p/'Preview/V03'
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
sheet(2260,1094)
label(50,75,'T01   /   西侧封闭楼梯间',52,teal,True)
label(2205,83,'外廊向北看     ·     入口及半层窗',32,gray,False,'rm')
for j,(desc,f) in enumerate([('实景    /    用户提供的楼梯口照片',root/'游戏地图现实参考图片/楼梯口.jpg'),('修订模型    /    首层门厅，按要求取消外露红管',render(30))]):
 x=50+1100*j
 photo(f,x,153,1060,795)
 label(x,1017,desc,31,teal if j else gray,True)
out.save(e/'楼梯口实景对照.jpg',quality=96,subsampling=0)
sheet(2240,1520)
label(58,78,'T01   /   西梯走向与平台位置',48,teal,True)
label(2182,80,'二层至三层     ·     图面北向为 +Y     ·     模型尺寸',28,gray,False,'rm')
d.line((58,151,2182,151),fill='#96b5b3',width=2)
def xy(x,y):return (int(476+(x+44.94)*113),int(270-(y+6.95)*113))
def rect(a,b,c,t,fill,edge=None,w=2):
 d.rectangle([xy(a,t),xy(b,c)],fill=fill,outline=edge,width=w)
def arrow(x,y,dy):
 a,b=xy(x,y);v=1 if dy<0 else -1
 d.polygon([(a,b),(a-15,b-28*v),(a+15,b-28*v)],fill=red)
def level(tag):return bounds('T01_F02_'+tag)
for j in range(1,5):
 a,b,c,n,bt,top=bounds(f'T01_F{j:02d}_贴窗半层平台')
 plane=bounds('T01_F01_西梯北窗墙')[2]
 assert abs(n-plane)<.00001 and abs(n-c-2.1)<.00001
 assert abs(top-(2.40+(j-1)*3.9))<.00001
 assert abs(bounds(f'T01_F{j:02d}_半层窗框')[4]-top-.82)<.00001
north=level('北上梯段');back=level('南返梯段');wall=level('梯间中墙')
L,R=north[0],back[1];start=north[2];end=north[3]
sides=level('梯间侧墙');lip=level('梯厅廊墙')
rect(L,R,lip[3],start,'#eeeae1')
for a,b in [(sides[0],L),(R,sides[1])]:rect(a,b,lip[3],sides[3],teal)
rect(*wall[:4],teal)
rect(*bounds('T01_F01_西梯北窗墙')[:4],teal)
a,b=level('半层窗框')[:2];rect(a,b,-7.25,-6.95,'#cae7f0','#477482')
rect(*level('贴窗半层平台')[:4],'#dcefed',teal)
for j,g in enumerate([north,back]):
 a,b=g[:2];x=(a+b)/2
 rect(*g[:4],'#ffffff',teal)
 for i in range(1,12):
    y=start+i*.30;d.line([xy(a,y),xy(b,y)],fill='#8ca7a7',width=2)
 for i,txt in enumerate(['向北上行','向南折返']):
    if i!=j:continue
    u,w=xy(x,-11.3)
    d.rounded_rectangle((u-83,w-22,u+83,w+22),7,fill='#f9faf8')
    label(u,w,txt,26,teal,True,'mm')
for xx,yy in [(-45.93,-10.0),(-43.95,-12.53)]:arrow(xx,yy,1 if xx<-45 else -1)
for pts in [[(-44.94,-16.49),(-44.94,-14.89),(-45.93,-14.13),(-45.93,-11.70)],[(-45.93,-10.92),(-45.93,-8.91),(-43.95,-8.91),(-43.95,-10.92)],[(-43.95,-11.70),(-43.95,-13.86)]]:
 d.line([xy(*pt) for pt in pts],fill=red,width=6,joint='curve')
for x0,x1 in [(-47.03,-45.84),(-44.04,-41.62)]:rect(x0,x1,lip[2],lip[3],teal)
for a in [-45.78,-44.10]:d.line([xy(a,lip[2]),xy(a+(-.06 if a<-45 else .29),lip[2]-.77)],fill='#ac7b46',width=8)
label(475,1462,'南面外廊与门组',29,teal,True,'mm')
label(83,762,'西',28,gray,True);label(828,762,'东',28,gray,True)
photo(render(31),934,209,630,543)
photo(render(33),1582,209,602,543)
label(930,800,'上行看窗',30,teal,True);label(1580,800,'转身平台贴窗',30,teal,True)
d.line((930,863,2180,863),fill='#96b5b3',width=2)
for j,(step,name,detail) in enumerate([('01','二层南侧入梯','+4.35 m   /   从居中门进入左侧梯段，向北上行。'),('02','半层平台转身','+6.30 m   /   进深 2.10 m，北缘与窗墙内面重合。'),('03','南返抵达三层','+8.25 m   /   沿实体中墙另一侧向南返回。')]):
 yy=965+j*148;label(930,yy,step,36,red,True);label(1020,yy,name,33,teal,True);label(1020,yy+57,detail,28,gray)
label(930,1437,'左图按模型坐标绘制，合并展示同一层间的两跑。门扇为示意。',26,gray)
out.save(e/'南北走向核对.png')
# 同一机位在 v02、v03 工程分别渲染。对读时按原有画幅等比放置。
sheet(2420,2098)
label(45,71,'T01   /   走廊门墙修订',49,teal,True)
label(2365,79,'首层、二层及原凹槽位置     ·     同机位对照',30,gray,False,'rm')
for a,t in [(45,'修订前    /    v02'),(1230,'本次修订    /    v03')]:label(a,161,t,29,teal,True)
for j,(i,desc) in enumerate([(37,'首层保留两组双开门'),(9,'二层至五层各设一组居中门'),(41,'五层全部移除梯口立管，墙面和踢脚线接至教室')]):
 y=203+j*614
 for x,f in [(45,next(e.glob('Prev%02d_*'%i))),(1230,render(i))]:
    photo(f,x,y,1140,530)
 label(1210,y+563,desc,30,teal,True,'mm')
out.save(e/'修订前后.jpg',quality=96,subsampling=0)
sheet(2144,2130)
label(52,72,'T01   /   西梯门组分层核对',48,teal,True)
label(2092,78,'各层同机位    ·    v03',31,gray,False,'rm')
for j,idx in enumerate([37,9,38,39,40]):
 code='F%02d'%(j+1);left=50 if j%2==0 else 1088;top=163+j//2*646
 photo(render(idx),left,top,1006,470)
 label(left+4,top+529,code+'    /    '+('两组并列' if not j else '一组居中'),29,teal,True)
label(1098,1513,'入口与走廊',36,teal,True)
for j,t in enumerate(['门洞宽 1.80 m，沿用浅木色双扇门。','楼上各层门洞中心与梯间中线重合。','廊面接至教室墙，踢脚线在门洞处断开。','五层梯口均已移除立管、抱箍和支架。']):
 label(1098,1616+j*80,t,28,gray)
out.save(e/'逐层核对.jpg',quality=96,subsampling=0)
