"""以相同比例呈现四座东梯及翼端的关系。只投影蓝图所需的折边和测线。"""
from PIL import Image,ImageDraw,ImageFont
from shapely import LineString,box
from pathlib import Path
from math import hypot
import json
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
data=json.loads((e/'edges.json').read_text('utf8'))
r=json.loads((e/'candidate.json').read_text('utf8'))
k=2; W=2560; H=1690
im=Image.new('RGB',(k*W,k*H),'#fbfbf8');d=ImageDraw.Draw(im)
ink='#1c343c';aqua='#00635e';other='#6b7c8a';accent='#c95124'; guide='#368fbe'
def label(x,y,t,n=28,color=ink,bold=False):
 font=ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',k*n)
 d.text((x*k,y*k),t,font=font,fill=color,anchor='lm')
def line(a,b,c,w):
 d.line([tuple(round(i*k) for i in pt) for pt in (a,b)],fill=c,width=round(k*w))
def dashed(a,b,c):
 x,y=a;dx=b[0]-x;dy=b[1]-y;l=hypot(dx,dy)
 for i in range(0,int(l),15):
    line((x+dx*i/l,y+dy*i/l),(x+dx*min(l,i+9)/l,y+dy*min(l,i+9)/l),c,2.4)
 for px,py in (a,b):d.ellipse(((px-4)*k,(py-4)*k,(px+4)*k,(py+4)*k),fill=c)
layout=json.loads((e/'layout.json').read_text('utf8'))

label(78,74,'C04    三处桥头接缝',52,ink,True)
label(80,142,'检查点求值网格俯视   /   西侧包含 T05 八级短梯，东侧接 F01 看台平台   /   北向上',29)
label(1860,87,'桥面 +5.65 m',32,aqua,True)
label(2182,87,'分区止线',30,accent,True)
line((78,200),(2482,200),ink,3)
for j,(W0,E,u,v,m,width) in enumerate(layout['桥']):
 ox=77 if j==1 else 1408
 oy=868 if j==1 else 560 if j==2 else 1228
 scale=69 if j==1 else 60
 def xy(x,y):return (ox+(x-21.7)*scale,oy+(m-y)*scale)
 frame=box(21.7,u-.4,38.5,v+.4)
 label(ox,oy-(width/2+.4)*scale-44,['01   南直桥     7.30 m','02   中桥     16.06 m','03   北直桥     7.30 m'][j],32,ink,True)
 for left,right in [(21.7,W0),(E,38.5)]:
    x1,y1=xy(left,v);x2,y2=xy(right,u)
    d.rectangle((k*x1,k*y1,k*x2,k*y2),fill='#edf1f2')
 x,y=xy(35.58,m+1.99)
 label(x,y,'看台平台',21,other,True)
 for name,ls in data.items():
    local=name.startswith('C04')
    detail=any(a in name for a in ('石','缝','铺','格','沟','肩','雨箅'))
    c='#87b0ab' if local and detail else aqua if local else other
    for x,y,l,t in ls:
        if max(y,t)<u-.4 or min(y,t)>v+.4 or max(x,l)<21.7 or min(x,l)>38.5:continue
        pts=LineString([(x,y),(l,t)]).intersection(frame)
        if pts.is_empty or pts.geom_type!='LineString':continue
        line(xy(*pts.coords[0]),xy(*pts.coords[-1]),c,1 if detail else 1.6)
 for bound in [W0,E]:
    dashed(xy(bound,v+.41),xy(bound,u-.41),accent)
    x,y=xy(bound,u-.41);label(x-50,y+29,'X %.2f'%bound,23,accent,True)
 if j==1:
    x,y=xy(31.025,m);label(x-77,y-27,'椭圆孔',34,aqua,True)
    label(x-99,y+26,'5.10 × 8.76 m',27,ink,True)
line((78,1565),(2482,1565),ink,2)
label(79,1620,'T05  短梯与承柱',28,other,True);label(484,1620,'C04  跨路桥板与栏座',28,aqua,True)
label(972,1620,'F01  既有看台板',28,other,True)
label(1460,1620,'实测两端标高差 ≤ 0.001 m     /     中桥单独放大',27)
im.resize((W,H),Image.Resampling.LANCZOS).save(e/'桥头线框.png')
