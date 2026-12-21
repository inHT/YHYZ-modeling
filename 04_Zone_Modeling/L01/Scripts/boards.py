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

Z=sys.argv[1];one=Z=='L01';east=p
if not one:p=p2;e=e2
def phot(n):
 t=(r/'01_Building_Analysis/Photo_Index.md').read_text('utf-8-sig')
 name=next(k for k in t.splitlines() if '| P%03d '%n in k).split('[')[1].split(']')[0]
 return r/'游戏地图现实参考图片'/name
def est(n):return next((east/'Preview').glob('%02d_*'%n))
def hero(v,lo,hi,h=967):
 show(v,margin,250,wide,h,False)
 word(margin,h+281,lo,40,ink,True);word(margin,h+350,hi,31,muted)
def tab(y,title,v,t,v2,t2,h=533,fill=False):
 word(margin,y,title,38,ink,True)
 for j,(im,txt) in enumerate([(v,t),(v2,t2)]):
    xx=margin+j*(col+gap);show(im,xx,y+75,col,h,fill);word(xx,y+h+164-72,txt,29,muted)
if one:
 start('立春图书馆    /    东馆','L01     东向主入口与四层阅览空间     ·     实际工程预览     /     临时材质与试光',2283)
 hero(24,'01     折檐沿暖色竖栅起伏，横窗下方是入口宽弧','入口台面 +1.35 m，中央缓弧净跨 24 m。东馆北侧接 C01，西侧首层与夹层都通往低厅。',940)
 pair(1412,(7,'共享大厅','从入口向西看，二层阅览廊环绕挑空。'),(8,'回望东窗','主阶到达二层，玻璃栏杆在柱列外侧收口。'),650)
 finish('东馆总览')
 start('东立面    /    现场与模型','左列为项目现场照片，右列为本次 Blender 预览。两列拍摄位置不同，照片中的树阵、地面与景柱归前庭。',2480)
 tab(254,'入口中段',phot(11),'P011    宽弧、金色馆名和竖向深肋。',4,'04    字形近似，弧后另设内退玻璃门厅。',518)
 tab(970,'南段长墙',phot(51),'P051    上部木色格栅和折檐转角。',3,'03    连续横窗、分组竖窗和首层外墙。',535)
 tab(1703,'前庭斜望',phot(20),'P020    北端连廊、墙体分缝与入口的位置关系。',2,'02    白色墙板与檐口的收边按透视估计。',536)
 finish('实景对读')
 start('从大阶到阅览层','实际结构节点     /     本轮独立工程保存到东馆完成时，西厅详见 L02。',2488)
 pair(276,(5,'入口门廊','灰色拱带之内，门扇和分片玻璃独立建模。'),(6,'大阶与侧坡','九级大阶与南侧坡台共用 +1.35 m 入口。'))
 pair(1021,(20,'楼梯换向','高首层采用双跑，上部延续原楼板洞口。'),(22,'阅览室','按模型书架位置分区，桌椅与书格为推定。'))
 pair(1760,(10,'屋檐转角','竖栅随檐口截高，保留端部折回。'),(9,'北端接廊','平台和原 C01 搭接，连接处不另铺第二层板。'),534)
 finish('节点详查')
