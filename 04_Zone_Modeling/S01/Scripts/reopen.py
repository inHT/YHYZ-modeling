"""实际核验前装配候选，测线独立复跑。"""
import bpy,json,sys
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1]
Z,name,tag=sys.argv[sys.argv.index('--')+1:]
folder=p.parent/Z;e=folder/'Evidence'
bpy.ops.wm.open_mainfile(filepath=str(folder/(name+'.blend')),use_scripts=False)
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get();data={}
import hashlib
def sha(f):return hashlib.file_digest(f.open('rb'),'sha256').hexdigest()
check=json.loads((e/'validated.json').read_text('utf8'))
assert sha(folder/(name+'.blend'))==check['sha']
assert check['objects']==len(s.objects) and check['cam']==s.camera.name
assert check['图层']=={layer.name:sum(o.type=='MESH' for o in layer.objects) for layer in s.view_layers}
exec((p/'Scripts/raytest.py').read_text('utf-8-sig'),dict(globals()))
assert not data['errors'] and data['rays']==check['rays']
check.update(data);check['候选']=check['file'];check['file']=name+'.blend'
check['重开验证']='与全检候选逐字节相同，独立版重新载入并复测视图层、相机、场景数及全部测线。'
(e/(tag+'.json')).write_text(json.dumps(check,ensure_ascii=False,indent=1),'utf8')
print(Z,check['file'],check['counts']['对象'],check['sha'])
