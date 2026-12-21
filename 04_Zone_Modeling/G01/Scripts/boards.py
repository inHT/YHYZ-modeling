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
 word(W-391,68,'G01   /   v01',47,accent,True)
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
def pair(y,a,b,H=623):
 for k,(n,title,sub) in enumerate([a,b]):
    xx=margin+k*(col+gap);show(n,xx,y,col,H);caption(xx,y+H+21,n,title,sub)
wide=W-2*margin
def photo(n,rect,x,y,w,h):
 with Image.open(real(n)) as raw:
    im=raw.convert('RGB').crop(rect)
    im=ImageOps.fit(im,(w,h),method=Image.Resampling.LANCZOS)
    board.paste(im,(x,y))
def samefit(file,x,y,w,h):
 draw.rectangle((x,y,x+w-1,y+h-1),fill='white')
 show(file,x,y,w,h,False)
def titleline(y,t,st):
 word(margin,y,t,37,ink,True)
 word(margin,y+57,st,29,muted)
def caption2(y,first,sec):
 for j,st in enumerate([first,sec]):word(margin+j*(col+gap),y,st,30,ink,True)
def board1():
 start('临街主门    /    从街口进入校园','面向西南的主门沿原斜街界布置。正面以金属竖肋连接两片折墙，门卫窗退入门洞两侧。',2708)
 show(1,margin,249,wide,946)
 caption(margin,1214,1,'临街正面','左侧景石与右侧题壁分开布置。横向门楣悬出，竖肋在檐下向内折回。')
 pair(1353,(3,'东侧转角','墙面随街口折转，右侧留出题壁和花池。'),(9,'穿门入校','两侧伸缩门处于收拢状态，内侧可见木格与玻璃窗。'),572)
 show(36,margin,2066,wide,568)
 word(margin,2641,'36    暮色试光',37,ink,True)
 word(margin+334,2647,'照明、材质和枝叶仅供本轮看样，未写入主工程。',30,muted)
 finish('主门总览')
def board2():
 start('正门实景与模型对读','每组左图是项目现场原片局部，右图是 Blender 模型。只核对建筑与门前固定构件。',3220)
 for i,(fn,rect,n,a0,a1) in enumerate([
    ('正门',(867,815,3457,1825),1,'P104    竖肋门楣、左右折墙、两处题名','01    按原柱网和两处后阶控制位置'),
    ('IMG_20260113_143129',(2640,820,4080,2210),10,'P019    校园一侧的转角、木格与折墙','10    背面留素，通道侧设内退玻璃'),
    ('IMG_20260113_141744',(2304,810,4096,2000),8,'P016    阶形花池与方形题板','08    六块石板，中间四块独立金字'),
    ('IMG_20260113_141756',(900,780,3670,2130),26,'P017    景石背面、球墩与木花箱','26    仅保留圆印轮廓，未猜写背面小字'),
    ('正门',(963,1405,1778,1742),7,'P104    左低肩、右侧圆角的校名石','07    题字采用近似字体，石材为试样')]):
    yy=249+i*588
    photo(fn,rect,margin,yy,col,492)
    show(n,margin+gap+col,yy,col,492,False)
    caption2(yy+508,a0,a1)
 finish('实景对读')
def board3():
 start('分区建模前后    /    同一组相机','左列为 T07 确认时保留的主门粗模，右列为 G01 独立检查点。两列使用一致的临时照明。',3100)
 for i,(n,st) in enumerate([(1,'正面    调整折墙和门头，分开门额与景石'),(4,'背面    两侧门岗后门接原有台阶'),(5,'斜街    把临街承板接至校内原有控制面'),(18,'门洞    原侧缝改为退窗与上部木格'),(22,'屋顶    增加压边、找坡与集水沟')]):
    yy=250+i*567
    word(margin,yy,'%02d    '%n+st,33,ink,True)
    for j,item in enumerate([next(e.glob('同%02d_*'%n)),n]):
        show(item,margin+j*(col+gap),yy+65,col,457,False)
 finish('建模前后')
def board4():
 start('独立图层    /    六向与轴测','工作台原色。隐藏其余区域，检查门楣与折墙、前场轮廓及两侧门岗。',3124)
 for j,n in enumerate([11,12]):
    yy=251+j*544;samefit(n,margin,yy,wide,459)
    word(margin,yy+462,('11    临街正立面' if j==0 else '12    校内背立面'),30,ink,True)
 for j,(a,b) in enumerate([(13,14),(15,16),(17,27)]):
    yy=1341+j*590
    for k,n in enumerate([a,b]):
        xx=margin+k*(col+gap)
        samefit(n,xx,yy,col,483)
        word(xx,yy+497,view(n).stem.replace('_','    '),32,ink,True)
 finish('单区六面')
