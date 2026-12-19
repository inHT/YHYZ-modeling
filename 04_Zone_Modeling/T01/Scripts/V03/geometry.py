"""修订 T01 的门数、立管及廊墙。保留西梯各层主体和已装配的门套、门扇及五金。"""
from pathlib import Path
import json,sys,copy
import numpy as np
from shapely import union_all,box
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V03'
sys.path.insert(0,str(p.parents[1]/'03_Main_Structure/Scripts'))
import structure as g
from structure import B,wall,prism,rect
g.region('T01')
prev=json.loads((p/'Evidence/V02/parts5.json').read_text('utf8'))
def full(row):return '_'.join((row[0],row[1],row[3]))
lookup={full(k):k for k in prev['parts']}
remove=set();groups={};reused=[];pipes=[]
L=-46.83;U=-45.03;V=-44.85;R=-43.05
west=-47.03;east=-42.85;edge=-40.88;front=-16.05;back=-15.75
for i,z in enumerate([.45,4.35,8.25,12.15,16.05],1):
 f=f'F{i:02d}';tag=f'T01_{f}_'
 g.level(i,z)
 h=z+3.67
 for key in ['梯口立管','梯口抱箍','管卡支架','支架连接','梯口门垛','梯口过梁墙']:
    assert tag+key in lookup
    remove.add(tag+key)
    if key not in ('梯口门垛','梯口过梁墙'):pipes.append(tag+key)
 # 直接将原门扇、框和每一件五金平移，原件的几何和链接关系不变。
 for name,row in lookup.items():
    if not name.startswith((tag+'上行门',tag+'下行门')):continue
    left=name.startswith(tag+'上行门')
    if i>1 and left!=(i!=5):
        remove.add(name);continue
    dx=0 if i==1 else (.99 if left else -.99)
    title=row[3] if i==1 else row[3].replace('上行门','居中门').replace('下行门','居中门')
    moved=copy.deepcopy(row);moved[3]=title
    for sol in moved[5]:sol[0]=(np.array(sol[0])+np.array([dx,-.40,0])).round(6).tolist()
    groups[name]=[full(moved),dx,-.40]
    reused.append(moved)
 # 廊面统一到教室外墙面。东端延伸至教室起点，隐藏其后的空腔，保留北端结构柱。
 spans=[(L,U),(V,R)] if i==1 else [(-45.84,-44.04)]
 holes=[((a+b)*.5,b-a,0,2.36) for a,b in spans]
 wall('梯厅廊墙',west,edge,front,.30,z,h,holes)
 for a,b in [(west,L),(R,east)]:
    B('侧墙接长',a,b,back,-15.43,z,h)
 # 保留侧墙内侧的墙裙与压条，沿新门垛内侧折回，端面与门套洞口齐平。
 for side,d in [(L,1),(R,-1)]:
    for key,t,u,v,col in [('内墙裙接长',.013,0,1.02,'裙'),('压边接长',.018,1.02,1.041,'棕')]:
        a,b=sorted((side,side+t*d))
        B(key,a,b,back,-15.43,z+u,z+v,col)
        if i>1:
            r,s=sorted((side+t*d, -45.84 if d>0 else -44.04))
            B(key,r,s,back,back+t,z+u,z+v,col)
 # 廊侧踢脚与教室原踢脚等高同面，门洞之间按实断开。
 base=rect(west,edge,z,z+.15)-union_all([rect(a,b,z-.01,z+.16) for a,b in spans])
 prism('梯厅踢脚',base,front-.025,front,'基','Y')
new=[[*k,val] for k,val in g.C.items()]
delta={'parts':new,'remove':sorted(remove),'move':groups,'pipes':sorted(pipes)}
keep=[row for row in prev['parts'] if full(row) not in remove and full(row) not in groups]
items=keep+new+reused
assert len({full(q) for q in items})==len(items)
for name,d in [('delta',delta),('parts6',{'parts':items,'remove':prev['remove']})]:
 (e/(name+'.json')).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),'utf8')
print('移除',len(remove),'含管件',len(pipes),'沿用平移',len(groups),'新增',len(new),'本区',2083-len(remove)+len(new))
