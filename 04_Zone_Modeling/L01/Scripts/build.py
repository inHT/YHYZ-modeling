"""立春图书馆 米制放样。复用主体的闭合截面、F01/C04 的杆件算法和链接网格装配法。"""
from base import *
import collections,random,math,numpy as np
from math import cos,sin,tau,pi,sqrt,ceil,floor,atan2
import shapely as sh
from shapely import box,Point,Polygon,LineString,union_all,affinity,get_parts
sys.path.insert(0,str(r/'03_Main_Structure/Scripts'))
import structure as g
from structure import B,prism,level,oval,rect,mid,lin
from structure import slab,post,flight,wall
Z=sys.argv[1];assert Z in ['L01','L02'];g.region(Z)
out=e if Z=='L01' else e2
P=rd(e/'before.json')
legacy=sorted(x for x in P['old'] if x.startswith(Z+'_'))
retain=['大阶平台','前庭大阶','入口弧带','通高首跑','通高返跑','半层平台','阅读楼板','框架柱','折返梯','顶层封板'] if Z=='L01' else ['下沉底板','下沉挡墙','舞台','阶梯席基座','厅侧梯段','环厅平台','低厅屋盖','跨厅主梁','矮墙']
keep=[n for n in legacy if n.split('_')[-1] in retain];remove=sorted(set(legacy)-set(keep))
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
plan=dict(窗=[],门=[],字=[],竖栅=[],座席=[],护栏=[],屋面=[],隔断=[],书架=[],踏步=[])
W=-141.62;E=-121.91;F=-116.07;M=44.53;S=-.73;N=90.52
H=[1.35,7.20,11.10,15.,18.90];A=M-39.6;D=M+39.6
pit=rect(-167.90,W-4,M-14,M+14)
ol=Polygon([(W,5.11),(-152.57,5.11),(-172.28,24.82),(-172.28,65.70),(-152.57,84.68),(W,84.68)])
def panelbox(n,u,v,z,h0,a,b,c,ax='X'):
 panel(n,rect(u,v,z,h0),a,b,c,ax)
def glass(n,u,v,z,h0,a,b,ax='X',rows=1,cols=1,shadow=(),tone='雾玻',edge=.06,record=True):
 # 明框分片，固定玻璃落在深梃中部，逐个扣掉横竖分格。
 panelbox0=lambda nm,x1,x2,z0,z1,c,i,j:panelbox(n+nm,x1,x2,z0,z1,a+(b-a)*i,a+(b-a)*j,c,ax)
 ring(n+'外框',rect(u,v,z,h0),a,b,edge,'炭',ax)
 xs=lin(u+edge,v-edge,cols)
 zs=lin(z+edge,h0-edge,rows) if type(rows)==int else [z+edge,*rows,h0-edge]
 for x in xs[1:-1]:panelbox0('竖梃',x-.0325,x+.0325,z+edge,h0-edge,'炭',0,1)
 for k,(x,y) in enumerate(zip(xs,xs[1:])):
    x+=.0325 if k else 0;y-=.0325 if k<cols-1 else 0
    for zz in zs[1:-1]:panelbox0('中挺',x,y,zz-.0275,zz+.0275,'炭',.03,.84)
    for j,(z1,z2) in enumerate(zip(zs,zs[1:])):
        z1+=.0275 if j else 0;z2-=.0275 if j<len(zs)-2 else 0
        if j in shadow:panelbox0('层间背衬',x,y,z1,z2,'深',.72,.94)
        panelbox0('玻璃',x,y,z1,z2,tone,.29,.39)
        if record:plan['窗'].append([n,ax,(x+y)/2,(z1+z2)/2,a,b])
def doors(n,center,z,a,b,ax='X',width=2.1,height=2.7,wood=False):
 u=center-width/2;v=center+width/2
 def part(nm,x1,x2,z1,z2,c,i,j):panelbox(n+nm,x1,x2,z+z1,z+z2,a+(b-a)*i,a+(b-a)*j,c,ax)
 for x in [u,v-.07]:part('门套',x,x+.07,0,height,'炭',0,1)
 part('上框',u+.07,v-.07,height-.07,height,'炭',0,1)
 for sg in [-1,1]:
    l,h0=(u+.07,center) if sg<0 else (center,v-.07)
    ring(n+'扇框',rect(l,h0,z,z+height-.07),a+.21*(b-a),a+.71*(b-a),.084,'橡木' if wood else '炭',ax)
    part('踢板',l+.084,h0-.084,.084,.28,'嵌',.31,.61)
    part('门芯',l+.084,h0-.084,.28,height-.154,'暖木' if wood else '清',.37,.56)
    for j in [0,1]:
        d0=a+(b-a)*(.21 if not j else .71);d1=d0+math.copysign(.078,(b-a)*(2*j-1));x=center+sg*.045
        def pt(d,zz):return (d,x,z+zz) if ax=='X' else (x,d,z+zz)
        rod(n+'把手',pt(d1,.89),pt(d1,1.54),.017,'钢',12)
        for zz in [.937,1.49]:rod(n+'把座',pt(d0,zz),pt(d1,zz),.013,'钢',10)
 plan['门'].append([n,ax,center,z,a,b])
