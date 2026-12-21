"""排版实际 Blender 预览与原始照片的图录。预览原件单独保存，图录内不裁模型视图。"""
from base import *
from PIL import Image,ImageFont,ImageDraw,ImageOps
from functools import lru_cache
import re
files={int(f.name[:2]):f for f in (p/'Preview').glob('*.png')}
old={int(f.name[1:3]):f for f in e.glob('原*.png')}
pics={}
for l in (r/'01_Building_Analysis/Photo_Index.md').read_text('utf-8-sig').splitlines():
    if l.startswith('| P') and '](../' in l:pics[l[2:6]]=r/l.split('](../',1)[1].split(')')[0]
bg='#f4f5f2';ink='#162b42';mut='#455d72';teal='#026d78';stroke='#c4d0d4';accent='#df922b'
@lru_cache(None)
def ft(sz,bd=False):return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bd else '')+'.ttc',sz)
def text(x,y,msg,z=33,c=ink,b=False,an='lm'):
 d.text((round(x),round(y)),msg,fill=c,font=ft(z,b),anchor=an)
def head(w,h,title,subtitle,tag):
 global sheet,d
 sheet=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(sheet)
 d.rectangle((66,51,82,110),teal)
 text(110,74,title,55,ink,True)
 text(w-66,76,tag,32,teal,True,'rm')
 text(110,151,subtitle,30,mut)
 d.line((66,199,w-66,199),stroke,3)
def place(key,x,y,w,h,rot=False):
 f=pics[key] if isinstance(key,str) else (old[-key] if key<0 else files[key])
 with Image.open(f) as im:
    a=ImageOps.exif_transpose(im).convert('RGB')
    if rot:a=a.transpose(Image.Transpose.ROTATE_270)
    a=ImageOps.contain(a,(w,h),Image.Resampling.LANCZOS)
    px=x+(w-a.width)//2;py=y+(h-a.height)//2
    sheet.paste(a,(px,py))
 return (px,py,a.width,a.height)
def label(x,y,no,title,detail=''):
 text(x,y,str(no),31,teal,True)
 text(x+95,y,title,35,ink,True)
 if detail:text(x+95,y+56,detail,27,mut)
def save(name):
 sheet.save(e/(name+'.jpg'),quality=95,subsampling=0,optimize=True)
 print(name,sheet.size)
def main():
 head(2480,2770,'看台及附房   /   从场内回望','九跨连续白棚    ·    七段分色座席    ·    八条通场梯    ·    两端附房与三座桥','F01     /     v01')
 place(1,66,237,2348,835)
 for i,(k,title,extra) in enumerate([(19,'中央跨桥与后桁架','分叉柱落在平台内，避开桥缝和纵向通道。'),(22,'蓝底红字座席','1,270 把座椅分色排布，踏步与座排分开建模。'),(4,'路侧柱廊','白色方柱与内退门窗，上方衔接中桥和平台。'),(7,'北端通场口','门洞下设斜道，连接桥下道路与场边。')]):
    x=66+i%2*1190;y=1125+i//2*820
    place(k,x,y,1158,680)
    label(x,y+726,'%02d'%k,title,extra)
 save('看台总览')
def proofs():
 head(2380,3332,'同机位对比   /   主体结构与分区建模','左为开工备份中的看台，右为本区完成版。两列沿用同一套检查相机。','F01     /     01')
 text(66,258,'原主体   /   第三阶段',36,mut,True)
 text(1205,258,'本次完成   /   第四阶段',36,teal,True)
 y=318
 for n,h,desc in [(1,407,'参照航拍恢复九个棚峰，两端附房围合，中部留出台口。'),(19,693,'柱脚、后桁架和悬挑梁落在原 +5.65 m 平台上。'),(22,693,'分级踏面、扶手、座椅和中央台口与原阶座轮廓对照。'),(4,693,'门窗、柱廊及踏步避让 C04 既有落管和桥墩。')]:
    place(-n,66,y,1108,h)
    place(n,1205,y,1108,h)
    label(66,y+h+57,'%02d'%n,desc)
    y+=h+126
 save('建模前后')
