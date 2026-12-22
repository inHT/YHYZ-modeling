"""在开工版和最终主工程逐层核对网格清单，在主工程测连续步行线。"""
import bpy,sys,numpy as np,json,hashlib,math
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
def layers(path):
    bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
    return {l.name:{o.name for o in l.objects if o.type=='MESH'} for l in bpy.context.scene.view_layers}
prior=layers(p/'Backup/G02_v01.blend')
file=p.parents[1]/'真实校园建筑项目.blend'
now=layers(file)
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
zone=now['S04 · 单区检查']
outside={n for n in prior['ViewLayer'] if not n.startswith('S04_')}
assert len(prior['ViewLayer']-outside)==15
assert not zone&outside and now['ViewLayer']==zone|outside
assert set(now)-set(prior)=={'S04 · 单区检查'}
assert not [key for key in prior if key!='ViewLayer' and now[key]!=prior[key]]
checks={'SHA256':hashlib.sha256(file.read_bytes()).hexdigest(),'视图层':{k:[len(v),len(now[k])] for k,v in prior.items()},'本区':len(zone)}
assert checks['SHA256']==json.loads((e/'verified.json').read_text('utf8'))['sha']

# 各层顺廊密测，特别补足折梁上、下变标高与转角的两侧。
text=(p/'Scripts/raytest.py').read_text('utf-8-sig')
exec(text[:text.index('def leg(')])
for i,z in enumerate(T[:-1],1):
 for off in np.linspace(-1.77,1.77,9):
    for y in np.linspace(-21.239,-61.964,329):
        if i==1:h=up(y-Y)
        elif i==2:h=high(y-Y)
        else:h=z
        check('直廊脚下',X+off,y,h+.096,D,.112,'S04_',.096,.004)
        check('直廊净高',X+off,y,h+.011,U,2.389)
    for t in np.linspace(.03,123.54,510):
        px,py=along(t,off)
        check('折廊脚下',px,py,z+.076,D,.10,'S04_',.076,.004)
        check('折廊净高',px,py,z+.011,U,2.389)
# 在路面、中线、车道边线处分别核对桥底与地面之间的高差，包括灯下。
gaps=[];plain=[]
for x in np.linspace(-43.785,-37.975,49):
 for t in [*np.arange(-3.42,3.43,.0601),0,2.95,3.19,-2.95,-3.19]:
    v=check('桥下上探',x,Y+t,1.65,U,3.42,'S04_')
    u=check('桥下下探',x,Y+t,1.65,D,1.74,'S04_')
    if None not in (u,v):
        gaps.append(v+u)
        if '薄面' in records[-1][5]:plain.append(v+u)
assert abs(min(gaps)-4.586)<.0001 and abs(min(plain)-4.588)<.0001,(min(gaps),min(plain))
checks.update(扣线最低净高=round(min(gaps),4),扣路面最低净高=round(min(plain),4),车口对测点数=len(gaps))
checks.update(条数=len(records),分组=dict(collections.Counter(it[0] for it in records)),异常=errors)
print('步行线',len(records),'异常',len(errors),errors[:2],flush=True)
(e/'walk.json').write_text(json.dumps(checks,ensure_ascii=False,indent=1),'utf8')
if not errors:
    import csv
    with (e/'walk.csv').open('w',encoding='utf-8-sig',newline='') as f:
        c=csv.writer(f);c.writerow(['路段','X','Y','Z','方向','实际对象','距离','目标','距离目标']);c.writerows(records)
assert not errors
