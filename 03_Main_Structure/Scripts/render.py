"""独立打开工程，按已存相机渲染工作台与同机位原参照。"""
from pathlib import Path
import bpy,sys,json,time
p=Path(__file__).resolve().parents[1]
tag,frac,*ids=sys.argv[sys.argv.index('--')+1:]
file=p/(tag+'.blend') if tag!='root' else p.parent/'真实校园建筑项目.blend'
bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
s=bpy.context.scene
dest=p/('Preview' if int(frac)==100 else 'Evidence')
ref=bpy.data.collections['00_REFERENCE · 原始参照']
for i in ids:
    cm=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(i[-2:]+'_') and o.name[2]=='_')
    s.camera=cm;s.render.resolution_x=cm['宽'];s.render.resolution_y=cm['高'];s.render.resolution_percentage=int(frac)
    kind='初检_' if int(frac)!=100 else ''
    if i.startswith('r'):
        for g in s.collection.children:g.hide_render=g!=ref
        s.display.shading.color_type='VERTEX'
        kind+='参照_'
    else:
        for g in s.collection.children:g.hide_render=g==ref
        s.display.shading.color_type='OBJECT'
    s.display.shading.show_object_outline=i in ['23','24','25','26']
    s.display.shading.object_outline_color=(.055,.105,.14)
    s.render.filepath=str(dest/(kind+cm.name+'.png'))
    bpy.ops.render.render(write_still=True)
