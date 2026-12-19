"""重开指定文件，反查整幅图中出现像素波动的远景位置，再单独复渲 C04。"""
import bpy,sys,json,hashlib,collections
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parents[1];e=p/'Evidence'
tag=sys.argv[-1]
f={'fixed':p/'Backup/05_栏座修订.blend','candidate':p/'Project_Building_Zone_C04_v01.blend','root':p.parents[1]/'真实校园建筑项目.blend'}[tag]
bpy.ops.wm.open_mainfile(filepath=str(f),use_scripts=False)
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get();camera=s.camera
assert camera.name.startswith('ZC4_08_')
w=s.render.resolution_x;h=s.render.resolution_y
tr,br,bl,tl=camera.data.view_frame(scene=s)
def probe(x,y):
 v=tl+(tr-tl)*((x+.5)/w)+(bl-tl)*((y+.5)/h)
 start=camera.matrix_world.translation.copy()
 ok,pos,_,_,obj,_=s.ray_cast(dg,start,(camera.matrix_world@v-start).normalized(),distance=600)
 return obj.name if ok else '天空'
records=[(x,y,probe(x,y)) for x,y in json.loads((e/'pixelset.json').read_text('utf8'))]
print(collections.Counter(item[2] for item in records).most_common(8))
assert not any(item[2].startswith("C04") for item in records)
for o in s.objects:
 if o.type=='MESH' and o.get('区域')!='C04':o.hide_render=True
s.render.filepath=str(e/(tag+'_only.png'))
bpy.ops.render.render(write_still=True)
(e/(tag+'_pixels.json')).write_text(json.dumps(dict(取点=records,源文件=hashlib.sha256(f.read_bytes()).hexdigest()),ensure_ascii=False),'utf8')
