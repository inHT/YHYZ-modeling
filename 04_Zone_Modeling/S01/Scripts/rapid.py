"""实际核验前装配候选，测线独立复跑。"""
import bpy,json,sys
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1]
Z,name,tag=sys.argv[sys.argv.index('--')+1:]
folder=p.parent/Z;e=folder/'Evidence'
bpy.ops.wm.open_mainfile(filepath=str(folder/(name+'.blend')),use_scripts=False)
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get();data={}
exec((p/'Scripts/raytest.py').read_text('utf-8-sig'))
(e/(tag+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=1),'utf8')
