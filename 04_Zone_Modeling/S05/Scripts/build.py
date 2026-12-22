"""端塔以塔心为原点，四跑绕内井，西北双口对准 S04。"""
from base import *
from math import *
from base import e
from shapely import Polygon,Point,box,union_all,affinity
import numpy as np
sys.path.insert(0,str(d/'Scripts'))
import structure as g
from structure import B,prism,oval,rect,wall,level,slab,lin,mid
Z='S05';X=52.56;Y=-154.76;T=g.T
def part(k):exec(read(sc/(k+'.py')),globals())
def reset():g.region(Z,X,Y)
reset()
exec(read(w/'S01/Scripts/modules.py'))
stage=int(sys.argv[1])
plan=dict(origin=[X,Y],W=8.8,标高=T,灯=[],踏步=[],平台=[],窗=[],门=[],护栏=[],梯心=[.34,-.34])
def light(n,x,y,h,u=.51,v=.084):
 B(n+'底',x-u,x+u,y-v,y+v,h-.058,h,'钢')
 B(n+'光',x-u+.012,x+u-.012,y-v+.012,y+v-.012,h-.069,h-.058,'光')
 plan['灯'].append([x,y,h-.069])
def home(i,z):reset();level(i,z)
# 西北平台覆盖原两处 2.6 m 侧口。首层保留原板。
a=-.62;b1=1.30;l=-1.30;t=.62;L=1.92
pads=[(-4.10,a,t,4.10),(-4.10,a,-3.84,l),(b1,3.84,-3.84,l),(b1,3.84,t,4.10)]
runs=[(a,t,-90,3.48,7),(a,l,0,2.54,6),(b1,l,90,2.54,7),(b1,t,180,3.48,6)]
hs=[0,1.05,1.95,3]
def landing(i,k,z):
 x1,x2,y1,y2=pads[k]
 plan['平台'].append([x1,x2,y1,y2,z])
 if k or i>1:
    slab('方井转台',rect(x1,x2,y1,y2),z,.23,'阶')
    if k in [1,2]:
        if i>1:B('转台南托',x1,x2,y1,y1+.19,z-.51,z-.23,'梁')
    else:B('平台北托',x1,x2,y2-.19,y2,z-.51,z-.23,'梁')
    if k and i==1 and k<=2:return
    light('平台灯',(x1+x2)/2,(y1+y2)/2,z-.23)
def footpt(x0,y0,ang,u,v):
 c0=round(cos(radians(ang)));s0=round(sin(radians(ang)))
 return [x0+u*c0-v*s0,y0+u*s0+v*c0]
def flight(i,k,z):
 x0,y0,ang,depth,n=runs[k]
 g.region(Z,X+x0,Y+y0,ang);level(i,T[i-1])
 step=L/(n-1);dz=.15*n
 g.flight('绕井梯段',0,-depth,depth,z,dz,n,g=step,axis='Y',col='阶')
 for j in range(n-1):
    u=j*step;hi=z+.15*(j+1)
    for du in [.032,.056]:
        B('踏缘防滑',u+du-.004,u+du+.004,-depth+.056,-.14,hi,hi+.002,'陶')
    plan['踏步'].append([*footpt(x0,y0,ang,u+.54*step,-depth/2),hi,ang,depth])
 # 两道斜轨夹密竖杆，立柱在转台，短底脚落到每级踏面。
 def slope(u):return z+dz*u/L
 def rail(tag,lo,hi,d1,d2,c):
    left=-.041;right=L+.041
    poly=Polygon([(u,slope(u)+dh) for u,dh in [(left,lo),(right,lo),(right,hi),(left,hi)]])
    prism(tag,poly,d1,d2,c,'Y')
 rail('井边压杆',1.16,1.202,-.117,-.053,'铁')
 rail('井边木扶手',1.202,1.249,-.124,-.046,'栗')
 rail('梯下轨',.23,.265,-.106,-.064,'铁')
 for j in range(n-1):
    for u in mid(j*step,(j+1)*step,4):
        prism('栏杆立条',rect(u-.012,u+.012,-.098,-.072),lambda xx,yy:slope(xx)+.265,lambda xx,yy:slope(xx)+1.16,'细栏')
        if abs(u-step*(j+.375))<.001:
            prism('梯级底脚',rect(u-.017,u+.017,-.105,-.065),z+(j+1)*.15,lambda xx,yy:slope(xx)+.23,'钢')
    plan['护栏'].append([*footpt(x0,y0,ang,(j+.5)*step,-.085),slope((j+.5)*step)+1.249])
 # 首层低净空部分用梯腹板收住。
 if i==1 and k<3:
    lo=.45
    start=max(0,(lo+.23-z)/dz*L)
    if start>0:
        poly=Polygon([(start,.45),(L,.45),(L,z+dz-.23)])
    else:poly=Polygon([(0,lo),(L,lo),(L,z+dz-.23),(0,z-.23)])
    prism('梯下封边',poly,-.165,0,'墙','Y')
 home(i,T[i-1])
