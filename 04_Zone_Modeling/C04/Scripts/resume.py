"""检查上次保存和本区清单，避免重复装配。"""
import bpy,hashlib,json
from pathlib import Path
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
path=p/'Backup/02_桥面与边沟.blend'
assert hashlib.sha256(path.read_bytes()).hexdigest()=='ef5a6db45286c13208c778830fb45194e825180c70e8cbf1a2f239aea0a68153'
bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
s=bpy.context.scene
d=json.loads((e/'parts.json').read_text('utf8'))
wanted=(set(json.loads((e/'before.json').read_text('utf8'))['old'])-set(d['remove']))|{q+'_'+f+'_'+n for q,f,z,n,c,ss in d['parts']}
got={o.name for o in s.view_layers['C04 · 单区检查'].objects if o.type=='MESH'}
assert got==wanted and len(got)==274
print('已恢复',s.name,len(got),'工程物体',len(s.objects))
