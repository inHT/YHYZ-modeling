"""修正东梯机位和主立面取景。只改本轮相机，不改变几何和临时色。"""
import bpy,sys
from pathlib import Path
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).resolve().parent))
from base import *
def fix(q):
 global s
 folder=w/q;ev=folder/'Evidence'
 old={'S01':'04_檐口与山墙','S02':'02_山墙收边复验','S03':'01_双梯转角与末端'}[q]
 tag={'S01':'05','S02':'03','S03':'02'}[q]+'_机位复核'
 file=folder/'Backup'/(old+'.blend')
 save=folder/'Backup'/(tag+'.blend')
 assert sha(file)==rd(ev/(old+'.json'))['sha']
 assert not save.exists()
 if cp(q).exists():
    assert sha(cp(q))==sha(file)
    for v in ['checks','verified']:backup(ev/(v+'.json'),ev/(v+'_初版.json'))
 bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False)
 scene=bpy.context.scene
 for z0 in zones[:zones.index(q)+1]:
    layout=rd(w/z0/'Evidence/layout.json')
    cams=bpy.data.collections[z0+' · 联检']
    ctx=dict(bpy=bpy,s=scene,cams=cams,Vector=Vector,plan=layout,Z=z0)
    view=read(sc/'views.py')
    code=view.split('cam(1,')[0]+'\n'+'\n'.join(ln for ln in view.splitlines() if ln.startswith(('cam(3,','cam(24,','if idx==2:cam(25','if idx==2:cam(26')))
    exec(code,ctx)
 bpy.context.view_layer.update()
 if q=='S03':
    # 将所有楼体的实际包围框投影到相机，给临街端和折廊转角留边。
    for n in (25,26):
        camera=next(o for o in scene.objects if o.name.startswith('ZS3_%02d_'%n))
        mat=camera.matrix_world.inverted()
        coords=[]
        for o in scene.objects:
            if o.type!='MESH' or (o.get('区域') not in zones and not(n==26 and o.get('区域')=='S04')):continue
            mv=mat@o.matrix_world
            for co in o.bound_box:
                a,b0,c=mv@Vector(co)
                coords.append((a/-c,b0/-c))
        (a,c),(b0,d)=map(lambda seq:(min(seq),max(seq)),zip(*coords))
        scale=.91/max(c-a,(d-b0)*camera['宽']/camera['高'])
        camera.data.lens=36*scale;camera.data.shift_x=scale*(a+c)*.5;camera.data.shift_y=scale*(b0+d)*.5
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(save),compress=True,relative_remap=False)
 prev=rd(ev/(old+'.json'));prev.update(sha=sha(save),相机修正来源=old)
 dump(ev/(tag+'.json'),prev)
 print(q,tag,prev['sha'],flush=True)
for q in sys.argv[sys.argv.index('--')+1:]:fix(q)
