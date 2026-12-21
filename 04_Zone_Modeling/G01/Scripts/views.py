"""沿斜街界布置门外、校园内、室内与剖切机位。"""
def transform(q):
 x,y,z=q;return ((x+y)/2**.5-116.07,(y-x)/2**.5-28.47,z)
def cam(i,n,pos,aim,lens,wh=(2048,1280),isol=False,ortho=False,shift=0,cut=.055,span=0):
 name='ZG1_%02d_'%i+n
 o=next((v for v in cams.objects if v.name.startswith('ZG1_%02d_'%i)),None)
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





cam(1,'临街正面',(-2.4,-51,2.03),(-.72,0,2.03),28,(3080,1510),shift=.069)
cam(2,'斜街西望',(-32,-38,3.4),(0,-1,3.4),28,(2770,1430),shift=.052)
cam(3,'东侧转角',(35,-30,2.42),(6,-1,2.42),26,(2450,1420),shift=.067)
cam(4,'门内回望',(5.2,37,2.31),(.27,1,2.31),21,(2700,1420),shift=.063)
cam(5,'门架与入校转向',(-44,-38,34),(1,8,4.1),29,(2600,1680))
cam(6,'街侧题字',(-4.2,-27.82,6.3),(-.2,-6,8.9),23,(3170,1000))
cam(7,'景石临街',(-16.7,-23.42,1.84),(-14.16,-12,1.84),26,(2700,1400),shift=.019)
cam(8,'右侧题壁',(14.18,-14.73,1.72),(15.61,-6.35,1.72),29,(2440,1400))
cam(9,'穿门入校',(2.5,-12.58,1.65),(.74,2.1,1.65),19,shift=.14)
cam(10,'门内西侧房',(-1.5,16.31,2.22),(-12.5,2.84,2.22),24,shift=.18)
for i,n,pos,scale,sz in [(11,'正立面',(0,-105,6.3),54,(3280,1100)),(12,'背立面',(0,94,6.3),54,(3060,1100)),(13,'左立面',(-126,-5.5,6.3),29,(2180,1340)),(14,'右立面',(126,-5.5,6.3),29,(2180,1340)),(15,'屋顶正俯',(0,-5.2,102),55,(2820,1430)),(16,'单区轴测',(53,-95,61),60,(2900,1710)),(17,'后侧轴测',(-53,93,56),60,(2900,1710))]:
 ob=cam(i,n,pos,(0,pos[1] if i in (13,14,15) else -3.5,6.3),scale,sz,True,True)
 if i==15:ob.rotation_euler=(0,0,-.7853981633974483)
cam(18,'木格与玻璃窗',(2.75,4.95,1.66),(9.11,.45,1.66),22,shift=.17)
cam(19,'门卫后入口',(17,11.54,1.64),(20.6,4.65,1.64),27,shift=.07)
cam(20,'门岗内视',(15.05,3.31,2.06),(9.21,.71,2.06),21)
cam(21,'雨水与檐口',(26,8.92,14.53),(23.5,3.18,12.09),37)
cam(22,'顶面与压边',(-18.2,-12.4,20.75),(-11.4,-2.1,10.65),25)
cam(23,'折翼板缝',(24.04,-11.12,3.33),(19.5,-4.96,4.64),27)
cam(24,'竖肋檐底',(-8.7,-10.58,4.2),(-3,-2.31,8),23)
cam(25,'金字侧厚',(7.39,-9.91,8.26),(1.71,-6.02,9.1),35)
cam(26,'景石回望',(-19.48,-7.65,2.61),(-14.85,-12,1.97),19)
cam(27,'两翼平切',(0,-.7,90),(0,-.7,0),54,(2950,1360),True,True,cut=88.23).rotation_euler=(0,0,-.7853981633974483)
cam(28,'梁架纵剖',(-56,-.9,6.22),(-3,-.9,6.22),24,(2220,1520),True,True,cut=55.3)
cam(29,'临街俯瞰',(14.8,-33,22.8),(0,-3.41,2.35),21,(2800,1620))
cam(30,'门廊收边',(-2.37,-4.2,1.6),(-9.12,2.4,1.6),23,shift=.15)
cam(31,'门内铺地',(-4.5,9.3,2.53),(1,-6,1.85),21)
cam(32,'球墩与花箱',(8.26,-15.42,1.34),(14.25,-10.49,1.2),28)
cam(33,'校名全宽',(0,-58.1,9.1),(0,-6,9.1),45,(3600,1000))
cam(34,'进校与校园关系',(-8.8,-79,68.1),(7,36,4.6),31,(2680,1590))
cam(35,'门额仰望',(-5.77,-15.82,1.83),(-1.57,-5.37,8.01),21,(2530,1490))
cam(36,'暮色试光',(-13.6,-48.78,2.23),(-.2,0,2.23),27,(2820,1490),shift=.071)
s.camera=next(obj for obj in cams.objects if obj.name.startswith('ZG1_01_'))
s.render.resolution_x,s.render.resolution_y=s.camera['宽'],s.camera['高']
for screen in bpy.data.screens:
 for area in screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active;v.camera=s.camera;v.region_3d.view_location=(-116.07,-28.47,5.6);v.region_3d.view_distance=106;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=1
bpy.context.view_layer.update()
