"""南折廊 米制放样。复用主体的闭合截面、F01/C04 的杆件算法和链接网格装配法。"""
from base import *
import collections,random,math,numpy as np
from math import cos,sin,tau,pi,sqrt,ceil,floor,atan2
import shapely as sh
from shapely import box,Point,Polygon,LineString,union_all,affinity,get_parts
sys.path.insert(0,str(r/'03_Main_Structure/Scripts'))
import structure as g
from structure import B,prism,level,oval,rect,mid,lin
from structure import slab,post,flight,wall
Z='S04';g.region(Z);out=e
old=rd(e/'before.json')['old']
keep=[q for q in old if q.endswith('折廊顶板') or q.endswith('折廊楼板') and q[4:7] in ('F03','F04','F05')]
remove=sorted(set(old)-set(keep));assert (len(keep),len(remove))==(4,11)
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
 # 栏杆、顶棚和幕片使用局部坐标，保存时转成校园世界坐标。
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

T=g.T;Y=rd(e/'config.json')['车口'];X=-40.88
plan=dict(标高=T,车口=Y,柱=[],栏=[],栅=[],接口=[],排水=[],照明=[],顶棚=[],过车=[],边界=[])
def floor(i):level(i,T[i-1])
def poly(tag,q,z,h,c):
 for sh0 in get_parts(q):
    if sh0.area>.000001:prism(tag,sh0,z,h,c)
def datum(sec,i):
 if i==6:level('RF',T[-1])
 else:floor(i)
# 保留原顶板和三至五层整板。沿南一翼接入处增补三角形平台。
original=next(t for t in rd(r/'03_Main_Structure/Evidence/geometry.json') if t[0]==Z and t[3]=='折廊顶板')
pts=[(x,y) for x,y,h in original[-1][0][0] if h==19.72]
raw=Polygon(pts)
assert raw.is_valid
A=-43.8;B0=-37.96;Ny=-21.17
diag=lambda y:A+(-63.266217-y)*128/127
vertices=[(A,Ny),(A,-50.37),(A,-67.16),(diag(-67.16),-67.16),(-14.124376,-92.71),(-16.79,-92.71),(-16.79,-109.5),(2.797829,-109.5),(28.54901,-135.05),(23.36,-135.05),(23.36,-151.84),(45.471215,-151.84),(45.471215,-154.91),(48.16,-154.91),(48.16,-150.36),(52.76,-150.36),(52.76,-148.06),(52.271148-2.30*128/127,-148.06),(B0,-60.833783),(B0,Ny)]
outline=Polygon(vertices);assert outline.exterior.is_ccw and raw.difference(outline).area<.0001
extra=union_all([Polygon([(A,-63.266217),vertices[2],vertices[3]]),Polygon([*vertices[11:14],(48.16,-154.507779)]),Polygon([(52.271148,-150.36),*vertices[15:18]])])
assert abs(raw.area+extra.area-outline.area)<1e-4
plan['边界']=vertices
walls=[(A,-50.37,-63.46,-66.04),(-16.79,-92.71,-105.80,-108.38),(23.36,-135.05,-148.14,-150.72)]
# 自由外沿，边坐标 s 为行进方向，t 正向指向廊内。
pairs=list(zip(vertices,vertices[1:]+vertices[:1]))
def frame(j):
    a,b=pairs[j];d=np.subtract(b,a);L=np.linalg.norm(d)
    return np.array(a),d/L,np.array([-d[1],d[0]])/L,float(L)
def xyz(j,s,t):
    a,u,v,L=frame(j);return tuple(a+s*u+t*v)
def axes(j,i):
    a,u,v,L=frame(j);g.region(Z,*a,math.degrees(atan2(u[1],u[0])));datum(j,i);return L
def reset(i):g.region(Z);datum(0,i)
# 端头在内拐处作斜切，楼面接头处只在本侧收头。
edges=[0,2,3,4,6,7,8,10,11,12,15,16,17,18]
def joints(j):
    a,u,v,L=frame(j)
    d1=frame(j-1)[1];d2=frame(j+1)[1]
    la=-np.dot(d1,v)/(1+np.dot(d1,u));lb=-np.dot(d2,v)/(1+np.dot(d2,u))
    if j in [0,2,6,10]:la=0
    if j==15:la=0
    if j in [4,8,12,18]:lb=0

    return la,lb
def band(j,d,f,delta=0):
    L=frame(j)[3];l,r0=joints(j)
    st=.14 if j==0 else .212 if j in (2,6,10) and f>0 else 0;end=.14 if j==18 else .212 if j in (4,8) and f>0 else 0
    return Polygon([(st+l*d+delta,d),(L-end+r0*d-delta,d),(L-end+r0*f-delta,f),(st+l*f+delta,f)])
def fmt(j):return '%02d'%j
# 三角形接头和南二、三翼各一处扇形平台均沿原位置。
for i in range(1,7):
 reset(i);z=T[i-1]
 if i<=2:
    reach=4.11 if i==1 else 4.9
    slab('折廊楼板',outline-rect(A-1,B0+1,Y-reach,Y+reach),z,.45 if i==1 else .23)
 else:slab('三角补板',extra,z,.23,'顶' if i==6 else '板')
 if i==6:continue
 for j,(x,hi,y,lo) in enumerate(walls):
    # 廊侧非教学用墙面保留整洁分缝，翼内后续接室内装修。
    B('翼端隔墙',x,x+.212,y,hi,z,z+3.67,'墙')
    if j:B('翼端回挡',x,x+.212,lo-1.12,lo,z,z+3.67,'墙')
    plan['接口'].append([i,j+1,x,(y+lo)/2,lo,y])
    # 接缝在足下，仅凸起三毫米。
    B('翼端接缝',x,x+.046,lo,y,z,z+.003,'钢')
 for x,y in [(-12.68,-101.78),(-12.68,-106.92),(-7.22,-106.92),(27.78,-144.07),(27.78,-149.15),(33.29,-149.15),(33.29,-144.07),(38.55,-149.15),(-12.68,-96.63),(27.78,-139.07)]:
    if outline.buffer(-1.44).contains(Point(x,y)):
        post(x,y,z,z+3.67,.49,tag='厅内承柱');plan['柱'].append([x,y,z,z+3.67])
for n in ['bridge','frame','screen','finish','roof','corners']:
 if (p/'Scripts'/(n+'.py')).exists():unit(n)
parts=[[*k,v] for k,v in g.C.items()]
names=['_'.join([q,f,n]) for q,f,z,n,c,v in parts]
assert len(set(names))==len(names),[k for k,v in collections.Counter(names).items() if v>1]
assert all(len(n.encode('utf-8'))<=62 for n in names)
(out/'parts.json').write_text(json.dumps(dict(keep=keep,remove=remove,parts=parts),ensure_ascii=False,separators=(',',':')),'utf8')
dump(out/'layout.json',plan)
print(Z,len(keep),'保留',len(parts),'新件',sum(len(v[-1]) for v in parts),'实体',collections.Counter(v[1] for v in parts))