def ref():
 head(2360,3710,'实景对读   /   从场内到桥下','左列为项目照片，右列为 Blender 实际视图。拍摄方向和焦距存在差异。','F01     /     02')
 for j,(ph,n,t,nt) in enumerate([('P003',1,'场内正面','九个棚峰、两端附房、中央台口、座席分色'),('P031',19,'桥孔和棚下','玻璃栏、白色圆管柱、三角桁架与分叉支撑'),('P030',4,'沿路门面','深色门窗与内退柱廊，商户字牌留空'),('P060',34,'背侧结构','上弦随折线起伏，撑杆向柱脚收拢')]):
    y=237+j*865
    place(ph,66,y,1097,726)
    place(n,1197,y,1097,726)
    label(66,y+779,ph,t)
    text(1197,y+779,'%02d    %s'%(n,nt),31,teal,True)
 save('实景对读')
def sections():
 head(2560,3306,'交通与剖面   /   从教学楼到场边','首层与平台层平面均为左南右北，上方朝向教学楼。下排为切开实体后的剖面。','F01     /     03')
 for j,(k,title,nt) in enumerate([(29,'首层平面    +2.13 m','南端升降入口与坡道、路侧房间、柱廊和北通场口'),(30,'平台层平面    +6.384 m','三处桥头留口、柱网、中央高台和两端平台')]):
    y=251+j*958
    label(66,y,'%02d'%k,title)
    text(2494,y,nt,30,mut,False,'rm')
    place(k,66,y+61,2428,840,True)
 for i,(k,t) in enumerate([(31,'中桥与台口纵向关系'),(32,'阶梯、座席与悬挑桁架')]):
    x=66+i*1230
    label(x,2213,str(k),t)
    place(k,x,2275,1198,933)
 text(66,3250,'尺寸为建模取值。顶棚高点 +14.40 m，桥面和看台平台 +5.65 m，附房地坪 +0.45 m。',29,mut)
 save('分层与剖面')
def junction():
 head(2590,2430,'三处接楼   /   教学楼到看台','平面在 +6.318 m 处剖切，左南右北。三桥东端和平台同高，桥下为南北向车道。','F01     /     04')
 with Image.open(e/'实测三桥接缝俯剖.png') as f:
    im=ImageOps.contain(f.convert('RGB'),(2458,756),Image.Resampling.LANCZOS)
    sheet.paste(im,(66,290))
 for i,(y,n,w) in enumerate([(8.76,'南直桥',7.30),(46.72,'中央开孔桥',16.06),(86.14,'北直桥',7.30)]):
    x=66+im.width*(.5+(y-44.53)/138)
    text(x,250,n+'    %.2f m'%w,31,teal,True,'mm')
    d.line((x,278,x,341),fill=teal,width=4)
    d.ellipse((x-6,335,x+6,347),teal)
 for j,(k,t) in enumerate([(18,'从南桥往看台'),(27,'中桥孔口及柱脚'),(20,'北桥与端台')]):
    x=66+j*828
    place(k,x,1065,801,520)
    label(x,1640,str(k),t)
 for j,(k,t,des) in enumerate([(9,'南端升降入口','地坪缓坡引至井道前，平台层另设门套和呼梯盒。'),(8,'北端通场口','从跑道侧回望西侧道路，近端坡道向外下降。')]):
    x=66+j*1240
    place(k,x,1733,1218,494)
    label(x,2302,'%02d'%k,t,des)
 save('三桥通行')
def index():
 head(2820,3690,'看台及附房   /   全部检查机位','01–10   建筑与通行        11–17   四面、顶视及轴测        18–28   接桥和节点        29–40   剖面及近景','F01     /     40')
 for k,f in sorted(files.items()):
    j,i=divmod(k-1,5);x=66+i*542;y=239+j*429
    d.rectangle((x,y,x+520,y+328),fill='#e3e8e7')
    place(k,x,y,520,328)
    text(x,y+375,'%02d'%k,26,teal,True)
    text(x+59,y+375,f.stem[3:],26,ink,True)
 save('审阅索引')
if __name__=='__main__':
 for key,fn in [('main',main),('proofs',proofs),('ref',ref),('sections',sections),('index',index),('junction',junction)]:
    if len(sys.argv)==1 or key in sys.argv:fn()
