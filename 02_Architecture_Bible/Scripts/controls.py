"""由面心样本形成设计坐标表。脚本只写第二阶段底稿。"""
import ast,csv,json,math
from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parents[1]
src=p.parent/'01_Building_Analysis'
e=p/'Evidence'
zones=ast.literal_eval(next(i.value for i in ast.parse((src/'Scripts/zones.py').read_text('utf8')).body if isinstance(i,ast.Assign) and i.targets[0].id=='zones'))
xy=.73
h={'G01':12.6,'G02':0,'L01':21.6,'L02':11.9,'T05':21.95,'T06':12.95,'T07':0,'S04':20.65,'S05':26.4,'H01':20.6,'F01':14.4,'F02':0,'F03':0,'F04':0,'R01':16.25,'C01':4.65,'C02':4.85,'C03':4.85,'C04':5.65,'C05':0}
levels={'T':[.45,4.35,8.25,12.15,16.05,19.95],'D':[.45,4.05,7.65,11.25,14.85,18.45,22.05],'R':[.45,4.95,9.45,13.95],'L01':[1.35,7.2,11.1,15,18.9],'L02':[-1.95,1.35,7.2,11.1],'H':[-1.65,.35,.45,7.6,12.8,18]}
for i in range(1,6):
    h['D0'+str(i)]=24.65
    if i<5:h['T0'+str(i)]=21.95
    if i<4:h['S0'+str(i)]=22.95
data=[]
for key,name,bbox,pos,notes,bottom in zones:
    if key=='C04':bbox=(33,51,5,125);pos=(42.5,64)
    if key=='T06':pos=(-52,61.5)
    if key=='F02':pos=(131,68)
    data.append([key,name,*bbox,*pos,round(pos[0]*xy,3),round(pos[1]*xy,3),h[key]])
assert len(h)==len(data)==32
with (e/'controls.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow('编号 名称 X左_BU X右_BU Y下_BU Y上_BU 索引X_BU 索引Y_BU 索引X_m 索引Y_m 控制顶_m'.split())
    w.writerows(data)
x,y,z,a=np.load(e/'surface.npy').T
X,Y,Z,u,v,w,A,k=np.load(e/'types.npy').T
K=np.array(json.loads((e/'names.json').read_text('utf8')))[k.astype(int)]
def bands(vals):
    vs=np.unique(vals)
    return [[float(g.min()),float(g.max())] for g in np.split(vs,np.where(np.diff(vs)>1.01)[0]+1) if len(g)]
def span(mask):
    return [[round(float(j[mask].min()),3),round(float(j[mask].max()),3)] for j in [(x+y)/2**.5,(x-y)/2**.5]]
b={}
for i in range(33,49):
    b[i]=bands(y[(x>i)&(x<i+1)&(y>5)&(y<125)&(z==-33)])
assert b[42]==[[7.5,16.5],[53.5,57.5],[70.5,74.5],[113.5,122.5]]
m=(X>-60)&(X<18)&(Y>-23)&(Y<-10)&(Z>-35)&(Z<-29)
f=(K=='water')&(Z<-41)&(Z>-42)&(X<90)&(Y<-60)&(w>.99)
poly=np.loadtxt(src/'Evidence/perimeter.csv',delimiter=',',skiprows=1)
xx,yy=poly.T
area=abs(xx@np.roll(yy,-1)-yy@np.roll(xx,-1))/2
track=(K=='white_concrete')&(Z==-42)
dims={'平面默认':xy,'高度参照斜率':.65,'区域标高':levels,'多边形面积':float(area),'W2换算':math.sqrt(168.374*2000/3/area),'设计反算面积':area*xy**2,'跑道假定八道外包反算':[(2*36.5+16*1.22)/124,(84.39+2*36.5+16*1.22)/240],'跑道白线横切':bands(X[track&(Y>60)&(Y<61)&(X>=68)&(X<194)]),'跑道白线纵切':bands(Y[track&(X>130)&(X<131)&(Y>-54)&(Y<190)]),'T01橡木门中心':bands(X[m&(K=='oak_door')]),'T01玻璃窗组':bands(X[m&(K=='glass_pane')]),'T01窗墙位置':bands(Y[m&(K=='glass_pane')]),'H01水面中心投影跨度':[float(np.ptp(j[f])) for j in [(X+Y)/2**.5,(X-Y)/2**.5]],'H01顶构面心局部范围':span((x>-16)&(x<89)&(y>-165)&(y<-60)&(z==-14)&(x-y>69)&(x+y>-122)),'C04面心Y按X左边界':b,'T06中心行':bands(x[(x>-78)&(x<-40)&(z==-29)&(y>61)&(y<62)]),'T06中心列':bands(y[(y>45)&(y<77)&(z==-29)&(x>-53)&(x<-52)])}
(e/'dimensions.json').write_text(json.dumps(dims,ensure_ascii=False,indent=2),'utf8')
print({k:v for k,v in dims.items() if k!='C04面心Y按X左边界'})
