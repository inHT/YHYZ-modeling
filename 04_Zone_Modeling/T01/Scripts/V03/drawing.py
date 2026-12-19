"""以相同比例呈现三处接楼。只投影蓝图所需的折边和测线。"""
from PIL import Image,ImageDraw,ImageFont
from shapely import LineString,box
from pathlib import Path
from math import hypot
import json
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V03'
data=json.loads((e/'edges.json').read_text('utf8'))
r=json.loads((e/'candidate.json').read_text('utf8'))
k=2; W=2640; H=1460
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
label(80,78,'T01    教学一翼   /   三处接楼线框',50,ink,True)
label(80,161,'二层平面     +4.350 m 至 +5.880 m     ·     上方为模型北向（+Y）',28,other)
for j,(txt,c) in enumerate([('教学一翼',aqua),('相邻区域',other),('交界盖条',accent),('通行测线',guide)]):
 x=1504+275*j
 if j==3:dashed((x,124),(x+54,124),c)
 else:line((x,124),(x+54,124),c,5)
 label(x+70,124,txt,29,c,True)
line((80,221),(2560,221),ink,2)
stats={}
for j,(cx,cy,title,lim,loc,txt,tag) in enumerate([
 (-48.90,-7.32,'01    西梯与 T06 西廊','一至三层','Y  −6.57 m     /     既有盖板长 5.10 m','沿用 T06 的 LK1 盖板，洞内另设护角。','接西廊2'),
 (-40.88,-20.24,'02    南口与 S04 折廊','一至五层','Y  −21.17 m     /     接条长 5.84 m','接条收于教学翼侧，栏板在折廊口断开。','接南折2'),
 (13.14,-17.52,'03    东口与 T05 东廊','一至五层','X  +13.14 m     /     接条长 4.06 m','接条止于东侧板边，主通道沿外廊延伸。','东廊2')]):
 x=80+844*j; y=357; side=792; scale=side/10.
 label(x,292,title,35,ink,True);label(x+637,293,lim,26,other)
 def xy(u,v):return x+side/2+(u-cx)*scale,y+side/2-(v-cy)*scale
 window=box(cx-5,cy-5,cx+5,cy+5)
 d.rectangle((x*k,y*k,(x+side)*k,(y+side)*k),fill='#ffffff',outline='#aababc',width=2*k)
 for i in range(1,10):
    t=i*scale
    line((x+t,y),(x+t,y+side),'#e8edeb',1)
    line((x,y+t),(x+side,y+t),'#e8edeb',1)
 def depth(n):return 2 if n.endswith(('LK1盖板','东接面条','南折接条')) else int(n.startswith('T01'))
 hits=[0,0,0]
 for name in sorted(data,key=depth):
    order=depth(name)
    for u,v,U,V in data[name]:
        if u>cx+5 or U<cx-5 or min(v,V)>cy+5 or max(v,V)<cy-5:continue
        seg=LineString([(u,v),(U,V)]).intersection(window)
        if seg.length<.002:continue
        hits[order]+=1
        line(xy(*seg.coords[0]),xy(*seg.coords[-1]),[other,aqua,accent][order],[1.85,1.85,2.7][order])
 assert min(hits)>0,hits
 cnt=0
 for nm,pt,vec,dist,ob,want in r['passage']:
    if nm!=tag or abs(pt[2]-4.53)>.00001:continue
    assert not ob
    dashed(xy(*pt[:2]),xy(pt[0]+dist*vec[0],pt[1]+dist*vec[1]),guide);cnt+=1
 assert cnt==3
 stats[tag]=hits
 label(x,1203,loc,29,ink,True);label(x,1260,txt,27,ink)
line((80,1326),(2560,1326),'#aababc',2)
label(80,1388,'线框取自检查点的二层构件，保留折边。虚线为楼面上 0.18 m 的实测射线。盖条长度不代表通行净宽。',26,other)
for j in range(4):
 x=2125+j*79.2
 line((x,1385),(x+79.2,1385),ink if j%2==0 else '#aababc',10)
 if j==0:label(x-38,1385,'0',24)
label(2469,1385,'4 m',26,ink,True)
im.resize((W,H),Image.Resampling.LANCZOS).save(p/'Preview/V03/29_三向接楼线框.png')
print(stats)