def corner(k,hi):
 xx=[a-.085,a-.085,b1+.085,b1+.085][k];yy=[t+.085,l-.085,l-.085,t+.085][k]
 B('井角立柱',xx-.044,xx+.044,yy-.044,yy+.044,hi,hi+1.276,'铁')
 B('井角木头',xx-.045,xx+.045,yy-.045,yy+.045,hi+1.276,hi+1.30,'栗')
def envelope(i,z):
 h=z+3.67
 wall('西墙',-3.84,4.10,-4.4,.3,z,h,[(2.15,2.60,0,2.70)],'X')
 wall('北墙',-4.4,3.84,4.1,.30,z,h,[(-2,2.60,0,2.70)])
 for sg,axis,ctr,nm in [(1,'X',2.15,'西口'),(-1,'Y',-2,'北口')]:
    arch=rect(ctr-1.30,ctr+1.30,z,z+2.70)-rect(ctr-1.21,ctr+1.21,z-.1,z+2.60)
    patch(nm+'门套',arch,-4.385*sg,-4.115*sg,'铝',axis)
    plan['门'].append([i,nm,ctr,z])
 if i!=1:
    B('板侧西封',-4.4,-4.1,-3.84,4.1,z-.23,z)
    B('板侧北封',-4.4,3.84,4.1,4.4,z-.23,z)
 if i==1:
    for side in ['南','东']:
        axis='Y' if side=='南' else 'X'
        lo,hi=(-4.4,3.84) if side=='南' else (-4.4,4.4)
        holes=[(m,.80,zz-.45+.45,3.0) for zz in T[:-1] for m in (-1.50,0,1.50)]
        wall(side+'竖窗墙',lo,hi,-4.4 if side=='南' else 3.84,.56,.45,19.72,holes,axis)
for i,z in enumerate(T[:-1],1):
 home(i,z);envelope(i,z)
 for k in range(4 if i<5 else 1):
    hi=z+hs[k]
    landing(i,k,hi);corner(k,hi)
    if i<5:flight(i,k,hi)
 if i==1:
    for k in [1,2]:
        x1,x2,y1,y2=pads[k]
        xlo,xhi=(x2-.165,x2) if k==1 else (x1,x1+.165)
        B('首层转台内墙',xlo,xhi,y1,y2,z,z+hs[k]-.23)
        B('首层转台横墙',x1 if k==1 else xhi,xlo if k==1 else x2,y2-.17,y2,z,z+hs[k]-.23)
    prism('低处横眉',rect(b1+.165,3.84,t-.105,t),.45,lambda xx,yy:z+3-.23+(yy-t)*1.05/L)
 if i==5:
    slab('检修前台',rect(-4.1,a,-2.71,t),z,.23,'板')
    B('顶止挡板',-4.10,a,-2.71,-2.55,z,19.72)
    B('检修井侧',a-.14,a,-2.55,-.47,z,19.72)
    wall('检修隔墙',-4.10,a,-.47,.20,z,19.72,[(-2.12,1.1,0,2.25)])
    door('检修门',-2.12,-.27,z,side=1)
    for side0 in [0]:
        B('顶层护栏底',a-.148,a,-.27,t,z,z+.38,'瓷')
        B('顶层护手',a-.119,a-.051,-.27,t+.041,z+1.23,z+1.28,'栗')
        for yy in mid(-.27,t+.041,9):B('末端立杆',a-.099,a-.071,yy-.012,yy+.012,z+.38,z+1.23,'铁')
    light('前厅照明',-2.57,2.15,19.72)
if stage>1:part('finish')
old=rd(e/'before.json')['old']
keep=['S05_F01_端塔楼板']
if stage==1:keep+=[k for k in old if '_RF_' in k]
parts=[[*k,v] for k,v in g.C.items()]
names=['_'.join([q,f,n]) for q,f,z,n,c,v in parts]
assert len(set(names))==len(names),[k for k,v in collections.Counter(names).items() if v>1]
for q,f,u,n,c,ls in parts:
 for vs,fs in ls:assert all(X-5.1<xx<X+5.1 and Y-5.1<yy<Y+5.1 and 0<=zz<=26.401 for xx,yy,zz in vs),n
(e/'parts.json').write_text(json.dumps(dict(keep=keep,remove=sorted(set(old)-set(keep)),parts=parts),ensure_ascii=False,separators=(',',':')),'utf8')
dump(e/'layout.json',plan)
print('塔体',stage,len(parts),len(plan['踏步']))
