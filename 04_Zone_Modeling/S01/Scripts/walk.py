"""在最终独立版上复测楼道通行宽度内的不同轨迹、台阶和栏杆下槛。"""
import bpy,json,sys,math,hashlib
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[1];w=p.parent
f=w/'S03/Project_Building_Zone_S03_v01.blend'
doc=json.loads((w/'S03/Evidence/verified.json').read_text('utf8'))
sig=hashlib.file_digest(f.open('rb'),'sha256').hexdigest()
assert sig==doc['sha']
bpy.ops.wm.open_mainfile(filepath=str(f),use_scripts=False)
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
merged=set()
for Z in ['S01','S02','S03']:
 e=w/Z/'Evidence'
 items={o.name for o in s.view_layers[Z+' · 单区检查'].objects if o.type=='MESH'}
 assert not items & merged and items=={o.name for o in s.objects if o.type=='MESH' and o.get('区域')==Z}
 merged.update(items)
 start=(p/'Scripts/raytest.py').read_text('utf-8-sig').split("for i,z in enumerate(T[:-1],1):")[0]
 exec(start,globals())
 def grid(a,b,span=.11):
    return np.linspace(a,b,math.ceil((b-a)/span)+1)
 def sample(n,x,y,z,goal=None):
    goal=goal or Z+'_'
    local(n+'落脚',x,y,z+.45,D,.53,goal,.45)
    local(n+'净空',x,y,z+.012,U,2.188)
 for z in T[:-1]:
    for y in [1.28,1.82,2.31,2.86,3.23]:
        for x in grid(-1.58,W-.015):sample('走廊',x,y,z)
        for x in grid(W+.055,W+1.37):sample('折廊',x,y,z,'S04_')
    for x0 in plan['梯']:
        for dx in [-.45,0,.45]:
            for y in grid(2.75,9.22):sample('梯门',x0+1.89+dx,y,z)
            for y in grid(9.22,10.57):
                for s0 in [-1,1]:
                    t=max(0,min(1,(y-9.22)/1.14))
                    sample('转入',x0+1.89+dx+s0*.99*t,y,z)
        if z==T[-2]:continue
        for y in grid(14.24,16.34,.16):
            for x in grid(x0+.185,x0+3.595,.16):sample('折返',x,y,z+1.95)
        for j in range(12):
            for edge0 in [.074,.153,.265]:
                for dx in [-.63,-.35,0,.35,.63]:
                    sample('向北上行',x0+.90+dx,10.60+.30*j+edge0,z+.15*(j+1))
                    sample('向南返回',x0+2.88+dx,14.20-.30*j-edge0,z+1.95+.15*(j+1))
    for a in [6.795,12.17]:
        for dx in [-.34,.34]:
            for y in grid(2.71,5.30):sample('小间入口',a+dx,y,z)
        for x1 in [a-1.92,a+1.92]:
            for y in grid(4.51,7.53):sample('小间绕行',x1,y,z)
 for j,a,b0,c,z,axis in plan['栏']:
    for v in grid(a+.018,b0-.018,.084):
        x,y=(v,c) if axis=='X' else (c,v)
        local('上栏',x,y,z+1.62,D,.41,'扶手',.32)
        if axis=='X' and -.038<x<0:
            local('栏端抹面',x,y+.24,z+.47,(0,-1,0),.33,'北端抹面',.13)
            local('栏端内侧挡板',x,y-.24,z+.47,(0,1,0),.33,'下槛',.16)
        else:
            local('挡板',x+.24*(axis=='Y'),y+.24*(axis=='X'),z+.47,(-1,0,0) if axis=='Y' else (0,-1,0),.33,'下槛',.16)
 for j,tag,x,y,z,side,kind in plan['门']:
    if kind!='Y':continue
    for a in [-.387,0,.387]:
        for sg in [-1,1]:
            for step in [.48,.85,1.09]:sample('门前后',x+a,y+sg*step,z)
        local('门扇顶',x+a,y-.08*side,z+2.05,U,.23,'门扇',.128)
        local('上门套',x+a,y-.19*side,z+2.05,U,.23,'门套',.13)
 if Z=='S02':
    for x in grid(19.4,21.96):
        for y in grid(-11.63,-10.33):sample('退门',x,y,.45)
 if (e/'walk.json').exists() and not (e/'walk_初测.json').exists() and json.loads((e/'walk.json').read_text('utf8'))['异常']:
    (e/'walk_初测.json').write_bytes((e/'walk.json').read_bytes())
 result=dict(sha=sig,检测数=len(records),统计=dict(collections.Counter(i[0] for i in records)),异常=errors)
 (e/'walk.json').write_text(json.dumps(result,ensure_ascii=False,indent=1),'utf8')
 print(Z,len(records),len(errors),errors[:2],flush=True)
assert merged=={o.name for o in s.view_layers['南三翼 · 合看'].objects if o.type=='MESH'}
for z0 in ['S01','S02','S03']:
 assert not json.loads((w/z0/'Evidence/walk.json').read_text('utf8'))['异常']
