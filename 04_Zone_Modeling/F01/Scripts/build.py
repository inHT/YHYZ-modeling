"""F01 参数装配。引用本地第三阶段闭合截面工具与已验收的 C04 杆件算法。"""
from base import *
import numpy as np,collections
from math import sin,cos,tau,pi,sqrt,ceil,floor
from shapely import Polygon,box,Point,union_all,get_parts,LineString
sys.path.insert(0,str(r/'03_Main_Structure/Scripts'))
import structure as g
from structure import level,prism,B,rect,lin,mid,oval,wall,slab,flight
g.region('F01')
P=rd(e/'before.json')
keep=['F01_PL_看台平台']
remove=sorted(set(P['old'])-set(keep))
assert len(remove)==11
A,D,H=35.04,40.46,50.36
S,N=-20.44,109.50
J,K=2.92,83.95
U,V=38.69,54.75
bridges=rd(p.parent/'C04/Evidence/layout.json')['桥']
plan=dict(桥=bridges,台阶=[],座椅=[],窗口=[],门=[],隔墙=[],棚线=[],防护=[],排水=[],座位颜色={},版本='04.F01.1')
def add(tag,v,faces,col='钢'):
 g.C['F01',g.fl,round(g.datum,4),tag,col].append((np.array(v).round(6).tolist(),faces))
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
for module in ['rooms','bowl','guard','trusses','skin']:
 script=p/'Scripts'/(module+'.py')
 if script.exists() and (len(sys.argv)==1 or module in sys.argv[1:]):exec(compile(script.read_text('utf-8-sig'),str(script),'exec'),globals())
parts=[[*k,v] for k,v in g.C.items()]
names=['_'.join([q,f,n]) for q,f,z,n,c,v in parts]
assert len(names)==len(set(names)),[k for k,v in collections.Counter(names).items() if v>1]
assert not set(names)&set(keep)
(e/'parts.json').write_text(json.dumps(dict(remove=remove,keep=keep,parts=parts),ensure_ascii=False,separators=(',',':')),'utf8')
dump(e/'layout.json',plan)
print('总对象',len(names)+len(keep),'实体',sum(len(k[-1]) for k in parts),'分组',collections.Counter(k[1] for k in parts))
