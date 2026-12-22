"""从已实渲的图像、现场原片和测线路径制作图版。没有对渲染图改色。"""
from base import *
from PIL import Image,ImageDraw,ImageFont,ImageOps
from functools import lru_cache
import math
W=2380;gap=28;margin=64;col=(W-2*margin-gap)//2
ink='#1c2c3c';accent='#945128';muted='#465a65';stone='#f3f3ef'
def view(n):return next((p/'Preview').glob('%02d_*'%n))
def real(key):return next((r/'游戏地图现实参考图片').glob(key+'*'))
@lru_cache(None)
def font(size,bold):return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',size)
def word(x,y,t,size=33,color=ink,bold=False):
 fo=font(size,bold);assert draw.textlength(t,font=fo)+x<W-20,t
 draw.text((x,y),t,font=fo,fill=color)
def start(title,sub,h):
 global board,draw
 board=Image.new('RGB',(W,h),stone);draw=ImageDraw.Draw(board)
 draw.rectangle((65,53,80,128),fill=accent)
 word(110,41,title,64,ink,True);word(67,151,sub,32,muted)
 word(W-391,68,Z+'   /   v01',47,accent,True)
 draw.line((margin,219,W-margin,219),fill='#a2b1b1',width=3)
def show(file,x,y,w,h,fill=True):
 with Image.open(file if isinstance(file,Path) else view(file)) as raw:
    im=raw.convert('RGB')
    if fill:im=ImageOps.fit(im,(w,h),method=Image.Resampling.LANCZOS)
    else:im.thumbnail((w,h),Image.Resampling.LANCZOS)
    board.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2))
def finish(key):
 board.save(e/(key+'.jpg'),quality=95,subsampling=0,optimize=True)
 print(key,board.size)
def caption(xx,y,n,lab,sub):
 word(xx,y,'%02d'%n,37,accent,True);word(xx+83,y,lab,37,ink,True);word(xx,y+65,sub,29,muted)
def pair(y,a,b,H=581):
 for k,(n,title,sub) in enumerate([a,b]):
    xx=margin+k*(col+gap);show(n,xx,y,col,H);caption(xx,y+H+21,n,title,sub)
wide=W-2*margin

Z='G02'
def phot(n):
 t=(r/'01_Building_Analysis/Photo_Index.md').read_text('utf-8-sig')
 name=next(k for k in t.splitlines() if '| P%03d '%n in k).split('[')[1].split(']')[0]
 return r/'游戏地图现实参考图片'/name
def main(v,h):
 show(v,margin,250,wide,h,False)
def line(y,ff,left,right,sz=38):
 word(margin,y,left,sz,ink,True);word(margin+col+gap,y,right,sz,ink,True)
def first():
 start('轴线前庭','从图书馆看向教学门厅。树阵、景柱和两座休憩亭分列两边，中间留出 12 米通视带。',2270)
 main(1,1176)
 word(margin,1455,'从两端看中轴',38,ink,True)
 pair(1535,(2,'向东','从立春图书馆阶下看教学门厅。'),(3,'向西','隔着树池和石柱，能看到图书馆弧形入口。'),565)
 finish('前庭总览')
def compare():
 start('现场与模型','左侧为项目实景照片，右侧为 Blender 预览。镜头位置和焦距按现场视线估计。',3190)
 for j,(a,n,title,note) in enumerate([(5,1,'树阵与双亭','树池成列，中轴空出，斜向小径分隔种植岛。'),(19,5,'门内花槽','保留中央镂空星、侧星、飘带和球灯。'),(21,25,'题刻石柱','分层柱头、石身、勒脚、黑字与侧面挂幅。'),(87,36,'夜间东望','从树池向上试照，核对树冠与门厅的关系。')]):
    y=253+731*j
    show(phot(a),margin,y,col,575,False);show(n,margin+col+gap,y,col,575,False)
    word(margin,y+589,'P%03d    '%a+title,34,accent,True)
    word(margin+col+gap,y+589,'%02d    '%n+note,32,ink,True)
    if j<3:draw.line((margin,y+675,W-margin,y+675),fill='#c0cacc',width=2)
 finish('实景对读')
def posts():
 start('柱刻与树座','24 根景柱、16 座树池。刻字与绛红挂幅单独分组，字形和位置可替换。',2450)
 show(25,margin,250,col,1416,False)
 x=margin+col+gap
 show(7,x,250,col,612);caption(x,884,7,'柱间望西','石材压顶、竖向题刻和挂幅分别建模。')
 show(26,x,1034,col,632);caption(x,1683,26,'四面坐凳','石座、木条、转角石、草皮和对角地灯。')
 caption(margin,1683,25,'景柱近景','仅用照片中可辨的字句，未辨处留白。')
 pair(1840,(34,'树阵侧影','四排树池依照原场地定位。'),(9,'阶前树池','座面高于地面约 44 厘米。'),452)
 finish('柱刻与树座')
def huts():
 start('双亭与展窗','休憩亭按南北两处实位放样。梁下保留通路，侧面格扇、长凳与薄顶分别成组。',2660)
 pair(252,(6,'南亭正面','四柱支承，格扇留出通道。'),(21,'北亭梁架','主梁和次梁托住透光板，侧檐收水。'),658)
 pair(1086,(30,'南亭剖切','工作台切至亭中，可见格扇和座面高度。'),(20,'入口一侧的展窗','两面设玻璃护板，版面暂用可替换色块。'),626)
 pair(1886,(8,'北园小径','展窗沿斜路排列。'),(31,'绿岛分隔','北园展窗边的树向岛内退，避开挑檐。'),599)
 finish('双亭与展窗')
