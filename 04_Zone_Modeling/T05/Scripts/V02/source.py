"""从用户审阅版直接核对对象、顶盖、相邻坡面及所有梯口。全程只读。"""
import bpy,sys,numpy as np,hashlib,json
from pathlib import Path
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V02'
v1=p/'Backup/V02/Project_Building_Zone_T05_v01.blend'
sha=hashlib.sha256(v1.read_bytes()).hexdigest()
assert sha=='0b55fe061f8ee5cd9de86327e6ab2d3fdb2a327745a4e809052b47c750169183'
bpy.ops.wm.open_mainfile(filepath=str(v1),use_scripts=False)
s=bpy.context.scene
t=(p/'Scripts/verify.py').read_text('utf8')
exec(t[t.index('def signature('):t.index('other={')])
obj={o.name:signature(o) for o in s.objects if o.name.startswith('T05_')}
assert len(obj)==4753
print(bpy.app.version_string,'初版',len(s.objects),len(obj))
for o in s.objects:
 if o.name.startswith(('T01_RF_单坡屋面','T02_RF_长翼坡屋面','T03_RF_长翼坡屋面','T04_RF_长翼坡屋面','T05_RF_纵廊坡屋面')):
    print(o.name,sorted(set(tuple(round(k,4) for k in o.matrix_world@v.co) for v in o.data.vertices if (o.matrix_world@v.co).x>13.1)))
print('门框',len([n for n in obj if '东梯' in n and n.endswith('门框')]),'入口墙',len([n for n in obj if '东梯' in n and n.endswith('廊墙')]))
(e/'source.json').write_text(json.dumps(dict(sha=sha,obj=obj),ensure_ascii=False,indent=1),'utf8')
