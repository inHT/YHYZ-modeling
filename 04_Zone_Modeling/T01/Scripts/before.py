"""读取真实根工程，核对参照、T06 图层和 T01 对象；保存所有区外指纹。"""
import bpy,json,sys
from pathlib import Path
p=Path(__file__).resolve().parents[1];e=p/'Evidence';root=p.parents[1]
sys.path.insert(0,str(root/'03_Main_Structure/Scripts'))
from check_source import source,sha
src=root/'真实校园建筑项目.blend'
assert sha(src)==sha(p/'Backup/T06_真实校园建筑项目.blend')=='53d4c11310f0aae020ead44926c3c39502683c88db2f106907b07942148376b3'
bpy.ops.wm.open_mainfile(filepath=str(src),use_scripts=False)
s=bpy.context.scene
data=source()
print(data)
print([(l.name,len(l.objects)) for l in s.view_layers])
from mathutils import Vector
obs=[o for o in s.objects if o.type=='MESH' and o.get('区域')=='T01']
out=[]
for o in obs:
 v=list(zip(*[o.matrix_world@Vector(a) for a in o.bound_box]))
 row=[o.name,o.data.name,o.data.users,len(o.data.polygons),o.users_collection[0].name,*(round(f(d),4) for d in v for f in (min,max))]
 out.append(row)
 if o['层位'] in ('F01','RF'):print(row)
print(len(out),len(set(o.data.name for o in obs)))
data['objects01']=out
(e/'before.json').write_text(json.dumps(data,ensure_ascii=False,indent=1),'utf8')
