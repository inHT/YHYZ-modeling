from pathlib import Path
import bpy,sys,json
sys.path.insert(0,str(Path(__file__).parent))
from survey_scene import base,src,load,blend,shots,render
bpy.ops.wm.open_mainfile(filepath=str(blend),load_ui=False,use_scripts=False)
s=bpy.context.scene
cam=bpy.data.objects['06_总平面']
cam.location.y=88
cam.data.ortho_scale=700
cam['宽']=2240
cam['高']=2800
shots[5]=('06_总平面',(-5,88,-28),(0,0,1),560,2240,2800)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True)
render({6})
s=bpy.context.scene
r=json.loads((src/'reopen.json').read_text('utf8'))
r['cameras']=[(o.name,o['宽'],o['高']) for o in s.objects if o.type=='CAMERA' and '宽' in o]
obs=bpy.data.collections['Linker Renderable Bake'].objects
assert len(obs)==133 and sum(len(o.data.polygons) for o in obs)==5039828
assert not bpy.data.libraries and s.camera.name=='06_总平面'
assert bpy.data.objects['13_教学入口'].data.clip_start==929
assert not [im.name for im in bpy.data.images if im.source=='FILE' and not im.packed_file and not Path(bpy.path.abspath(im.filepath)).is_file()]
print(r)
(src/'reopen.json').write_text(json.dumps(r,ensure_ascii=False,indent=2),'utf8')