def fence(n,x,y,X,Y,z,Z0,h0=1.3,glass0=True):
 # 沿直线或坡道等分立柱，顶面斜率与底部相同。
 dx=X-x;dy=Y-y;dl=math.hypot(dx,dy);num=ceil(dl/1.43)
 ux=dx/dl;uy=dy/dl
 def at(t,dh):return (x+t*dx,y+t*dy,z+t*(Z0-z)+dh)
 for j in range(num+1):
    pos=at(j/num,0)
    pole(n+'立柱',*pos,pos[2]+h0,.022,'嵌',12)
    if j==num:continue
    a1=np.array(at(j/num,0));a2=np.array(at((j+1)/num,0))
    if glass0:
        q=LineString([a1[:2]+np.array([ux,uy])*.023,a2[:2]-np.array([ux,uy])*.023]).buffer(.008,cap_style=2)
        def hz(off):return lambda a,b:z+((a-x)*ux+(b-y)*uy)*(Z0-z)/dl+off
        prism(n+'夹胶',q,hz(.113),hz(h0-.063),'清')
        for hh in [.168,h0-.146]:
            for j0,sc in [(j,1),(j+1,-1)]:
                start=np.array(at(j0/num,hh));rod(n+'扣件',start,start+np.array([ux,uy,0])*.052*sc,.019,'钢',10)
    else:
        for k in range(1,11):
            pos=at((j+k/11)/num,.082)
            pole(n+'细杆',*pos,pos[2]+h0-.082,.009,'炭',8)
 if not glass0:rod(n+'下横',at(0,.082),at(1,.082),.015,'嵌')
 rod(n+'压手',at(0,h0),at(1,h0),.026,'钢')
 plan['护栏'].append([x,y,X,Y,z,Z0,h0])
def plates(n,shape,a,b,c='面',ax='X',cw=1.5,rh=.75):
 # 用连续背墙承接板缝，边板实际裁切到洞口。
 x0,z0,x1,z1=shape.bounds
 xx=lin(x0,x1,max(1,round((x1-x0)/cw)));zz=lin(z0,z1,max(1,round((z1-z0)/rh)))
 for j0,(x,y) in enumerate(zip(xx,xx[1:])):
    for j1,(lo,hi) in enumerate(zip(zz,zz[1:])):
        q=rect(x+.004,y-.004,lo+.004,hi-.004)&shape
        for bit in get_parts(q):
            if bit.area>.0002 and min(np.subtract(bit.bounds[2:],bit.bounds[:2]))>.014:
                panel(n+'板组%02d'%(j0//4),bit,a,b,c,ax)
def sidewall(n,shape,plane,sg=1,ax='X',deep=.31,pan=True):
 panel(n+'墙体',shape,plane-sg*deep,plane-sg*.053,'墙',ax)
 if pan:plates(n,shape,plane-sg*.053,plane,ax=ax)
 else:panel(n+'表皮',shape,plane-sg*.053,plane,'瓷',ax)
for u in (['front','east','easttop','inside'] if Z=='L01' else ['hall','audience','lowroof']):
 if (s0:=p/'Scripts'/(u+'.py')).exists():unit(u)
parts=[[*k,v] for k,v in g.C.items()]
names=['_'.join([q,f,n]) for q,f,z,n,c,v in parts]
assert len(set(names))==len(names),[k for k,v in collections.Counter(names).items() if v>1]
assert all(len(n.encode('utf-8'))<=62 for n in names)
(out/'parts.json').write_text(json.dumps(dict(keep=keep,remove=remove,parts=parts),ensure_ascii=False,separators=(',',':')),'utf8')
dump(out/'layout.json',plan)
print(Z,len(keep),'保留',len(parts),'新件',sum(len(v[-1]) for v in parts),'实体',collections.Counter(v[1] for v in parts))
