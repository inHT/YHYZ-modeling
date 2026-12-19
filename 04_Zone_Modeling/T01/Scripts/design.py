"""教学一翼。读入 03 的几何工具，采用已核定轴线和板厚，输出 T01 装配清单。"""
from pathlib import Path
import sys,json,collections
import numpy as np
from math import *
from shapely import Polygon,Point,LineString,box,union_all,affinity,get_parts
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
prev=p.parents[1]/'03_Main_Structure'
sys.path.insert(0,str(prev/'Scripts'))
import structure as g
from structure import B,post,wall,lin,mid,rect,oval,prism,slab,level
g.region('T01')
A=-51.83;E=13.14;N=-6.57;S=-21.17
nw=N-.38;cw=-16.05
T=[.45,4.35,8.25,12.15,16.05,19.95]
axes=[-40.88+i*10.95 for i in range(6)]
centers=mid(axes[0],axes[-1],5)
columns=[-50.53,-46.23,-44.16,-37.60]+lin(-40.73,12.81,10)[1:]
stage=int(sys.argv[1])
pairs=[2] if stage==1 else range(5)
floors=[2,3] if stage==1 else range(1,6)
remove=set()
def replace(i,*nn):
 for n in nn:remove.add('T01_'+(i if type(i)==str else f'F{i:02d}')+'_'+n)
def patch(tag,poly,d0,d1,c='墙',axis='Y'):
 if not poly.is_empty:prism(tag,poly,min(d0,d1),max(d0,d1),c,axis)
def blade(tag,x,y,z,u,v,h,c='铁'):
 B(tag,x-u/2,x+u/2,y-v/2,y+v/2,z,h,c)
# 横纵边同时压在玻璃外侧，止于开启扇框，不叠面。
def window(tag,x,y,z,w=2.7,h=2.10,facing=1,n=4,op=-1,axis='Y',lite=.45):
 a,b=x-w/2,x+w/2;bt=z+.065;tp=z+h-.065;tr=z+h-lite
 def depth(d):return y-facing*d
 def make(name,poly,d1,d2,style):
    patch(tag+name,poly,depth(d1),depth(d2),style,axis)
 cells=[]
 for count,base,high in [(n,bt,tr-.035),(max(1,n//2),tr+.035,tp)]:
    for j in range(count):
        lo=a+j*w/count+(.035 if j else .065)
        hi=a+(j+1)*w/count-(.035 if j<count-1 else .065)
        cells.append(rect(lo,hi,base,high))
 make('框梃',rect(a,b,z,z+h)-union_all(cells),.12,.215,'铁')
 for j,q in enumerate(cells):
    if n==4 and j<n and j in (0,3):
        left,bottom,right,top=q.bounds
        leaf=q.buffer(-.008,join_style=2)
        inner=leaf.buffer(-.039,join_style=2)
        seal=q-leaf
        if j==op:
            for u in [left+.064,right-.064]:
                seal-=rect(u-.039,u+.039,top-.008,top)
        make('压框',seal,.12,.215,'底')
        # 开扇避开顶横梃，保留短转轴，局部网格绕顶边旋转。
        if j==op:
            assert facing==1 and axis=='Y'
            pivot=np.array([x,y-.135,top-.008])
            angle=radians(13)
            def angled(nm,s,d1,d2,col):
                k=('T01',g.fl,round(g.datum,4),tag+nm,col)
                m=len(g.C[k]);make(nm,s,d1,d2,col)
                for m0 in range(m,len(g.C[k])):
                    v,f=g.C[k][m0]
                    vv=(np.array(v)-pivot)@np.array([[1,0,0],[0,cos(angle),sin(angle)],[0,-sin(angle),cos(angle)]])+pivot
                    g.C[k][m0]=(vv.round(6).tolist(),f)
            angled('悬窗',leaf-inner,.135,.176,'铁')
            angled('悬扇玻璃',inner,.152,.160,'窗')
            for u in [left+.064,right-.064]:
                B(tag+'铰座',u-.039,u+.039,y-.17,y-.135,top-.008,top,'钢')
        else:
            make('开启框',leaf-inner,.12,.182,'铁')
            make('玻璃',inner,.16,.168,'窗')
    else:make('玻璃',q,.16,.168,'窗')
 # 外沿挑出 40 mm，面向排水方向下落 9 mm。
 v0=depth(.12);v1=depth(-.04)
 prof=Polygon([(v0,z),(v1,z),(v1,z+.028),(v0,z+.037)])
 if axis=='Y':prism(tag+'窗台',prof,a+.001,b-.001,'钢','X')
 else:prism(tag+'窗台',prof,a+.001,b-.001,'钢','Y')
def door(tag,x,y,z,axis='Y',side=-1,sg=1):
 # 面向外廊或 T05 的 DR1，门槛齐平，视窗、护脚与压条分别装配。
 def piece(nm,poly,d0,d1,col):
    patch(tag+nm,poly,y-side*d0,y-side*d1,col,axis)
 outside=rect(x-.55,x+.55,z,z+2.25)
 inside=rect(x-.48,x+.48,z,z+2.18)
 piece('门套',outside-inside,.025,.137 if axis=='X' else .272,'铁')
 vision=x+sg*.228
 leaf=rect(x-.477,x+.477,z+.009,z+2.178)
 light=rect(vision-.12,vision+.12,z+1.02,z+1.90);gl=light.buffer(-.027,join_style=2)
 piece('门扇',leaf-light,.053,.103,'门')
 piece('观察框',light-gl,.048,.108,'铁')
 piece('侧光',gl,.074,.082,'窗')
 piece('护板',rect(x-.467,x+.467,z+.016,z+.196),.049,.053,'钢')
 for k in (.24,1.08,1.94):
    u=x-sg*.48
    piece('门铰',rect(min(u,u+sg*.003),max(u,u+sg*.003),z+k,z+k+.13),.059,.098,'钢')
 xx=x+sg*.382
 for sign,offset in [(1,.053),(-1,.103)]:
    def thing(n,l,r,u,v,d1,d2):
        piece(n,rect(min(l,r),max(l,r),z+u,z+v),offset-sign*d1,offset-sign*d2,'钢')
    thing('锁座',xx-.023,xx+.023,.88,1.02,0,.012)
    neck=.032 if axis=='X' and sign==1 else .048
    thing('把颈',xx-.011,xx+.011,.961,.983,.012,neck)
    thing('把手',xx-.125*sg,xx+.011*sg,.958,.986,neck,neck+.019)
def build():
 for f in ['teaching']+(['corridor','stair','roof'] if stage>1 else []):
    exec((p/'Scripts'/(f+'.py')).read_text('utf8'),globals().copy())
 data={'parts':[[*key,val] for key,val in g.C.items()],'remove':sorted(remove)}
 (e/f'parts{stage}.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),'utf8')
 print('新增对象',len(g.C),'实体',sum(map(len,g.C.values())),'替换',len(remove))
if __name__=='__main__':build()
