"""从根工程最后复读，检查链各段、集合、相机和文件清单。"""
import sys,bpy,hashlib,json,collections,re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from base import *
from urllib.parse import unquote
def links(md,txt=None):
 if txt is None:txt=read(md)
 for value in re.findall(r'\]\(([^)]+)\)',txt):
    val=unquote(value.split('"')[0].strip())
    if not val.startswith(('https://','http://','#')):assert (md.parent/val).exists(),val
path=src
assert sha(path)==sha(cp('S03'))==rd(w/'S03/Evidence/checkreg.json')['sha']
bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
scene=bpy.context.scene
v=rd(w/'S03/Evidence/verified.json')
assert scene.camera.name==v['cam'] and len(scene.objects)==v['objects']
layers={l.name:sum(o.type=='MESH' for o in l.objects) for l in scene.view_layers}
assert layers==v['图层']
result=dict(版本=bpy.app.version_string,文件=path.name,sha=sha(path),对象=len(scene.objects),默认相机=scene.camera.name,视图层=layers,分区={})
for z in zones:
 folder=w/z;ev=folder/'Evidence'
 st=rd(ev/'checks.json');ver=rd(ev/'verified.json')
 assert ver['sha']==sha(cp(z))==st['SHA256']==sha(folder/'Backup'/(st['节点']+'.blend'))
 assert ver['sha'] in read(r/'Archive_Index.md')
 links(folder/(z+'_Progress_Report.md'))
 for name,px,py,digest in st['预览']:assert sha(folder/'Preview'/name)==digest
 groups=sorted(c.name for c in bpy.data.collections if c.name.startswith(z+' · '))
 cams=[ob for ob in scene.objects if ob.name.startswith('ZS'+z[-1]+'_')]
 assert len(cams)==len(st['预览'])
 edits=[]
 if z!='S03':
    prior=rd(ev/'verified_初版.json')['本区指纹']
    edits=[k for k,h in ver['本区指纹'].items() if prior[k]!=h]
    assert all(k.startswith(('ZS'+z[-1]+'_24_','ZS'+z[-1]+'_03_')) for k in edits),edits[:5]
 assert z+' · ID · 可换字牌' in groups
 result['分区'][z]=dict(集合=groups,机位数量=len(cams),机位变更=edits,网格数=layers[z+' · 单区检查'],sha=ver['sha'])
links(r/'Project_Status.md',read(r/'Project_Status.md').split('## 上一交接')[0])
assert result['sha'] in read(r/'Project_Status.md')
assert sum(t['网格数'] for t in result['分区'].values())==layers['南三翼 · 合看']
dump(w/'S03/Evidence/root.json',result)
print('根工程重开完成',result['sha'],len(scene.objects),scene.camera.name,layers['南三翼 · 合看'])
