from pathlib import Path
import sys,bpy,numpy as np,json
sys.path.insert(0,str(Path(__file__).parent))
from survey_scene import base,src,blend
bpy.ops.wm.open_mainfile(filepath=str(blend),load_ui=False,use_scripts=False)
s=bpy.context.scene
assert s.camera.name=='01_等轴测'
obs=bpy.data.collections['Linker Renderable Bake'].objects
a=json.loads((src/'1_scene.json').read_text('utf8'))['rows']
for r in a:
    if r['name'].startswith('linker_bake'):
        o=obs[r['name']]
        assert len(o.data.polygons)==r['f'] and len(o.data.vertices)==r['v'] and len(o.data.uv_layers)==r['uv']
        assert np.allclose(np.array(o.matrix_world),r['matrix'])
        assert o.data.color_attributes.active_color.name=='调查识别色'
result=dict(cameras=[(o.name,o['宽'],o['高']) for o in s.objects if o.type=='CAMERA' and '宽' in o],meshes=len(obs),faces=sum(len(o.data.polygons) for o in obs),materials=len(bpy.data.materials),missing=[im.name for im in bpy.data.images if im.source=='FILE' and not im.packed_file and not Path(bpy.path.abspath(im.filepath)).is_file()],libraries=list(bpy.data.libraries.keys()),scene=s.name,default=s.camera.name)
assert len(result['cameras'])==13 and result['meshes']==133 and result['faces']==5039828 and not result['libraries'] and not result['missing']
s.render.filepath=str(base/'Work/复核.png')
bpy.ops.render.render(write_still=True)
print(result)
(src/'reopen.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),'utf8')
