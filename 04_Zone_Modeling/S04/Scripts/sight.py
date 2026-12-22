"""快速复核另存节点的可通行性，不写工程。"""
import sys,bpy,json
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
bpy.ops.wm.open_mainfile(filepath=str(p/'Backup'/(sys.argv[-1]+'.blend')),use_scripts=False)
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
Z="S04";data={};exec((p/'Scripts/raytest.py').read_text('utf-8-sig'))
(e/'sight.json').write_text(json.dumps(data,ensure_ascii=False),'utf8')
