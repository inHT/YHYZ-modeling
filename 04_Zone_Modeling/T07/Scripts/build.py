"""T07 米制放样。复用主体的闭合截面、F01/C04 的杆件算法和链接网格装配法。"""
from base import *
import collections,random,math,numpy as np
from math import cos,sin,tau,pi,sqrt,ceil,floor,atan2
import shapely as sh
from shapely import box,Point,Polygon,LineString,union_all,affinity,get_parts
sys.path.insert(0,str(r/'03_Main_Structure/Scripts'))
import structure as g
from structure import B,prism,level,oval,rect,mid,lin
g.region('T07')
P=rd(e/'before.json');keep=[];remove=sorted(P['old']);assert len(remove)==3
def place(tag,x,y,w,h):return rect(x-w/2,x+w/2,y-h/2,y+h/2)
def pad(x,y,w,h):return place('',x,y,w,h)
def ribbon(coords,w):return LineString(coords).buffer(w/2,cap_style=2,join_style=1,quad_segs=12)
def soft(poly,d):return poly.buffer(-d,join_style=2).buffer(d,quad_segs=12)
def add(tag,v,faces,col='钢'):
 g.C['T07',g.fl,round(g.datum,4),tag,col].append((np.array(v).round(6).tolist(),faces))
def rod(tag,start,end,radius,col='钢',n=16):
 # 带端盖圆杆，局部坐标按轴线构造。夹件与玻璃面相接，避免互穿。
 a=np.array(start,dtype=float);b=np.array(end,dtype=float);axis=b-a;axis/=np.linalg.norm(axis)
 u=np.cross(axis,[0,0,1] if abs(axis[2])<.99 else [0,1,0]);u/=np.linalg.norm(u)
 v=np.cross(axis,u)
 points=[t+radius*(u*cos(i*tau/n)+v*sin(i*tau/n)) for t in (a,b) for i in range(n)]
 add(tag,points,[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)]+[list(range(n))[::-1],list(range(n,2*n))],col)

def pole(n,x,y,z,h,r,c='钢',steps=24):
 rod(n,(x,y,z),(x,y,h),r,c,steps)
def panel(n,shape,a,b,c,axis='X'):
 prism(n,shape,min(a,b),max(a,b),c,axis)
def span(n,a,b,r,c='钢',m=12,d1=0,d2=0):
 a=np.array(a,float);b=np.array(b,float);ax=(b-a)/np.linalg.norm(b-a)
 rod(n,a+ax*d1,b-ax*d2,r,c,m)
def ring(n,shape,a,b,w,c,ax='X'):
 panel(n,shape-shape.buffer(-w,join_style=2),a,b,c,ax)
def trim(n,x,y,z,w,d,h,c):B(n,x-w/2,x+w/2,y-d/2,y+d/2,z,z+h,c)

plan=dict(院界=[],门口=[],铺装=[],坐沿=[],灯=[],树池=[],边沟=[],节点=[],梯级=[],树=[],绿篱=[],通路=[],小品=[])
def unit(num,sign):
 global j,l,h,a,bx,ym,Yw,Ye,Xn,frame,main,lawn,cuts,patio,grooves,paths,beds,seatlist,lights,trees,hedges,detail
 j=num;detail=sign
 (a,l,_),(bx,h,_)=np.round(P['near'][remove[j-1]],4)
 ym=(h+l)/2
 key=['南','中','北'][j-1];level('C'+str(j),0)
 def port(name):
    (x0,y0,_),(x1,y1,_)=np.round(P['near'][name],4)
    plan['门口'].append([j,name,x0,y0,x1,y1])
    return (x0+x1)*.5 if '南口' in name else (y0+y1)*.5
 Yw=port('T06_F01_'+(key+'庭院' if j!=2 else '中院')+'下阶')
 Ye=port('T05_F01_院%d下院踏步'%j)
 Xn=port('T0%d_F01_南口踏步'%(j+1))
 frame=rect(a,bx,l,h);plan['院界'].append([j,a,l,bx,h])
 cuts=Polygon();patio=[];grooves=[];paths=[];beds=[];seatlist=[];lights=[];trees=[];hedges=[]
def path(points,w):paths.append(ribbon(points,w))
def walk(coords):plan['通路'].append([j,coords])
def screen(coords,width,height,color):
 hedges.append([coords,width,height,color])
def piece(n):
 script=p/'Scripts'/(n+'.py')
 exec(compile(script.read_text('utf-8-sig'),str(script),'exec'),globals())
for idx,scriptname in enumerate(['south','middle','north'],1):
 if len(sys.argv)>1 and scriptname not in sys.argv[1:]:continue
 unit(idx,scriptname);piece(scriptname);piece('terrain');piece('fittings')
 if scriptname=='south':piece('entrance')
 if scriptname=='north':piece('pergola')
 print(scriptname,'地表完成',flush=True)
if len(sys.argv)>1:
 keep=[nm for index,nm in enumerate(remove) if ['south','middle','north'][index] not in sys.argv[1:]]
 remove=[nm for nm in remove if nm not in keep]
parts=[[*k,v] for k,v in g.C.items()]
names=['_'.join([q,f,n]) for q,f,z,n,c,v in parts]
assert len(names)==len(set(names)),[k for k,v in collections.Counter(names).items() if v>1]
assert not set(names)&set(keep)
(e/'parts.json').write_text(json.dumps(dict(remove=remove,keep=keep,parts=parts),ensure_ascii=False,separators=(',',':')),'utf8')
dump(e/'layout.json',plan)
print('总对象',len(names)+len(keep),'实体',sum(len(k[-1]) for k in parts),'分组',collections.Counter(k[1] for k in parts))
