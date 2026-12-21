"""T07 三院及九口定位、结构和目视校验。"""
def cam(i,n,pos,aim,lens,wh=(2048,1280),isol=False,ortho=False,shift=0,cut=.055,span=0):
 name='Z07_%02d_'%i+n
 o=next((v for v in cams.objects if v.name.startswith('Z07_%02d_'%i)),None)
 if o is None:
    data=bpy.data.cameras.new(name);o=bpy.data.objects.new(name,data);cams.objects.link(o)
 else:
    data=o.data;data.name=o.name=name
 o.location=pos;d=Vector(pos)-Vector(aim)
 o.rotation_euler=d.to_track_quat('Z','Y').to_euler() if d.normalized().z<.99999 else (0,0,0)
 if ortho:data.type='ORTHO';data.ortho_scale=lens
 else:data.lens=lens
 data.clip_start=cut;data.clip_end=800;data.display_size=.4;data.shift_y=shift
 o['宽'],o['高']=wh;o['隔离']=isol
 o["院号"]=span
 return o




cam(1,'中院东望',(-27.65,48.46,1.73),(8.8,45.44,1.73),24,(2640,1560),shift=.028)
cam(2,'三院总平面',(-12.41,44.165,155),(-12.41,44.165,0),137,(3500,1880),False,True).rotation_euler=(0,0,1.570796327)
cam(3,'三院独立轴测',(-101,-6,96),(-12,44,.2),137,(3310,2160),True,True)
cam(4,'北院环道',(-35,82,2.08),(2,83,2.08),22,shift=.11)
cam(5,'汀步望格栅架',(-26.3,76.4,1.62),(-25.6,88,1.62),27,shift=.07)
cam(6,'格栅架内',(-26.9,87.93,1.53),(-24.2,90,1.42),18)
cam(7,'沿墙坐凳',(-28,39.22,1.37),(-9,37.4,1.37),28,shift=.1)
cam(8,'中院回望环廊',(11.47,41.4,1.8),(-25,44.48,1.8),22,shift=.15)
cam(9,'北院东口回望',(12.07,85.4,1.74),(-26,84.7,1.74),25,shift=.115)
cam(10,'教学组团全貌',(-124,40,77),(-6,44,4),30,(2740,1610))
for i,(yy,n) in enumerate([(5.475,'南院'),(43.8,'中院'),(82.49,'北院')]):
 x=-12.41 if i!=1 else -8.03
 scale=55 if i!=1 else 46
 cam(11+i,n+'正俯',(x,yy,70),(x,yy,0),scale,(2800,1500),True,True)
 cam(14+i,n+'连廊俯瞰',(x-8,yy-3,27),(x+1,yy,.14),23,(2400,1470))
 cam(17+i,n+'北口',(-16.6,yy+12.3,2.09),(-16.6,yy-6,1.12),23,(2048,1290))
for i,pos in enumerate([(-12,-90,41),(110,44,70),(-12,172,60),(-132,44,70)]):
 cam(20+i,['南面','东面','北面','西面'][i],pos,(-12,44,0),119 if i%2 else 86,(2800,1600),True,True)
cam(24,'三院单区平面',(-12.41,44.165,155),(-12.41,44.165,0),108,(3300,1710),True,True).rotation_euler=(0,0,1.570796327)
cam(25,'北院步石及灯',(-29.41,80.23,1.06),(-26.15,84,.55),32)
cam(26,'中院铺地与排水',(-15,53.05,1.19),(-17.86,55.36,.08),31)
cam(27,'北院格栅节点',(-20.37,85.52,2.7),(-24.85,89.42,2.16),31)
cam(28,'南院全景',(-29.66,11.86,6.1),(-7.7,5.3,1.0),31,(2480,1450))
cam(29,'弧屏与玻璃顶',(1.9,10.67,2.02),(-9.82,7.14,2.02),25,shift=.084)
cam(30,'南院东口',(11.6,8.63,1.77),(-7.67,3.3,1.77),22,shift=.102)
cam(31,'下行梯入口',(-9.75,-4.48,1.69),(-7.84,3.35,1.01),23)
cam(32,'首跑下望',(-8.78,.64,1.67),(-8.81,5.58,-1.39),22)
cam(33,'半层回望',(-6.56,7.16,-.81),(-6.56,2.21,-2.86),20)
cam(34,'屏片转角',(-18.34,7.74,1.6),(-12.77,4.57,1.5),28)
cam(35,'雨棚檐沟',(-2.63,4.01,4.11),(-5.74,7.86,2.72),34)
cam(36,'梯井纵剖',(-45,3.92,-.75),(-8.7,3.92,-.75),13.02,(2120,1590),True,True,cut=36.19)
cam(37,'三院接廊平切',(-12.41,44.165,145),(-12.41,44.165,0),117,(3280,1840),False,True,cut=143.90).rotation_euler=(0,0,1.570796327)
cam(38,'南院入口与屏后',(-24.45,-2.31,1.68),(-8.7,2,1.68),26,shift=.07)
cam(39,'中院百叶与嵌带',(-14.13,39.36,1.45),(-9.24,45.20,.91),36)
cam(40,'北院转角',(-16.67,90.32,1.72),(-24.69,85,1.72),22,shift=.091)
s.camera=next(obj for obj in cams.objects if obj.name.startswith('Z07_01_'))
s.render.resolution_x,s.render.resolution_y=s.camera['宽'],s.camera['高']
for screen in bpy.data.screens:
 for area in screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active;v.camera=s.camera;v.region_3d.view_location=(-12,44,1);v.region_3d.view_distance=106;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=1
bpy.context.view_layer.update()
