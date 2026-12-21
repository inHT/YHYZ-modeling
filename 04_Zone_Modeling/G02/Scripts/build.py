"""轴线前庭 米制放样。复用主体的闭合截面、F01/C04 的杆件算法和链接网格装配法。"""
from base import *
import collections,random,math,numpy as np
from math import cos,sin,tau,pi,sqrt,ceil,floor,atan2
import shapely as sh
from shapely import box,Point,Polygon,LineString,union_all,affinity,get_parts
sys.path.insert(0,str(r/'03_Main_Structure/Scripts'))
import structure as g
from structure import B,prism,level,oval,rect,mid,lin
from structure import slab,post,flight,wall
Z='G02';g.region(Z);out=e
keep=sorted(rd(e/'before.json')['old']);remove=[]
def place(tag,x,y,w,h):return rect(x-w/2,x+w/2,y-h/2,y+h/2)
def pad(x,y,w,h):return place('',x,y,w,h)
def ribbon(coords,w):return LineString(coords).buffer(w/2,cap_style=2,join_style=1,quad_segs=12)
def soft(poly,d):return poly.buffer(-d,join_style=2).buffer(d,quad_segs=12)
def add(tag,v,faces,col='钢'):
 g.C[Z,g.fl,round(g.datum,4),tag,col].append((np.array(v).round(6).tolist(),faces))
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


def unit(n):
 script=p/'Scripts'/(n+'.py')
 exec(compile(script.read_text('utf-8-sig'),str(script),'exec'),globals())

def move(shape,x,y,a=0):
 if a:shape=affinity.rotate(shape,a,origin=(0,0))
 return affinity.translate(shape,x,y)
def rotateparts(fn,xy,theta):
 # 斜街界、雕塑和展墙使用局部坐标，保存时转成校园世界坐标。
 past={k:len(v) for k,v in g.C.items()}
 fn()
 cs,sn=cos(math.radians(theta)),sin(math.radians(theta))
 for key,ls in g.C.items():
    for i in range(past.get(key,0),len(ls)):
        vs,fs=ls[i];u=np.array(vs,float)
        u[:,:2]=u[:,:2]@np.array([[cs,sn],[-sn,cs]])+xy
        ls[i]=(u.round(6).tolist(),fs)
def loft(n,qs,c):
 # 同点数、逆时针水平环的实心放样，端部为平面。
 m=len(qs[0]);faces=[list(range(m))[::-1],list(range(m*(len(qs)-1),m*len(qs)))]
 for j in range(len(qs)-1):
    for i in range(m):
        k=(i+1)%m;u=j*m;faces.append([u+i,u+k,u+k+m,u+i+m])
 add(n,np.vstack(qs),faces,c)
def drum(n,x,y,zrs,c,N=24):
 loft(n,[[(x+rr*cos(t*tau/N),y+rr*sin(t*tau/N),z) for t in range(N)] for z,rr in zrs],c)
def ball(n,x,y,z,rad,c,N=16):
 drum(n,x,y,[(z+rad*sin(t),rad*cos(t)) for t in lin(-1.455,1.455,10)],c,N)
def sq(n,x,y,ls0,c):
 loft(n,[[(x+a*d/2,y+b0*d/2,z) for a,b0 in [(-1,-1),(1,-1),(1,1),(-1,1)]] for z,d in ls0],c)
plan=dict(铺装=[],树池=[],景柱=[],植穴=[],亭=[],题字=[],灯=[],排水=[],展窗=[],绿岛=[],路沿=[])
M=44.53;H=.012;S=.006
zero=(-116.07,-28.47)
def fromgate(u,v):return (-116.07+(u+v)/sqrt(2),-28.47+(v-u)/sqrt(2))
pool=[(round(x*.73,4),round(y*.73,4)) for x in [-141.5,-129.5,-109.5,-97.5] for y in [36.5,48.5,74.5,86.5]]
posts=[(round(x*.73,4),round(y*.73,4)) for x in [-144.5,-135.5,-126.5,-112.5,-103.5,-94.5] for y in [28.5,42.5,80.5,94.5]]
# 北侧斜园与南侧两个三角绿岛。绿地区域在铺装轮廓内直接扣除。
gardens=[]
def garden(pts,radius=1.1):
 q=soft(Polygon(pts),radius);assert q.is_valid
 gardens.append(q);plan['绿岛'].append(list(q.exterior.coords))
garden([(-105.12,-7.15),(-104.78,12.81),(-99.43,14.35),(-98.6,9.05),(-91.3,8.71),(-85,12.36)],1.4)
garden([(-94.76,-16.77),(-74.92,3.12),(-74.92,-16.77)],1.56)
garden([(-105.03,76.43),(-98.73,75.89),(-98.23,80.83),(-90.57,80.63),(-84.31,76.22),(-104.8,95.65)],1.32)
garden([(-100,94.5),(-82.13,77.22),(-81.2,81.12),(-84.7,89.25),(-90.42,94.5)],1.05)
garden([(-77.44,85.58),(-77.1,94.04),(-85.67,94.04)],.86)
# 最靠教学门厅的绿带在现有入口两侧退让。
for ya,yb in [(3.95,27.5),(61.56,83.72)]:garden([(-61.56,ya+1.44),(-57.98,ya),(-57.98,yb),(-61.56,yb-1.15)],.69)
mound=move(soft(pad(0,0,11.15,1.48),.731),-95.265,-7.665,45)
huts=[(-94.535,12.045),(-94.535,77.745)]
for script in ['ground','court','canopies','stone','emblem','green']:
 if (p/'Scripts'/(script+'.py')).exists():unit(script)
parts=[[*k,v] for k,v in g.C.items()]
names=['_'.join([q,f,n]) for q,f,z,n,c,v in parts]
assert len(set(names))==len(names),[k for k,v in collections.Counter(names).items() if v>1]
assert all(len(n.encode('utf-8'))<=62 for n in names)
(out/'parts.json').write_text(json.dumps(dict(keep=keep,remove=remove,parts=parts),ensure_ascii=False,separators=(',',':')),'utf8')
dump(out/'layout.json',plan)
print(Z,len(keep),'保留',len(parts),'新件',sum(len(v[-1]) for v in parts),'实体',collections.Counter(v[1] for v in parts))
