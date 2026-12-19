from pathlib import Path
import bpy,sys
sys.path.insert(0,str(Path(__file__).parent))
from survey_scene import blend,base,make_cam
bpy.ops.wm.open_mainfile(filepath=str(blend),load_ui=False,use_scripts=False)
s=bpy.context.scene
for name,x,y,level,span in [('低厅',-213,61,-31,90),('泳池',36,-112,-35,120),('餐厅',-61,243,-31,98),('中厅',-56,61,-31,76)]:
    s.camera=make_cam(s,s.collection,(name,(x,y,level),(0,0,1),span,1200,1200))
    s.camera.data.clip_start=1000
    s.render.resolution_x=s.render.resolution_y=1200
    s.render.filepath=str(base/f'Work/切面_{name}.png')
    bpy.ops.render.render(write_still=True)
