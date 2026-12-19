import sys, json,bpy, numpy as np
from pathlib import Path
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).parent))
from survey_scene import base,src,load,blend,make_cam,use_cam,setup,shots,render
# 调整教学入口单独镜头，裁去遮挡前景。构件保持原坐标
bpy.ops.wm.open_mainfile(filepath=str(blend),load_ui=False,use_scripts=False)
s=bpy.context.scene
c=bpy.data.objects['13_教学入口']
axis=Vector((-1,-.14,.31))
c.location=Vector((-35,61,-26))+axis.normalized()*1000
c.rotation_euler=axis.to_track_quat('Z','Y').to_euler()
c.data.clip_start=929
c['近裁剪说明']='略去图书馆和校门前景'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True)
render({13})
s=bpy.context.scene
obs=bpy.data.collections['Linker Renderable Bake'].objects
a=json.loads((src/'1_scene.json').read_text('utf8'))['rows']
for r in a:
    if r['name'].startswith('linker_bake'):
        o=obs[r['name']]
        assert len(o.data.polygons)==r['f'] and len(o.data.vertices)==r['v'] and len(o.data.uv_layers)==r['uv']
        assert np.allclose(np.array(o.matrix_world),r['matrix'])
        assert o.data.color_attributes.active_color.name=='调查识别色'
result=dict(cameras=[(o.name,o['宽'],o['高']) for o in s.objects if o.type=='CAMERA' and '宽' in o],meshes=len(obs),faces=sum(len(o.data.polygons) for o in obs),materials=len(bpy.data.materials),missing=[im.name for im in bpy.data.images if im.source=='FILE' and not im.packed_file and not Path(bpy.path.abspath(im.filepath)).is_file()],libraries=list(bpy.data.libraries.keys()),scene=s.name)
print(result,flush=True)
(src/'reopen.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),'utf8')
for i in [1,2,3]:
    s=load(i)
    setup(s)
    s.display.render_aa='5'
    s.display.shading.color_type='SINGLE'
    s.display.shading.single_color=(.72,.72,.69)
    for label,spec in [('plan',('对比顶视',(-5,60,-22),(0,0,1),530,1060,1260)),('detail',('对比近景',(-5,60,-26),(1,-.5,.67),310,1420,860))]:
        cam=make_cam(s,s.collection,spec)
        cam.rotation_euler=(0,0,0) if label=='plan' else cam.rotation_euler
        s.camera=cam
        s.render.resolution_x,s.render.resolution_y=spec[-2:]
        s.render.filepath=str(src/f'{i}_{label}.png')
        bpy.ops.render.render(write_still=True)
