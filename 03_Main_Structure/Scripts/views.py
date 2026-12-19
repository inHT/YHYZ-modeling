"""装配时设置相机。平行投影以实际网格视野自动适配。"""
from mathutils import Matrix
bpy.context.view_layer.update()
def getcorners(o):
    return [list(o.matrix_world@v.co) for v in o.data.vertices]
bounds=np.array([v for g in groups[:9] for o in g.all_objects for v in getcorners(o)])
def camera(n,axis,scale=None,target=None,wh=(2400,1800),pers=False,cut=0):
    cam=bpy.data.cameras.new(n)
    o=bpy.data.objects.new(n,cam);groups[9].objects.link(o)
    d=Vector(axis).normalized()
    o.rotation_euler=d.to_track_quat('Z','Y').to_euler() if d.z<.99999 else (0,0,0)
    rot=np.array(o.rotation_euler.to_matrix())
    if target is None:
        pts=bounds@rot
        center=rot@((pts.max(0)+pts.min(0))/2)
        spans=np.ptp(pts,axis=0)
        scale=max(spans[0]/wh[0],spans[1]/wh[1])*max(wh)*1.07
    else:center=target
    if pers:
        o.location=Vector(target)+Vector(axis);cam.lens=scale;cam.type='PERSP'
    else:
        o.location=Vector(center)+d*800;cam.type='ORTHO';cam.ortho_scale=scale
    cam.clip_start=cut or .1;cam.clip_end=1800;cam.display_size=.65
    o['宽']=wh[0];o['高']=wh[1]
    return o
s.camera=camera('01_整体等轴测',(-1,-1,1))
for n,vec in zip(['02_正面','03_背面','04_左侧','05_右侧'],[(-1,-1,0),(1,1,0),(-1,1,0),(1,-1,0)]):
    camera(n,vec,wh=(3600,540))
camera('06_正投影总平面',(0,0,1),wh=(2160,2700))
camera('07_反向鸟瞰',(1,.83,1.24))
camera('08_四翼三院',(-1,-.14,.96),185,(-5,44,7))
camera('09_三跨与折棚',(.52,-.65,1.35),191,(27,47,6))
camera('10_生活组团',(.54,-1,.96),253,(34,193,10))
camera('11_折廊与场馆',(-.5,-1,1.04),204,(-14,-104,6))
camera('12_前庭对景',(.25,-1,1.22),193,(-95,36,7))
camera('13_街角门架',(-1,-1,.36),89,(-115,-28,5),(2048,1280))
camera('14_教学门厅',(-37,0,-3.4),31,(-55,44.53,5.2),(2048,1280),True)
camera('15_图书馆缓拱',(51,0,-5.8),27,(-118,44.53,7.6),(2048,1280),True)
camera('16_中庭仰望',(-2.3,-3.6,-7.5),15,(-37.96,44.9,9.65),(1800,1800),True)
camera('17_桥下车道',(0,-20,-2),23,(31.025,46.72,3.7),(2048,1280),True)
camera('18_看台与桥孔',(.14,-.58,1.38),47,(31,46.72,5),(2048,1600))
camera('19_南翼车口',(22,0,-2.4),25,(-40.88,-35.77,4.1),(2048,1280),True)
camera('20_体育馆折顶',(.86,.28,.61),127,(28,-83,8),(2048,1536))
camera('21_公寓短翼',(.42,-1,.40),76,(105,199,11),(2048,1400))
camera('22_教学庭院',(-22,-1,-4),18,(5,6,6),(2048,1400),True)
camera('23_教学剖层',(0,0,1),172,(0,44.5,0),(2048,2048),False,794.0)
camera('24_池厅剖层',(0,0,1),101,(28.1,-83.58,0),(1800,1800),False,795.5)
camera('25_低厅剖层',(0,0,1),104,(-143,44,0),(1840,1840),False,796.0)
camera('26_生活区剖层',(0,0,1),242,(34,188,0),(2400,1720),False,797.5)
camera('27_屋面轴测',(-.72,-1,1.6),223,(-10,35,7))
