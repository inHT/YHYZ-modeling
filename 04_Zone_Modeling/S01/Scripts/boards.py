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

Z=sys.argv[1];p=w/Z;e=p/'Evidence';ix=zones.index(Z)
title=['躬耕楼①','躬耕楼②','躬耕楼③'][ix]
detail=['低位入口与端廊分开','首层南门退入格栅带','短翼竖栅在东南角转折'][ix]

def phot(n):
 t=(r/'01_Building_Analysis/Photo_Index.md').read_text('utf-8-sig')
 name=next(k for k in t.splitlines() if '| P%03d '%n in k).split('[')[1].split(']')[0]
 return r/'游戏地图现实参考图片'/name
def main(v,h):
 show(v,margin,250,wide,h,False)
def line(y,ff,left,right,sz=38):
 word(margin,y,left,sz,ink,True);word(margin+col+gap,y,right,sz,ink,True)


def label(x,y,cap,sub):
 word(x,y,cap,36,ink,True);word(x,y+58,sub,29,muted)
def dual(y,lft,rgt,h=660):
 for k,(pic,name,expl) in enumerate([lft,rgt]):
    x=margin+k*(col+gap)
    show(pic,x,y,col,h,False)
    label(x,y+h+17,name,expl)
def overall():
 start(title+'   /   从街道到内院','五层南翼     ·     两端各设一座折返梯     ·     '+detail,3100)
 show(1,margin,247,wide,1248,False)
 dual(1548,(2,'西山墙','方孔、竖题、圈号与四层临空端廊'),(3,'短翼与内院','组合窗、竖向格片与外廊共享层高'),637)
 dual(2350,([9,25,27][ix],detail,['背墙卷帘为可换收端，未继续推断地下空间。','外挑雨篷与两侧返墙包出入口前室。','竖向格片遮挡转角第一樘高窗。'][ix]),(7,'从南折廊进入','接板压条保留，入口前后无重复栏板。'),586)
 finish('单栋总览')
def axes():
 start(title+'   /   立面与屋面','分区独立显示     ·     立面、屋顶及轴测均来自同一独立工程',2830)
 dual(250,(11,'西   /   临街','墙体连到山尖，四层端廊向外开放。'),(12,'东   /   与 S04 分界','折廊单独管理，图中保留敞开的接口。'),750)
 dual(1172,(13,'南   /   短翼与长廊','格片夹窗，外廊每跨用柱定位。'),(14,'北   /   楼梯窗与大室','半层窗与室内开窗不在同一标高。'),560)
 dual(1911,(15,'俯视   /   屋面','主脊、长坡、前坡与短翼低坡分开排水。'),(16,'轴测   /   体量','南端短翼、内凹开廊与主楼组成折角。'),763)
 finish('单区六面')
def compare():
 start(title+'   /   参考与实模','左列为现场原片，右列为 Blender 试光。楼栋归属与推定细节见本栋报告。',2840)
 dual(258,(phot(90 if not ix else 15),'P090   /   ①楼近景' if not ix else 'P015   /   沿街组团','按方孔、题字和端廊位置比较。'),(2,title+'   /   实模','题字及圈号可在 ID 集合单独替换。'),791)
 dual(1212,(phot(92 if not ix else 95),'P092   /   深框与竖栅' if not ix else 'P095   /   深框与竖栅','组团通用的窗间深带与侧格。'),(10,'窗组   /   实模','两层一组的窗下挑台和金属菱网。'),630)
 dual(2027,(phot(14),'P014   /   西南角','对读沿街实墙、挑檐及屋面高差。'),(1,'临街轮廓   /   实模','视点取相近方向，未作相机精确反求。'),660)
 finish('照片对读')
def structure():
 start(title+'   /   两端双梯与房间','三层水平剖切     ·     北在上，东向接 S04     ·     深色为从网格实际截得的切面',3080)
 show(17,margin,244,wide,1168,False)
 label(margin,1445,'从西向东','西梯、两列隔间、第一大室、中间小室、第二大室、东梯。南短翼由走廊独立进出。')
 dual(1602,(19,'西梯纵剖','半层平台贴北窗，折返侧以实体中墙分隔。'),(6,'西梯入口','内开门扇避开通行带，两梯段各十三个高差。'),695)
 dual(2459,(24,'东梯厅','通往同层走廊，窗洞与中间平台错层。'),(5,'沿主廊向东','条板顶、横灯及开口按各自柱跨分段。'),463)
 finish('双梯与分间')
def evolution():
 start(title+'   /   深化前后','左列为 S04 交接版中的主体白模，右列为本次深化的同栋建筑。',2740)
 for j,(k,txt) in enumerate([(16,'单区轴测'),(17,'三层平切'),(4,'北面窗组')]):
    x=margin
    for t0,f0 in enumerate([next(e.glob('原%02d_*'%k)),view(k)]):
        show(f0,x,265+817*j,col,693,False)
        word(x,972+817*j,txt+'     /     '+('开工前' if t0==0 else '深化后'),34,ink,True)
        x+=col+gap
 finish('前后对照')
def index():
 total=[24,25,27][ix]
 start(title+'   /   审阅索引','共 %d 张。编号对应 Preview 目录和工程相机。第 17 至 19 张为剖切，第 22 张为临时夜景。'%total,283+451*math.ceil(total/3))
 ww=(wide-gap*2)//3
 for j in range(total):
    y=258+(j//3)*451;x=margin+(j%3)*(ww+gap)
    show(j+1,x,y,ww,370,False)
    word(x,y+381,view(j+1).stem.replace('_','    '),31,ink,True)
 finish('审阅索引')
def trio():
 start('南组团   /   躬耕楼①②③','三翼临街面与南折廊     ·     同一累计工程',2580)
 show(25,margin,257,wide,1163,False)
 cols=(wide-gap*2)//3
 for j,zone in enumerate(zones):
    x=margin+j*(cols+gap)
    show(next((w/zone/'Preview').glob('02_*')),x,1470,cols,638,False)
    word(x,2146,zone+'    /    躬耕楼'+'①②③'[j],40,ink,True)
    word(x,2226,['临街低位入口，独立挑檐与墙题','南侧入口内退，廊柱间留出入庭台阶','东南角竖栅转折，短檐在端部后退'][j],31,muted)
 draw.line((margin,2341,W-margin,2341),fill='#a2b1b1',width=3)
 word(margin,2386,'累计工程设有「南三翼 · 合看」和三栋单区视图层。',36,ink,True)
 word(margin,2460,'白色背景体块含未深化的相邻分区。试光、玻璃和铺面效果仅用于审阅。',31,muted)
 finish('三翼总览')
if __name__=='__main__':
 for name in sys.argv[2:] or ['overall','axes','compare','structure','evolution','index']+(['trio'] if ix==2 else []):globals()[name]()
