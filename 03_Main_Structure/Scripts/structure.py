"""校园主体几何。宿主 Python 和 Shapely 2.1 计算截面，Blender 单独装配。单位米。"""
from pathlib import Path
from math import *
import csv,json,collections,sys
import numpy as np
from shapely import Polygon,Point,LineString,box,union_all,constrained_delaunay_triangles,orient_polygons,get_parts,affinity
p=Path(__file__).resolve().parents[1]
e=p/'Evidence'
k=.73
dims=json.loads((p.parent/'02_Architecture_Bible/Evidence/dimensions.json').read_text('utf8'))['区域标高']
T,D,R,L=[dims[i] for i in ('T','D','R','L01')]
C=collections.defaultdict(list)
def region(code,x=0,y=0,deg=0):
    global zone,origin,u,v
    zone=code
    origin=np.array((x,y))
    u=np.array((cos(radians(deg)),sin(radians(deg))))
    v=np.array((-u[1],u[0]))
    level(0,0)
def level(i,h):
    global fl,datum
    fl='F%02d'%i if isinstance(i,int) else i
    datum=h
def lin(a,b,n):return list(np.linspace(a,b,n+1))
def mid(a,b,n):return [a+(b-a)*(i+.5)/n for i in range(n)]
def rect(a,b,c,d):
    assert b>a and d>c,(zone,a,b,c,d)
    return box(a,c,b,d)
def oval(x,y,a,b,n=96):
    return Polygon([(x+a*cos(t*2*pi/n),y+b*sin(t*2*pi/n)) for t in range(n)])
def prism(tag,shape,bot,top,col='墙',axis='Z'):
    # 截面严格闭合，按局部平面受约束三角化，两端共用轮廓。
    if shape.is_empty:return
    if shape.geom_type!='Polygon':
        for s in get_parts(shape):
            if s.area>1e-7:prism(tag,s,bot,top,col,axis)
        return
    shape=orient_polygons(shape.simplify(.000001))
    assert shape.is_valid and shape.area>1e-7,(tag,shape)
    pts=[]; faces=[]
    for ring in [shape.exterior,*shape.interiors]:
        i=len(pts); pts.extend(ring.coords[:-1])
        for j in range(i,len(pts)):
            l=j+1 if j+1<len(pts) else i
            faces.append([j,l])
    ids={d:i for i,d in enumerate(pts)}
    n=len(pts)
    assert n==len(ids)
    faces=[[j,l,l+n,j+n] for j,l in faces]
    if n==4 and shape.equals(shape.convex_hull):tri=[[0,1,2,3]]
    else:tri=[[ids[q] for q in t.exterior.coords[:-1]] for t in orient_polygons(constrained_delaunay_triangles(shape)).geoms]
    for t in tri:faces.extend([t[::-1],[i+n for i in t]])
    a,b=np.array(pts).T
    z0=bot(a,b) if callable(bot) else a*0+bot
    z1=top(a,b) if callable(top) else a*0+top
    assert np.min(z1-z0)>.0001,(zone,tag,np.min(z1-z0))
    x,y,z=np.tile(a,2),np.tile(b,2),np.r_[z0,z1]
    if axis=='X':x,y,z=z,x,y
    if axis=='Y':x,y,z=x,z,y;faces=[q[::-1] for q in faces]
    xy=origin+x[:,None]*u+y[:,None]*v
    verts=np.column_stack([xy,z]).round(6)
    C[zone,fl,round(datum,4),tag,col].append((verts.tolist(),faces))
def B(tag,a,b,c,d,z,h,col='墙'):
    prism(tag,rect(a,b,c,d),z,h,col)
def post(x,y,z,h,w=.55,d=None,tag='框架柱',col='墙'):
    d=d or w
    B(tag,x-w/2,x+w/2,y-d/2,y+d/2,z,h,col)
def wall(tag,a,b,y,t,z,h,holes=(),axis='Y',col='墙'):
    # 洞口用中心、宽、窗台、净高描述，门洞贯穿下沿。
    shape=rect(a,b,z,h)
    if holes:shape=shape-union_all([rect(x-w/2,x+w/2,z+s-(.01 if s==0 else 0),z+s+dh) for x,w,s,dh in holes])
    prism(tag,shape,y,y+t,col,axis)
def slab(tag,shape,z,t=.23,col='板'):
    prism(tag,shape,z-t,z,col)
def slope(tag,points,a,b,axis='X',col='顶',t=.24):
    prism(tag,Polygon(points+[(x,z-t) for x,z in reversed(points)]),a,b,col,axis)
def edge(tag,points,a,b,z,axis='X',col='墙'):
    prism(tag,Polygon([(points[0][0],z)]+points+[(points[-1][0],z)]),a,b,col,axis)
def flight(tag,x,y,width,z,dz,n,g=.30,axis='Y',sg=1,base=None,col='阶'):
    # 沿局部 X（轴参数 Y）或 Y 走，折线顶面，梯板底与平台对接。
    pts=[]
    for j in range(n-1):
        end=x+sg*g*j
        pts.append((end,z+(j+1)*dz/n))
        end+=sg*g;pts.append((end,z+(j+1)*dz/n))
    pts.extend([(end,base if base!=None else z+dz-.23),(x,base if base!=None else z-.23)])
    prof=Polygon(pts)
    if z in (.45,1.35) and base==None:prof=prof.intersection(box(-500,z,500,500))
    prism(tag,prof,y,y+width,col,axis)
def stairwell(x,y,z,dz,n,sg=1):
    # 两跑折返梯，入口在 x 处，另端有独立半层平台。
    a=x+sg*(n-1)*.30
    flight('折返梯',x,y,1.8,z,dz/2,n,sg=sg)
    flight('折返梯',a,y+1.95,1.8,z+dz/2,dz/2,n,sg=-sg)
    slab('半层平台',rect(min(a,a+sg*2.1),max(a,a+sg*2.1),y,y+3.75),z+dz/2,col='阶')
def parapet(shape,z,h=.6,w=.18,tag='矮墙'):
    prism(tag,shape-shape.buffer(-w,join_style=2),z,z+h)
def roof(z):
    level('RF',z)
def save():
    data=[[*key,val] for key,val in C.items()]
    (e/'geometry.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),'utf8')
    print('构件组',len(C),'实体',sum(map(len,C.values())),'分区',sorted(set(t[0] for t in C)))
def run(*files):
    for f in files:exec((p/'Scripts'/(f+'.py')).read_text('utf8'),globals())
    save()
if __name__=='__main__':run(*sys.argv[1:])