else:
 start('立春图书馆    /    两馆总览','L01   东侧阅览馆      +      L02   西侧下沉厅     ·     两馆按顺序保存，以下为实际工程试光。',2448)
 hero(est(24),'L01     四层东馆与共享入口','面向前庭的横窗、金字、弧带和格栅依据现场照片。前庭道路、景柱和植栽留待 G02。',945)
 tab(1425,'L02     折角低厅和下沉座席',1,'西侧低屋面接入东馆，侧面保留两处入口。',3,'沿阶梯基座试排 9 排共 252 席，容量与用途待核。',698)
 finish('两馆总览')
 start('西厅    /    空间与结构','依据原模型的下沉台、折角、两侧梯和梁位建立。座椅、屏幕、顶板与内装均为可替换方案。',2456)
 pair(265,(3,'从后排看台口','舞台标高 −1.20 m，下沉底板 −1.95 m。'),(4,'从台上看共享口','座席后方与东馆首层同高，保留 10 m 共享口。'))
 pair(1021,(7,'阶梯与侧道','每个席台高差 0.30 m，通道补半级。'),(23,'侧廊临边','玻璃护栏沿基坑布置，舞台侧留出周转通道。'))
 pair(1777,(20,'夹层梯','从首层经 +4.275 m 半平台折回。'),(19,'二层侧台','两侧夹层在 +7.20 m 接东馆。'),500)
 finish('西厅内景')
 start('低厅    /    造型依据','P070、P079 拍摄地点未确认，限于比较校园常用的木饰面、门窗和灯具。入口位置、座席数与装修不据此定案。',2440)
 tab(258,'前厅的墙面和门',phot(70),'P070    深色框、浅木墙面与双扇门。',8,'08    双跑梯和夹层按原模型与实际高差补全。',520)
 tab(974,'通高前厅',phot(79),'P079    灰色石材地坪及入口亮窗。',6,'06    侧门结合分格玻璃和悬挑雨篷。',505)
 tab(1674,'折角与背面',5,'05    折面按原控制点定位，未确认实际开窗。',9,'09    原后门外增加平台和踏步。',523)
 finish('设计对读')
 start('东馆与低厅    /    接口','同一份 L02 工程     ·     下沉厅与首层共用门厅，主馆西墙只在 L01 建一次。',2310)
 hero(24,'24     报告厅、首层和四层阅览馆的连通关系','剖切视图截开墙与楼板，可以直接对照夹层、原台口和低屋面。',870)
 pair(1350,(21,'从高馆看西厅','共享口下地坪连续，保留前厅通高空间。'),(10,'两段屋面','低屋面向中沟找坡，机组退让高馆上窗。'),706)
 finish('两馆接口')
start('建模前后    /    '+('东馆' if one else '低厅'),'左列为开工底稿，右列为当前实模。临时材质、视角和照明可能有差异。',2492)
for j,(i,ttl) in enumerate(([(1,'前庭立面'),(4,'入口与题字'),(7,'通高大厅')] if one else [(1,'折面与高窗'),(3,'台口和下沉空间'),(4,'阶梯和共享入口')])):
 first=next(e.glob(('ZL1_' if one else '原')+'%02d_*.png'%i))
 tab(266+j*730,ttl,first,'开工时   /   '+('G01 v01' if one else 'L01 v01'),i,'本次   /   '+Z+' v01',519)
finish('建模前后')
start('独立检查    /    立面、平面与剖面','单区工作台     ·     '+('北廊接口和西厅需在全景中查看。' if one else '东侧为共享面，独立视图移去东馆。剖切时保留相邻区域。'),2794)
for j,(i,t1,t2) in enumerate([(11,'东立面' if one else '西立面','西立面' if one else '东面看内侧'),(13,'南端','北端'),(15,'屋顶平面','整体轴测')]):
 tab(260+j*620,'0'+str(j+1)+'    /    '+['前后','两侧','俯瞰'][j],i,t1,i+1,t2,416)
show(17,margin,2145,wide,508,False);word(margin,2679,'04    /    '+('四层厅剖面' if one else '报告空间剖面'),34,ink,True)
finish('单区六面')
start('预览索引    /    '+('东馆' if one else '低厅'),'全尺寸 PNG 与机位按编号对应，11 至 17 为工作台视图。',2980)
for j in range(24):
 xx=margin+(j%4)*571;yy=256+j//4*448
 show(j+1,xx,yy,539,354,False)
 word(xx,yy+369,view(j+1).stem.replace('_','   '),29,ink,True)
finish('审阅索引')
