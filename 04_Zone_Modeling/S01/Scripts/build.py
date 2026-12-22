"""三翼共用构件集。用本翼主楼西南角作局部原点，成品使用项目米制坐标。"""
from base import *
from math import ceil,floor,pi,radians,sin,cos,tau,sqrt,hypot
import numpy as np,collections
import shapely as sh
from shapely import Polygon,Point,LineString,box,union_all,affinity,get_parts
sys.path.insert(0,str(d/'Scripts'))
import structure as g
from structure import B,post,wall,lin,mid,rect,oval,prism,slab,level,slope,edge
Z=sys.argv[1];idx=zones.index(Z)
X,Y,W=[(-97.09,-67.16,53.29),(-71.54,-109.50,54.75),(-30.66,-151.84,54.02)][idx]
N=16.79;N0=N-.30;C=-11.68;E=23.50
out=w/Z/'Evidence';g.region(Z,X,Y)
T=g.T;B0=10.60;P=B0+3.60
wells=[.30,W-4.08]
plan=dict(origin=[X,Y],W=W,标高=T,梯=wells,接口=[W,1.12,3.70],灯=[],窗=[],门=[],栏=[],字=[],台阶=[],踏步=[],房间=[],屋面=[],错坡=[22.95,21.92])
old=[n for n in rd(e/'before.json')['old'] if n.startswith(Z+'_')]
keep=[k for k in old if k.endswith(('F01_南翼楼板','RF_顶层封板'))]
assert len(keep)==2 and len(old)==72
def part(key):exec(read(sc/(key+'.py')),globals())
part('modules')
def win(tag,x,y,bt,width=2.7,height=2.1,n=4,side=1,axis='Y',op=-1):
 window(tag,x,y,bt,width,height,side,n,op,axis)
 plan['窗'].append([i,tag,x,y,bt,width,height,side,axis])
def dr(tag,x,y,z,side=-1,axis='Y',sg=1):
 door(tag,x,y,z,axis,side,sg)
 plan['门'].append([i,tag,x,y,z,side,axis])
def guard(tag,a,b,c,z,axis='X'):
 fence(tag,a,b,c,z,axis);plan['栏'].append([i,a,b,c,z,axis])
def light(name,x,y,h,dx,dy):
 B(name+'灯盒',x-dx,x+dx,y-dy,y+dy,h-.056,h,'钢')
 B(name+'灯面',x-dx+.012,x+dx-.012,y-dy+.012,y+dy-.012,h-.068,h-.056,'光')
 plan['灯'].append([x,y,h-.068])
def screen(n,a,b,front,t,u,v,dir0=-1):
 # 在框内等间距排深竖肋，背衬与前沿格片分别落位。
 y1,y2=sorted([front,front+dir0*t])
 for z0 in [u,v-.067]:
    B(n+'边轨',a,b,y1,y2,z0,z0+.067,'中框')
 for xx in mid(a,b,round((b-a)/.135)):
    B(n+'肋',xx-.031,xx+.031,y1+.013,y2-.013,u+.067,v-.067,'格片')
def cornice(n,a,b,c,d,z):
 B(n+'腰梁',a,b,c,d,z-.575,z,'瓷')
def striplight(name,a,b,c,d,z,n):
 # 分格吊顶，窄灯横过条板，明露暗底。
 for x0,x1 in zip(lin(a,b,n),lin(a,b,n)[1:]):
    x0+=.015;x1-=.015
    B(name+'深底',x0,x1,c,d,z-.055,z,'暗槽')
    for yy in mid(c+.02,d-.02,ceil((d-c)/.135)):
        B(name+'木条',x0+.071,x1-.071,yy-.026,yy+.026,z-.157,z-.055,'格栅')
    for xx in [x0,x1-.071]:B(name+'端条',xx,xx+.071,c,d,z-.159,z-.055,'嵌')
    light(name,(x0+x1)/2,(c+d)/2,z-.157,.056,min(.914,(d-c)*.35))
