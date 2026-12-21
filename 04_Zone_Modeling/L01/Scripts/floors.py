"""同尺度水平剖切，仅读取根工程。用临时相机近平面裁剪，不改动原文件。"""
from pathlib import Path
import sys,bpy,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from base import *
assert sha(src)==sha(cp2)==rd(e2/'verified.json')['sha']
bpy.ops.wm.open_mainfile(filepath=str(src),use_scripts=False)
s=bpy.context.scene
for o in s.objects:
 if o.type=='MESH':o.hide_render=o.get('区域') not in ('L01','L02')
cam=bpy.data.cameras.new('剖切');ob=bpy.data.objects.new('剖切',cam);s.collection.objects.link(ob)
s.camera=ob;cam.type='ORTHO';cam.ortho_scale=101;cam.clip_end=200
ob.location=(-143.75,44.90,73);ob.rotation_euler=(0,0,math.pi/2)
s.render.engine='BLENDER_WORKBENCH';s.render.resolution_x=3636;s.render.resolution_y=2592;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.film_transparent=False
sh=s.display.shading;sh.color_type='OBJECT';sh.show_object_outline=True;sh.object_outline_color=(.15,.16,.18);sh.show_cavity=True;sh.cavity_type='WORLD';sh.show_shadows=False
for name,h0 in [('首层',2.89),('夹层',8.61)]:
 cam.clip_start=73-h0
 s.render.filepath=str(e2/(name+'水平剖切.png'));bpy.ops.render.render(write_still=True)