def board5():
 start('门额与题刻    /    细部核对','临街金字、独立景石与右侧题壁采用三组可替换的立体字。字形是按照片近似匹配的模型。',3030)
 show(6,margin,251,wide,706)
 pair(992,(25,'字面侧厚','每个分离的笔画通过背面短连接片支承在金属肋上。'),(24,'竖肋转角','肋条从门楣折至挑檐下，至折墙处按实形裁断。'),513)
 pair(1664,(7,'景石正面','低肩和倒角沿石面转折，黑色字独立成件。'),(26,'景石背面','圆印外形为推定，背文未制作。'),513)
 pair(2336,(8,'右侧题壁','石框与挂板分件，背部横轨嵌入板面。'),(32,'街沿陈设','灰色球墩与拼板木箱交错排列。'),513)
 finish('门额与题刻')
def board6():
 v=rd(e/'verified.json');rays=v['rays'];assert not v['errors']
 start('门洞实测    /    入口与两翼','读取精修版 Blender 的求值网格。点线按门区本地轴投影，图中尺寸是模型值，单位为米。',2880)
 xx=margin;yy=256;hh=round(wide*1100/3280)
 show(11,xx,yy,wide,hh)
 scale=wide/54
 def pt(x,z):return round(W/2+x*scale),round(yy+hh/2+(6.3-z)*scale)
 def label0(x,y,lab):
    ft=font(30,True);l0=draw.textlength(lab,font=ft)
    draw.rounded_rectangle((x-l0/2-14,y-6,x+l0/2+14,y+43),6,fill=ink)
    draw.text((x-l0/2,y-4),lab,font=ft,fill='white')
 def mark(x0,z0,x1,z1,lab,dx,dy):
    x,y=pt(x0,z0);a,b=pt(x1,z1)
    draw.line((x,y,a,b),fill=accent,width=6)
    for xx,yy0 in [(x,y),(a,b)]:draw.ellipse((xx-8,yy0-8,xx+8,yy0+8),fill=accent,outline='white',width=2)
    label0((x+a)*.5+dx,(y+b)*.5+dy,lab)
 mark(-9.15,4.12,9.15,4.12,'两翼基座间距  18.30',0,-20)
 mark(-6.6,.19,6.6,.19,'中央车道  13.20',0,-55)
 mark(22.6,0,22.6,12.6,'侧体  12.60',-115,-21)
 mark(-21.8,7.2,-21.8,11.1,'肋顶  +11.10',111,-20)
 titleline(1035,'标高以校园控制面为零点','主梁底 +7.20，门额中线板底 +7.54。铺面顶 +0.028。临时挂灯最低处为 +5.478。')
 pair(1181,(27,'门卫房平切','通过后门进入侧房，隔墙留通口，工作台朝向玻璃。'),(28,'门廊纵剖','檐下木格与梁分开，保留门卫房的上亮窗。'),591)
 pair(1940,(19,'后门与两级外踏步','台阶顶 +0.30，侧房基座 +0.45。'),(21,'后侧集水','侧体压顶 +12.60，屋面向后沟找坡。'),587)
 draw.line((margin,2688,W-margin,2688),fill='#9aa4ad',width=2)
 word(margin,2722,'6,827 项区内测量通过',39,accent,True)
 word(margin+543,2727,'车道贯通 371 项    /    路面与净高 3,074 项    /    其余构造 3,382 项',33,ink)
 word(margin,2800,'车辆测线覆盖至 +5.34，仅作模型检查。未核实现场限高。',29,muted)
 finish('门洞实测')
def board7():
 start('临街主门    /    36 张预览索引','按 Preview 中的文件编号排列。工作台图用于核对轮廓与剖切，其余图为 Cycles 临时材质试光。',3900)
 tile=(wide-gap*3)//4
 for i in range(36):
    n=i+1;xx=margin+(i%4)*(tile+gap);yy=246+(i//4)*404
    samefit(n,xx,yy,tile,308)
    word(xx,yy+324,view(n).stem.replace('_','    '),31,ink,True)
 finish('审阅索引')
def board8():
 start('接头详查    /    精修后复开','临时近景相机只用于核对细部，按窗边、伸缩门、题字和屋面的顺序排列。',2680)
 def det(n):return next(e.glob('详查%02d_*'%n))
 entries=[(45,'窗边重排','按洞口位置重新分板，取消窗框旁的窄条。'),(43,'伸缩门底脚','拉开第一只滚轮与驱动底座的间距。'),(42,'字背固定','临街字面与金属肋之间另设短连接片。'),(44,'题壁挂接','方框分件，横轨接至挂板背部。'),(41,'屋顶排水','格栅、雨水斗、集水沟单独建模。'),(21,'后侧立管','立管沿后墙落地，外设管箍和托架。')]
 for j,(num,desc,cap) in enumerate(entries):
    x0=margin+(j%2)*(col+gap);y0=252+805*(j//2)
    show(det(num) if num>36 else num,x0,y0,col,663)
    caption(x0,y0+678,num,desc,cap)
 finish('接头详查')
for n in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(1,9)):globals()['board%d'%n]()
