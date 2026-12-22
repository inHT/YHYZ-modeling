"""在开工版和最终主工程逐层核对网格清单，在主工程测连续步行线。"""
import bpy,sys,numpy as np,json,hashlib,math
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
def layers(path):
    bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
    return {l.name:{o.name for o in l.objects if o.type=='MESH'} for l in bpy.context.scene.view_layers}
prior=layers(p/'Backup/L02_v01.blend')
file=p.parents[1]/'真实校园建筑项目.blend'
now=layers(file)
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
zone=now['G02 · 单区检查']
assert not zone&prior['ViewLayer'] and now['ViewLayer']==zone|prior['ViewLayer']
assert not [key for key in prior if key!='ViewLayer' and now[key]!=prior[key]]
checks={'SHA256':hashlib.sha256(file.read_bytes()).hexdigest(),'视图层':{k:[len(v),len(now[k])] for k,v in prior.items()},'本区':len(zone)}
assert checks['SHA256']==json.loads((e/'verified.json').read_text('utf8'))['sha']
# 直接使用装配版全部场景的求值网格，步行检查从两支绕开星带，到达教学与图书馆台阶，再向北转。
text=(p/'Scripts/raytest.py').read_text('utf-8-sig')
exec(text[:text.index('M=44.53')])
def walk(n,points):
    for i,(a,b) in enumerate(zip(points,points[1:])):
        x,y=a;vx,vy=np.subtract(b,a);d=math.hypot(vx,vy);ux,uy=vx/d,vy/d
        for off in np.arange(-.85,.86,.17):
            for height in [.031,.37,1.1,1.68,2.12,2.32]:
                check(n+'净空',x-uy*off,y+ux*off,height,(ux,uy,0),d)
            for t in np.linspace(.006,d-.006,math.ceil(d/.36)+1):
                check(n+'路面',x-uy*off+t*ux,y+ux*off+t*uy,.031,D,.034,'G02_')
def loc(u,v):return -116.07+(u+v)/math.sqrt(2),-28.47+(v-u)/math.sqrt(2)
for u in [-2.46,2.46]:walk('绕行'+('左' if u<0 else '右'),[loc(u,7.5),loc(u,37.5),(-87.235,6),(-87.235,44.53)])
walk('抵教学门厅',[(-87.235,44.53),(-60.44,44.53)])
walk('抵东馆阶下',[(-87.235,44.53),(-109.94,44.53)])
walk('向北转廊',[(-87.235,44.53),(-87.235,72.888),(-111.46,72.888),(-111.46,94.66)])
checks.update(条数=len(records),分组=dict(collections.Counter(it[0] for it in records)),异常=errors)
print('步行线',len(records),'异常',len(errors),errors[:2],flush=True)
(e/'walk.json').write_text(json.dumps(checks,ensure_ascii=False,indent=1),'utf8')
if not errors:
    import csv
    with (e/'walk.csv').open('w',encoding='utf-8-sig',newline='') as f:
        c=csv.writer(f);c.writerow(['路段','X','Y','Z','方向','实际对象','距离','目标','距离目标']);c.writerows(records)
assert not errors
