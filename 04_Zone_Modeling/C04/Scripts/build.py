"""从 C04 原控制板提取跨度、孔形与控制线。仅提交 C04 对象清单。"""
import sys,collections,json,hashlib
from pathlib import Path
import numpy as np
from math import *
from shapely import Polygon,LineString,Point,union_all,box,get_parts,set_precision
from shapely.ops import substring
p=Path(__file__).resolve().parents[1];e=p/'Evidence';r=p.parents[1]
sys.path.insert(0,str(r/'03_Main_Structure/Scripts'))
import structure as g
from structure import level,prism,B,rect,lin,mid,oval
g.region('C04')
base=json.loads((e/'before.json').read_text('utf8'))
old=json.loads((r/'03_Main_Structure/Evidence/geometry.json').read_text('utf8'))
orig={q+'_'+f+'_'+n:solids for q,f,z,n,c,solids in old if q=='C04'}
assert set(orig)==set(base['old'])
remove=sorted(k for k in orig if k.endswith('跨路桥面'))
assert len(remove)==3
R=31.025;M=46.72
# 实际环口 96 边底线保留。环外偏移沿原边法线，新增各道线条同心。
hole=oval(R,M,2.55,4.38,96)
pts=orig[remove[1]][0][0]
actual=Polygon([(x,y) for x,y,z in pts[4:100]])
assert actual.symmetric_difference(hole).area<.00002
def loop(dist):return hole.buffer(dist,join_style=2) if dist else hole
def band(t,u):return loop(u)-loop(t)
def strip(tag,t,u,z,h,col):prism(tag,band(t,u),z,h,col)
def add(tag,v,faces,col='钢'):
 g.C['C04',g.fl,round(g.datum,4),tag,col].append((np.array(v).round(6).tolist(),faces))
def rod(tag,start,end,radius,col='钢',n=16):
 # 带端盖圆杆，局部坐标按轴线构造。夹件与玻璃面相接，避免互穿。
 a=np.array(start);b=np.array(end);axis=b-a;axis/=np.linalg.norm(axis)
 u=np.cross(axis,[0,0,1] if abs(axis[2])<.99 else [0,1,0]);u/=np.linalg.norm(u)
 v=np.cross(axis,u)
 points=[t+radius*(u*cos(i*tau/n)+v*sin(i*tau/n)) for t in (a,b) for i in range(n)]
 add(tag,points,[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)]+[list(range(n))[::-1],list(range(n,2*n))],col)
def cut(tag,poly,z,h,c):
 # 异形铺地保留环形切线。排除数值运算形成的无面积线。
 for shape in get_parts(poly):
    if shape.geom_type=='Polygon' and shape.area>1.e-6:prism(tag,shape,z,h,c)
plan={'中心':[R,M],'支承':[],'桥':[],'外缘':[],'孔沿':[],'版本':'04.C04.1','模块':sys.argv[1:]}
for j,n in enumerate(remove):
 level('B0'+str(j+1),5.65)
 x,y,z=np.array(orig[n][0][0]).T
 W=round(min(x),5);E=round(max(x),5);u=round(min(y),5);v=round(max(y),5)
 w=round(v-u,5);m=round((u+v)/2,5);A=W+.04;D=E-.04
 assert abs(W-27.01)<1.e-6 and abs(E-35.04)<1.e-6
 plan['桥'].append([W,E,u,v,m,w])
 def outline(l,r,b,t):return rect(l,r,b,t)-hole if j==1 else rect(l,r,b,t)
 # 照片中柱子在路肩内。优先对准附房实墙，保留门前通道及台阶。
 ys=[[7.97,10.33],[39.19,45.54,51.46],[84.69,87.07]][j]
 for script in sys.argv[1:]:
    src=p/'Scripts'/(script+'.py')
    exec(compile(src.read_text('utf8'),str(src),'exec'))
parts=[[*k,vv] for k,vv in g.C.items()]
assert not set(orig)&{q+'_'+f+'_'+t for q,f,z,t,c,sol in parts}
for fname,data in [('parts',dict(remove=remove,parts=parts)),('layout',plan)]:
 (e/(fname+'.json')).write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'),default=float),'utf8')
print('新增',len(parts),'构件实体',sum(len(i[-1]) for i in parts),'保留',len(orig)-len(remove),'改建',len(remove))
