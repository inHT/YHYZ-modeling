import bpy,sys,json
from pathlib import Path
p=Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(p.parents[1]/'真实校园建筑项目.blend'),use_scripts=False)
from mathutils import Vector
s=bpy.context.scene
print(bpy.app.version, s.name,s.render.engine,len(s.objects),list(bpy.data.collections.keys())[:60])
for o in s.objects:
    if o.name.startswith('T06_') and o.type=='MESH':
        co=list(zip(*[o.matrix_world@Vector(v) for v in o.bound_box]))
        print(o.name,o.data.users,len(o.data.polygons),o.users_collection[0].name,*(round(f(d),3) for d in co for f in (min,max)))
print(dict(s.objects['T06_EN_横额'].items()))
print('原参照',[(o.name,len(o.instance_collection.all_objects)) for o in s.objects if o.instance_collection])
print('相机',s.camera.name,s.render.resolution_x,s.render.resolution_y)