def joins():
 start('广场边缘与接头','相邻建筑沿用已确认版本。前庭新做衔接斜面、铺装分格和排水沟盖。',2650)
 pair(250,(4,'从主门进入','先沿斜铺进入，经过花槽两侧后转入正交广场。'),(22,'G01 门内','从原顺坡末端抬到广场铺石标高。'),635)
 pair(1060,(24,'L01 馆前','铺石到大阶前止步，图书馆南坡另做接头。'),(23,'T06 门厅','两侧坡道与中间广阶保持原位。'),637)
 pair(1872,(27,'排水沟与石缝','盖边、横肋和沟底分开，沟线避开通视带。'),(32,'树池水平剖切','平切高度 1.4 米，可见树干、灯位与柱脚分布。'),618)
 finish('铺装与接口')
def former():
 start('建模前后','左为两馆确认版，右为前庭完稿版。使用相同机位和工作台显示，未加载试光和临时材质。',3150)
 for j,(n,t1,t2) in enumerate([(1,'轴线俯视','树池、石柱和双亭对位'),(2,'图书馆向东','门厅视线保持通畅'),(3,'教学门厅向西','以弧门为对景'),(4,'斜入广场','雕塑和两侧展窗划分步行方向')]):
    y=255+j*709
    for col0,tag in enumerate(['校','后']):show(next(e.glob(tag+'%02d_*'%n)),margin+col0*(col+gap),y,col,573,False)
    line(y+585,0,'原    /    '+t1,'现    /    '+t2,34)
 finish('建模前后')
def orth():
 start('单区六面检查','使用工作台原始网格。平面图左为南、右为北，上为西。轴测图仅显示前庭本次新增构件。',3370)
 for j,(n,label) in enumerate([(11,'西侧'),(12,'东侧')]):
    y=247+j*344;show(n,margin,y,wide,267,True);word(margin,y+273,'%02d    '%n+label,32,ink,True)
 pair(954,(13,'南面','从主门一侧向北看。'),(14,'北面','从北侧小径向南看。'),426)
 show(15,margin,1530,wide,1084,False);word(margin,2630,'15    单区平面',32,ink,True)
 for i,(n,t) in enumerate([(16,'前庭轴测'),(17,'门内斜铺与花槽')]):
    x=margin+i*(gap+col);show(n,x,2706,col,554,False);word(x,3276,'%02d    '%n+t,32,ink,True)
 finish('单区六面')
def index():
 start('前庭审阅索引','01 至 36 为工程机位，37 至 40 为补拍近景。11 至 17、30 和 32 使用工作台显示，其余使用 Cycles。',4090)
 w0=(wide-3*gap)//4
 for num in range(1,41):
    y=254+((num-1)//4)*380;x=margin+((num-1)%4)*(w0+gap)
    show(num,x,y,w0,294,False)
    word(x,y+305,'%02d'%num,31,accent,True);word(x+67,y+305,view(num).stem.split('_',1)[1],30,ink,True)
 finish('审阅索引')
def pathboard():
 import csv
 start('行走路线与夜间视线','上图沿用 15 号单区平面。彩线取自实际检查的中心线，图左为南、右为北，上方为立春图书馆。',2270)
 ww=wide;hh=round(1580*ww/2950)
 show(15,margin,249,ww,hh)
 colors=['#a24229','#a24229','#125770','#125770','#46783f']
 def xy(x,y):return round(W/2+(y-33)*ww/134),round(249+hh/2+(x+88)*ww/134)
 def loc(u,v):return -116.07+(u+v)/math.sqrt(2),-28.47+(v-u)/math.sqrt(2)
 paths=[[loc(i,7.5),loc(i,37.5),(-87.235,6),(-87.235,44.53)] for i in [-2.46,2.46]]
 paths.extend([[(-87.235,44.53),(-60.44,44.53)],[(-87.235,44.53),(-109.94,44.53)],[(-87.235,44.53),(-87.235,72.888),(-111.46,72.888),(-111.46,94.66)]])
 measured=[]
 with (e/'walk.csv').open(encoding='utf-8-sig') as f:
    for row in list(csv.reader(f))[1:]:
        if '净空' in row[0]:measured.append([float(row[1]),float(row[2])])
 for k,pts in enumerate(paths):
    assert all(min(math.dist(pt,val) for val in measured)<.0001 for pt in pts[:-1])
    points=[xy(*pt) for pt in pts]
    draw.line(points,fill='white',width=17,joint='curve');draw.line(points,fill=colors[k],width=10,joint='curve')
    x,y=points[-1];draw.ellipse((x-15,y-15,x+15,y+15),fill=colors[k],outline='white',width=4)
 for x,k,t in [(90,0,'主门绕行花槽'),(688,2,'东西向两处大阶'),(1420,4,'北侧转向，止于前庭内')]:
    draw.line((x,1501,x+68,1501),fill=colors[k],width=10);word(x+95,1477,t,34,ink,True)
 pair(1568,(2,'日间东望','测线覆盖中轴、两侧步道和阶前。'),(36,'晚间东望','树池上照和门厅灯光仅用于预览。'),522)
 finish('步行与日夜')
def details():
 start('构造近景','补看原镜头边缘的沟盖、背檐雨管、南坡接头与北园展窗。镜头仅在出图时载入。',2024)
 pair(255,(37,'沟盖与短肋','边条衔接石材，条肋下留暗底。'),(38,'背檐、柱帽和管箍','落水管在柱侧下引，弯接到背沟。'),680)
 pair(1120,(39,'图书馆南坡','斜面与原 L01 坡脚顺接。'),(40,'北园树位复查','枝杈避开展窗的框架和挑檐。'),680)
 finish('构造近景')
tasks=[first,compare,posts,huts,joins,former,orth,pathboard,index,details]
for j in (list(map(int,sys.argv[1:])) or range(1,11)):tasks[j-1]()
