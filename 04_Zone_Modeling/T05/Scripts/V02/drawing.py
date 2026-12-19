"""以相同比例呈现四座东梯及翼端的关系。只投影蓝图所需的折边和测线。"""
from PIL import Image,ImageDraw,ImageFont
from shapely import LineString,box
from pathlib import Path
from math import hypot
import json
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V02'
data=json.loads((e/'edges.json').read_text('utf8'))
r=json.loads((e/'candidate.json').read_text('utf8'))
k=2; W=2580; H=1650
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
label(78,74,'T05    /    四翼入廊与东梯折返',49,ink,True)
label(78,155,'二层   梯段完整投影    /    楼梯向东上行，半层平台贴东窗    /    图上方为北',28,other)
for j,(txt,c) in enumerate([('东廊',aqua),('教学翼',other),('梯段走向',accent),('翼口测线',guide)]):
 x=1540+250*j
 if j==3:dashed((x,105),(x+47,105),c)
 else:line((x,105),(x+47,105),c,5)
 label(x+65,105,txt,28,c,True)
line((78,218),(2502,218),ink,2)
for j,(cy,wc) in enumerate(zip(layout['东梯'],layout['翼轴'])):
 x=78+1242*(j%2);y=343+594*(j//2)
 L=1179;H0=398;scale=57.6
 cx=19.12
 label(x,y-63,'T0%d    /    %s接东廊'%(j+1,['教学一翼','教学二翼','教学三翼','教学四翼'][j]),31,ink,True)
 label(x+815,y-63,'梯间中线   Y  %+.2f m'%cy,25,other)
 def xy(u,v):return x+L/2+(u-cx)*scale,y+H0/2-(v-cy)*scale
 window=box(cx-L/(2*scale),cy-H0/(2*scale),cx+L/(2*scale),cy+H0/(2*scale))
 d.rectangle((x*k,y*k,(x+L)*k,(y+H0)*k),fill='#ffffff',outline='#9fb3b5',width=k)
 for t in range(1,21):
    a=x+t*scale
    line((a,y),(a,y+H0),'#e8edeb',1)
 for t in range(1,7):
    a=y+t*scale
    line((x,a),(x+L,a),'#e8edeb',1)
 def depth(n):return int(n.startswith('T05'))
 for name in sorted(data,key=depth):
    for u,v,U,V in data[name]:
        if u>cx+10.3 or U<cx-10.3 or min(v,V)>cy+3.5 or max(v,V)<cy-3.5:continue
        seg=LineString([(u,v),(U,V)]).intersection(window)
        if seg.length<.002:continue
        line(xy(*seg.coords[0]),xy(*seg.coords[-1]),[other,aqua][depth(name)],1.54)
 # 廊口切至 5.88 米，梯段保留两跑，橙线标注上行步向。
 def walk(a,b):
    line(xy(*a),xy(*b),accent,4)
 route=[(19.6,cy+.99),(25.61,cy+.99),(25.61,cy-.99),(19.6,cy-.99)]
 for a,b in zip(route,route[1:]):walk(a,b)
 for q in [-1,1]:
    walk((22.95,cy+.99),(22.69,cy+.99+q*.16))
    walk((19.6,cy-.99),(19.89,cy-.99+q*.16))
 cnt=0
 for item in r['rays']:
    if item[0]=='翼廊通行' and abs(item[3]-4.43)<.0001 and abs(item[2]-wc+4.45)<2 and abs(item[2]-cy)<3.45:
        assert not item[6]
        dashed(xy(item[1],item[2]),xy(item[1]+5.38,item[2]),guide);cnt+=1
 assert cnt==3
 label(x,y+H0+49,'X  13.14 m    翼端板缝',25,other)
 label(x+717,y+H0+49,'X  26.71 m    东窗墙内表面',25,aqua)
line((78,1509),(2502,1509),'#9cb2b4',2)
label(78,1574,'线框来自工程求值后的真实构件，橙线为步向示意。首翼已确认，其他三翼仍为主体版。',27,other)
for j in range(4):
 x=2165+j*scale
 line((x,1574),(x+scale,1574),ink if j%2==0 else '#aababc',10)
label(2123,1574,'0',24);label(2427,1574,'4 m',26,ink,True)
im.resize((W,H),Image.Resampling.LANCZOS).save(p/'Preview/V02/40_四翼接廊线框.png')
