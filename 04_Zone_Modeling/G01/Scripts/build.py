"""G01 米制放样。复用主体的闭合截面、F01/C04 的杆件算法和链接网格装配法。"""
from base import *
import collections,random,math,numpy as np
from math import cos,sin,tau,pi,sqrt,ceil,floor,atan2
import shapely as sh
from shapely import box,Point,Polygon,LineString,union_all,affinity,get_parts
sys.path.insert(0,str(r/'03_Main_Structure/Scripts'))
import structure as g
from structure import B,prism,level,oval,rect,mid,lin
g.region('G01')
P=rd(e/'before.json');keep=['G01_EN_门柱','G01_EN_侧台踏步'];remove=sorted(set(P['old'])-set(keep));assert len(remove)==6
def place(tag,x,y,w,h):return rect(x-w/2,x+w/2,y-h/2,y+h/2)
def pad(x,y,w,h):return place('',x,y,w,h)
def ribbon(coords,w):return LineString(coords).buffer(w/2,cap_style=2,join_style=1,quad_segs=12)
def soft(poly,d):return poly.buffer(-d,join_style=2).buffer(d,quad_segs=12)
def add(tag,v,faces,col='钢'):
 g.C['G01',g.fl,round(g.datum,4),tag,col].append((np.array(v).round(6).tolist(),faces))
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

plan=dict(中心=[-116.07,-28.47],角度=-45,侧板=[],内窗=[],后门=[],肋位=[],文字=[],铺装=[],设施=[],灯笼=[])
def unit(n):
 script=p/'Scripts'/(n+'.py')
 exec(compile(script.read_text('utf-8-sig'),str(script),'exec'),globals())
def bar(n,x1,y1,x2,y2,w,z0,z1,col):
 prism(n,LineString([(x1,y1),(x2,y2)]).buffer(w/2,cap_style=2),z0,z1,col)
def profile(n,x,y,rows,c,N=32):
 # 水平环截面的回转实体，逐环共用顶点。
 vv=[];ff=[]
 for zz,rr in rows:
    st=len(vv)
    for k in range(N):
        an=tau*k/N;vv.append((x+rr*cos(an),y+rr*sin(an),zz))
        if st:
            a0=k+st;b0=(k+1)%N+st
            ff.append([a0-N,b0-N,b0,a0])
 ff.extend([list(range(N))[::-1],list(range(st,st+N))]);add(n,vv,ff,c)
# 局部 +X 指面向校园的右手，+Y 是入校方向。镜像只用于有共同依据的侧房。
def mirror(raw):
 for key,items in raw:
    q,f,z,t,c=key
    for v0,faces in items:
        xyz=np.array(v0)*[-1,1,1]
        g.C[q,'LW' if f=='RW' else 'LG' if f=='RG' else 'LT',z,t,c].append((xyz.tolist(),[face[::-1] for face in faces]))
A=9.15;D=25.;front=-3.12;end=-6.24;rear=4.65;elbow=14.85
outer=Polygon([(A,front),(elbow,front),(D,end),(D,rear),(A,rear)])
def fold(x):return front+min(0.,(x-elbow)*(end-front)/(D-elbow))
seat=union_all([pad(10.5,y,.82,1.06) for y in (-2.1,2.1)])
unit('wing')
mirror(list(g.C.items()))
unit('lintel')
for detail in ('apron','stone','letter','fixtures'):
 if (p/'Scripts'/(detail+'.py')).is_file() and (len(sys.argv)==1 or detail in sys.argv[1:]):unit(detail)
parts=[[*k,v] for k,v in g.C.items()]
names=['_'.join([q,f,n]) for q,f,z,n,c,v in parts]
assert len(set(names))==len(names),[k for k,v in collections.Counter(names).items() if v>1]
assert all(len(n.encode('utf-8'))<64 for n in names)
# 保留局部参数化网格作为装配依据，向校园接口写出相同构件的世界坐标。
for dest in ['local','parts']:
 if dest=='parts':
    for q,f,z,n,c,v in parts:
        for i,(pts,faces) in enumerate(v):
            x,y,z1=np.array(pts).T;xyz=np.column_stack(((x+y)/sqrt(2)-116.07,(y-x)/sqrt(2)-28.47,z1))
            v[i]=(xyz.round(6).tolist(),faces)
 (e/(dest+'.json')).write_text(json.dumps(dict(keep=keep,remove=remove,parts=parts),ensure_ascii=False,separators=(',',':')),'utf8')
dump(e/'layout.json',plan)
print('G01',len(parts)+2,'件，新实体',sum(len(t[-1]) for t in parts),collections.Counter(q[1] for q in parts))
