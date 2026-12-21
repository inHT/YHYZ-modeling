"""在最近的落盘节点快速重跑 T07 全院测线。"""
import bpy,sys,json
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
file=p/('Backup/'+sys.argv[-1]+'.blend')
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get();data={}
exec((p/'Scripts/raytest.py').read_text('utf-8-sig'))
(e/'rays.json').write_text(json.dumps(data,ensure_ascii=False),'utf8')
