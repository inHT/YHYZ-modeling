"""以 Blender 已评估特征棱绘制接口平面线框，单位米。"""
import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from shapely import LineString,box
p=Path(__file__).resolve().parents[1]
edges=json.loads((p/'Evidence/edges.json').read_text('utf8'))
w=2160;h=1320
im=Image.new('RGB',(w,h),'#F6F5F1')
pen=ImageDraw.Draw(im)
dark='#1A3438';sea='#126A6A';highlight='#B34D29';grey='#7C878A'
def write(x,y,t,size=26,c=dark,b=False):
 font=ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if b else '')+'.ttc',size)
 pen.text((x,y),t,font=font,fill=c)
write(80,48,'T06   /   二层西廊与教学二翼的两处接缝',49,dark,True)
write(82,131,'完成面 +4.35 m     ·     平面向上为 +Y     ·     特征棱线投影，省略上方梁板',27,grey)
for j,(label,color) in enumerate([('T02  原主体',grey),('T06  接入段',sea),('LK1  盖板',highlight)]):
 x=1400+j*233;pen.line((x,97,x+50,97),fill=color,width=7);write(x+62,78,label,24,color,True)
pen.line((80,208,2080,208),fill=dark,width=3)
for idx,(yy,title,hint) in enumerate([(17.52,'01    南段西廊  /  T02 南侧外廊','靠柱一侧收窄，西侧保留竖向遮阳。'),(32.12,'02    T02 西梯  /  中庭南口','原墙留洞 2.70 m，缝盖与两侧板面齐平。')]):
 sx=80+idx*1028
 write(sx,246,title,32,dark,True)
 write(sx,305,hint,24,grey)
 unit=120;dx=8;dy=5.75;xx=-52.42;ry=yy-dy/2
 def q(x,y):return int(sx+(x-xx)*unit),int(383+(ry+dy-y)*unit)
 bbox=box(xx,ry,xx+dx,ry+dy)
 pen.rectangle((sx,383,sx+dx*unit,383+dy*unit),fill='white',outline='#D3D7D4',width=2)
 for group,x,y,z,u,v,m in sorted(edges):
    if group!=2 and (max(z,m)<4.348 or min(z,m)>5.87):continue
    if abs(y-v)+abs(x-u)<.0001:continue
    seg=LineString([(x,y),(u,v)]).intersection(bbox)
    if seg.is_empty or not isinstance(seg,LineString):continue
    pen.line([q(*a) for a in seg.coords],fill=[grey,sea,highlight][group],width=2 if group!=2 else 4)
 for x in (-49.82,-49.1,-48.06):
    px,py=q(x,yy)
    for i in range(-9,9):
        v=py+i*16
        pen.line((px,v,px,v+8),fill='#C78A50',width=2)
    pen.ellipse((px-5,py-5,px+5,py+5),fill=highlight)
    pen.polygon([(px,py-146),(px-6,py-133),(px+6,py-133)],fill=highlight)
 write(sx,1108,'Y = %.2f m     /     40 mm 盖板'%yy,26,highlight,True)
 for k in range(2):
    pen.rectangle((sx+686+k*120,1122,sx+806+k*120,1134),fill=dark if k==0 else 'white',outline=dark)
 write(sx+680,1140,'0',20);write(sx+802,1140,'1',20);write(sx+905,1140,'2 m',20)
pen.line((80,1201,2080,1201),fill='#BDC4C4',width=2)
write(80,1231,'虚线为 2.44 m 横向检测段。每段沿 +Y 在板面以上 0.18 m、2.25 m 各测一次，所示两端均未命中阻挡。',25)
im.save(p/'Preview/25_接楼线框.png')
