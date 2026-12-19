"""T06 相机。向西为正面，站在广场朝东看，左北右南。"""
def cam(i,n,pos,aim,lens,wh=(2048,1280),isol=False,ortho=False,shift=0,cut=.06):
 name='Z06_%02d_'%i+n
 data=bpy.data.cameras.new(name);o=bpy.data.objects.new(name,data);cams.objects.link(o)
 o.location=pos;d=Vector(pos)-Vector(aim)
 o.rotation_euler=d.to_track_quat('Z','Y').to_euler() if d.normalized().z<.99999 else (0,0,0)
 if ortho:data.type='ORTHO';data.ortho_scale=lens
 else:data.lens=lens
 data.clip_start=cut;data.clip_end=800;data.display_size=.4;data.shift_y=shift
 o['宽'],o['高']=wh;o['隔离']=isol
 return o
s.camera=cam(1,'广场正望',(-93,44.53,1.69),(-53,44.53,1.69),32,(2200,1320),shift=.115)
cam(2,'拱下视线',(-66,43.98,1.76),(-53,44.58,1.76),19,shift=.092)
cam(3,'中庭仰望',(-41.35,42.5,1.81),(-37.72,45.15,11.35),15,(1800,1800))
cam(4,'首层环廊',(-46.85,45.65,2.04),(-37.5,44.6,2.04),19,shift=.051)
cam(5,'二层环廊',(-38.35,36.26,5.94),(-37.4,46.2,7.55),16,(2048,1500))
cam(6,'南段遮阳廊',(-78,-3.4,2.85),(-51.5,5.65,2.85),33,shift=.118)
cam(7,'中院回望',(-3,44.5,1.68),(-29.2,44.5,1.68),28,shift=.137)
cam(8,'四翼接口',(-144,12,71),(-28,44,6),140,(2400,1440),False,True)
cam(9,'西廊转角',(-31,10.95,8.4),(-45,14.3,6.2),27)
cam(10,'前框斜望',(-81,22,3.55),(-57,44.6,3.55),26,shift=.053)
for i,n,vec,w,wh in [(11,'西正面',(-1,0,0),110,(3300,570)),(12,'东背面',(1,0,0),110,(3300,570)),(13,'北左侧',(0,1,0),41,(1960,840)),(14,'南右侧',(0,-1,0),41,(1960,840)),(15,'屋顶',(0,0,1),112,(1360,3000)),(16,'分区等轴测',(-1,-.68,.81),114,(2500,1800)),(17,'东侧轴测',(1,.56,.65),114,(2500,1800))]:
 c=Vector((-47.81,44.165,6.48))
 if i==11 or i==12:c.x=-45
 cam(i,n,c+Vector(vec)*134,c,w,wh,True,True)
cam(18,'天窗节点',(-54,41.5,39),(-38,45,12.5),25,(2000,1560),False,True)
cam(19,'西梯拼接',(-48.72,36.05,40),(-48.72,36.05,0),15,(1800,1500),False,True,cut=33.85)
cam(20,'前厅剖切',(-46,5,6.5),(-46,44,6.5),45,(2140,880),True,True,cut=39.89)
cam(21,'侧坡转折',(-68,59.5,2.6),(-58,52,1.5),28)
cam(22,'上层出廊',(-49.27,3,6.02),(-49.27,18,6.02),21)
cam(23,'西廊与主楼',(-48.78,13.36,5.94),(-49.5,18.2,5.94),18)
cam(24,'东口台阶',(-22.6,41,1.52),(-31,45.4,1.66),19,shift=.06)
s.render.resolution_x=2200;s.render.resolution_y=1320
for screen in bpy.data.screens:
 for area in screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active;v.camera=s.camera;v.region_3d.view_location=(-45,44.53,5);v.region_3d.view_distance=52;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=6
bpy.context.view_layer.update()
