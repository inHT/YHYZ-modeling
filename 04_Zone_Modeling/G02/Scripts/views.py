"""默认公共轴与独立面。"""
def transform(q):return q
prefix='ZG2_'
def cam(i,n,pos,aim,lens,wh=(2048,1280),isol=False,ortho=False,shift=0,cut=.055,span=0):
 name=prefix+'%02d_'%i+n
 o=next((v for v in cams.objects if v.name.startswith(prefix+'%02d_'%i)),None)
 if o is None:
    data=bpy.data.cameras.new(name);o=bpy.data.objects.new(name,data);cams.objects.link(o)
 else:
    data=o.data;data.name=o.name=name
 pos,aim=transform(pos),transform(aim);o.location=pos;d=Vector(pos)-Vector(aim)
 o.rotation_euler=d.to_track_quat('Z','Y').to_euler() if d.normalized().z<.99999 else (0,0,0)
 if ortho:data.type='ORTHO';data.ortho_scale=lens
 else:data.lens=lens
 data.clip_start=cut;data.clip_end=800;data.display_size=.4;data.shift_y=shift
 o['宽'],o['高']=wh;o['隔离']=isol
 o["镜组"]=span
 return o







cam(1,'前庭望教学门厅',(-121.8,43.7,35),(-79,43.6,2),17.8,(3200,1670))
cam(2,'沿中轴东望',(-109.2,44.53,1.68),(-60,44.53,2.48),28,(2780,1480),shift=.035)
cam(3,'回望立春图书馆',(-61.44,44.53,1.72),(-116,44.53,3.65),24,(2780,1480),shift=.036)
cam(4,'斜入校园',(-111.61,-23.69,1.69),(-92.51,-4.36,2.04),27,shift=.034)
cam(5,'星带与门架',(-100.1,-2.42,1.71),(-95.265,-7.665,1.87),20.5,(2570,1380),shift=.021)
cam(6,'南亭正面',(-94.52,23.12,1.66),(-94.53,11.9,1.82),29)
cam(7,'柱间望西',(-89.73,29.81,1.65),(-108,32.45,2.46),24)
cam(8,'北园小径',(-79.7,81.82,1.66),(-99.5,91,2.36),23)
cam(9,'坐凳与坡口',(-74,30.24,1.58),(-69,36.7,1.43),25)
cam(10,'教学拱回望',(-56.79,44.53,2.09),(-111,44.53,3.8),19,(2620,1370))
cam(11,'西面',(-210,33,4.4),(-88,33,4.4),133,(2800,840),True,True)
cam(12,'东面',(43,33,4.4),(-88,33,4.4),133,(2800,840),True,True)
cam(13,'南面',(-88,-130,4.4),(-88,33,4.4),72,(2160,960),True,True)
cam(14,'北面',(-88,193,4.4),(-88,33,4.4),72,(2160,960),True,True)
cam(15,'前庭平面',(-88,33,126),(-88,33,0),134,(2950,1580),True,True).rotation_euler.z=1.57079633
cam(16,'前庭轴测',(-199,-18,104),(-87,33,2),146,(2870,1860),True,True)
cam(17,'入口平面',(-95,-9,75),(-95,-9,0),52,(2260,1790),True,True)
cam(18,'两拱与门架',(-122,-79,90),(-87,33,3),27,(3120,2040))
cam(19,'南园与图书馆',(-57,2,21),(-98,26,5),24,(2660,1540))
cam(20,'门内看展墙',(-90.415,-6.47,1.62),(-85.12,-11.46,1.64),21)
cam(21,'北亭梁架',(-88.3,71.64,1.54),(-94.8,77.2,2.11),24)
cam(22,'门内铺装交接',(-109,-20,1.73),(-114.18,-24.7,.43),24)
cam(23,'教学坡口',(-70.94,38.67,1.66),(-63.45,35.74,1.26),24)
cam(24,'图书馆大阶',(-100.85,41.3,1.68),(-113,46.5,2.64),21)
cam(25,'柱身题刻',(-96.77,29.28,1.46),(-98.915,31.025,1.949),27,(1640,2200))
cam(26,'树座近景',(-90.72,32.54,1.37),(-94.36,35.49,.89),26)
cam(27,'排水沟与石缝',(-106.94,48.5,1.2),(-109.22,50.04,.01),34)
cam(28,'斜轴转向',(-117,-37.4,25),(-88,19.8,0),25,(2600,1600))
cam(29,'北侧离场',(-88,94,1.68),(-89,67,2.79),25)
cam(30,'侧亭剖面',(-94.535,-2,2.115),(-94.535,14,2.115),11,(2200,1250),True,True,cut=14.03)
cam(31,'两侧种植岛',(-73,61,17),(-96,79,0),21)
cam(32,'树座平切',(-87.4,35.47,30),(-87.4,35.47,0),65,(2620,1180),False,True,cut=28.60)
cam(33,'步行带',(-84.7,11,1.68),(-89.12,65,2),24)
cam(34,'树阵侧影',(-107.4,26.64,1.5),(-73,28.62,2.97),27)
cam(35,'斜看门厅',(-95.38,40.01,1.63),(-58,44.58,3.8),27,(2500,1330))
cam(36,'晚间东望',(-108.2,44.53,1.7),(-60,44.53,2.45),30,(2680,1420),shift=.04)
s.camera=next(o for o in cams.objects if o.name.startswith(prefix+'01_'))
s.render.resolution_x,s.render.resolution_y=s.camera['宽'],s.camera['高']
for screen in bpy.data.screens:
 for area in screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active;v.camera=s.camera;v.region_3d.view_location=(-87,33,3);v.region_3d.view_distance=142;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=1
bpy.context.view_layer.update()
