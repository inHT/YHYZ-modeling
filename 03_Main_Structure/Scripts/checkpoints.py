"""逐一打开过程文件，确认可回退且没有重复源实例。不改动磁盘工程。"""
import bpy,sys,json
from pathlib import Path
p=Path(__file__).resolve().parents[1]
records={}
for f in [p/'Working.blend',*(p/'Backup/Checkpoints').glob('*.blend')]:
    bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    ref=bpy.data.collections['Linker Renderable Bake']
    assert len(ref.objects)==133 and len([o for o in s.objects if o.instance_collection==ref])==1
    records[f.stem]=[len(s.objects),len([o for o in s.objects if o.get('版本')=='03.1']),s.camera.name]
print(records)
(p/'Evidence/checkpoints.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),'utf8')