def stair(i,z,L):
 U=L+1.80;V=L+1.98;R=L+3.78;h=z+3.67
 B('梯间中墙',U,V,B0,P,z,h if i==5 else z+3.90)
 if i==1:
    prism('首层梯下封墙',rect(V,R,B0,B0+.18),z,lambda x,y:z+3.67-(y-B0)*(1.95/3.60))
    wall('梯间窗墙',L,R,N0,.30,.45,19.72,[(L+1.89,2.32,t-.45+2.83,2.38) for t in T[:4]])
    for t in T[:4]:win('平台窗',L+1.89,N,t+2.83,2.32,2.38,3)
 if i==5:B('顶层井口封墙',L,U,B0,B0+.18,z,h)
 for a,sg in [(L,1),(R,-1)]:skins('层厅',a,sg,7.52,B0,z,z)
 light('楼梯前厅',L+1.89,8.85,h,.76,.06)
 if i==5:return
 m=z+1.95
 g.flight('北上梯段',B0,L,1.8,z,1.95,13,axis='X')
 g.flight('南返梯段',P,V,1.8,m,1.95,13,axis='X',sg=-1)
 slab('贴窗半层平台',rect(L,R,P,N0),m,col='阶')
 B('平台承梁',L,R,P,P+.20,m-.48,m-.23)
 for a,sg in [(L,1),(U,-1)]:skins('北行',a,sg,B0,P,z,m,1)
 for a,sg in [(V,1),(R,-1)]:skins('南返',a,sg,B0,P,z+3.9,m,-1)
 for a,sg in [(L,1),(R,-1)]:skins('平台',a,sg,P,N0,m,m)
 grip('北行',U,-1,z,True);grip('南返',V,1,z,False)
 for jj in range(12):
    for a,y,r0,sg in [(L,B0+.30*jj,z,1),(V,P-.30*jj,m,-1)]:
        hi=r0+(jj+1)*.15
        plan['踏步'].append([a+.9,y+sg*.15,hi])
        for off in (.027,.047):
            t=y+sg*off
            B('梯级防滑纹',a+.05,a+1.75,t-.004,t+.004,hi,hi+.0018,'陶')
def core(i,z):
 h=z+3.67
 if i>1:
    foot=union_all([rect(0,W,0,N),rect(-2,E,C,0),rect(-2,0,0,3.7)])
    for L in wells:foot-=rect(L,L+3.78,B0,N)
    slab('南翼楼板',foot,z,.23,'板')
 if i==1:
    slab('门厅延伸',rect(-2,0,0,3.7),z,.45,'板')
 for L in wells:stair(i,z,L)
 B('东端梯墙',W-.3,W,3.7,N,z,h)
 for x0 in [4.08,W-4.28]:B('梯间侧墙',x0,x0+.20,3.7,N0,z,h)
 # 西端高位方孔按照片做实体格墙，梯侧局部留采光孔。
 holes=[(9.02,2.20,1.03,2.2)] if i==5 else []
 wall('临街高山墙',3.70,N,0,.30,z,h,holes,'X')
 if holes:
    a=7.92;b=10.12;u=z+1.03
    cells=[rect(y+.032,y+2.2/7-.032,zz+.032,zz+2.2/7-.032) for y in lin(a,b,7)[:-1] for zz in lin(u,u+2.20,7)[:-1]]
    prism('七列通风方孔',rect(a,b,u,u+2.2)-union_all(cells),.026,.268,'瓷','X')
    B('透光背衬',.268,.278,a,b,u,u+2.2,'雾玻')
 if i>1:
    guard('街侧端栏',.0,3.70,-1.835,z,'Y')
    guard('回折端栏',-1.755,0,3.59,z)
 else:
    B('街口回墙',-2,0,3.42,3.70,z,h)
    B('首层西门垛',-2,-1.69,0,.43,z,h)
    g.flight('西门三级',-2.66,.43,2.99,0,.45,3,g=.33,base=0,col='阶')
    plan['台阶'].append([-2.5,1.85,.15])
 B('西阳台封边',-2.09,-2,0,3.70,h-.33,h+.23,'瓷')
 B('端廊板下线',-2.135,-2.09,0,3.70,h-.246,h-.194,'中框')
strip_end=0
for i,z in enumerate(T[:-1],1):
 level(i,z);core(i,z)
for key in ['rooms','annex','roof','signs']:
 if (sc/(key+'.py')).exists():part(key)
parts=[[*k,v] for k,v in g.C.items()]
for _,_,_,key,_,sol in parts:
 for pts,faces in sol:
    assert all(X-4<=x0<=X+W+.0001 and Y-14<y0<=Y+18.1 and 0<=h0<=23.113 for x0,y0,h0 in pts),key
names=['_'.join([q,f,n]) for q,f,z,n,c,v in parts]
if len(set(names))<len(names):print([k for k,v in collections.Counter(names).items() if v>1][:30])
assert len(set(names))==len(names) and all(len(n.encode('utf8'))<=63 for n in names)
(out/'parts.json').write_text(json.dumps(dict(keep=keep,remove=sorted(set(old)-set(keep)),parts=parts),ensure_ascii=False,separators=(',',':')),'utf8')
dump(out/'layout.json',plan)
print(Z,len(keep),len(parts),sum(len(row[-1]) for row in parts))
