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
def pair(y,a,b,H=623):
 for k,(n,title,sub) in enumerate([a,b]):
    xx=margin+k*(col+gap);show(n,xx,y,col,H);caption(xx,y+H+21,n,title,sub)
wide=W-2*margin


Z='L02';e=e2
start('立春图书馆    /    两馆平面','主工程隔离 L01 与 L02 后水平剖切，南在左，北在右，上为西侧低厅，下为东馆。室内功能和座数为推定。',3774)
for i,(title,desc,f) in enumerate([('01    首层   +1.35 m','切面 +2.89 m，西侧低于切面的台口与座席可以直接看见。','首层'),('02    二层与两侧夹层   +7.20 m','切面 +8.61 m，东馆挑空和西厅上空露出下方构件。','夹层')]):
 yy=254+i*1740
 word(margin,yy,title,44,ink,True);word(973,yy+8,desc,30,muted)
 show(e/(f+'水平剖切.png'),margin,yy+91,wide,1605,False)
 xx=margin+int(wide*.905);ty=yy+192
 draw.line((xx-97,ty,xx,ty),fill=ink,width=5)
 draw.polygon([(xx+11,ty),(xx-22,ty-12),(xx-22,ty+12)],fill=ink)
 word(xx+25,ty-26,'北',36,ink,True)
 draw.line((margin+60,ty,margin+60+round(wide*10/101),ty),fill=ink,width=6)
 for t0 in [0,5,10]:
    x0=margin+60+int(wide*t0/101)
    draw.line((x0,ty-10,x0,ty+10),fill=ink,width=4)
 word(margin+305,ty-26,'10 m',35,ink,True)
 for x0,y0,st in ([(.50,.197,'舞台'),(.502,.527,'共享厅口'),(.591,.646,'前厅'),(.295,.737,'阅览'),(.50,.932,'入口大阶')] if i==0 else [(.294,.348,'侧台'),(.70,.348,'侧台'),(.50,.327,'报告空间上空'),(.50,.739,'挑空'),(.704,.737,'阅览')]):
    t=margin+wide*x0;h=yy+91+1605*y0
    dw=len(st)*16+22;draw.rounded_rectangle((t-dw,h-28,t+dw,h+28),radius=10,fill='#2A4656')
    draw.text((t,h-2),st,font=font(32,True),fill='white',anchor='mm')
finish('两馆平面')
