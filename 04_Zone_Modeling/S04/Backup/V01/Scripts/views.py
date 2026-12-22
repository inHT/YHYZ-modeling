"""默认公共轴与独立面。"""
def transform(q):return q
prefix='ZS4_'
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








import json,math
from pathlib import Path
Y=json.loads((p/'Evidence/config.json').read_text('utf8'))['车口']
def along(a,d,z):return (-40.88+(128*a+127*d)/math.hypot(128,127),-62.05+(-127*a+128*d)/math.hypot(128,127),z)
cam(1,'折角与体育馆侧廊',(-6,-25,15.5),(-33,-65,8.6),26,(3060,1700),shift=.04)
cam(2,'南翼鸟瞰',(69,4,101),(-14,-86,6),21,(3160,2050))
cam(3,'西面望三翼',(-117,-174,80),(-16,-93,5),23,(3020,1820))
cam(4,'车口正面',(-53.38,Y-.45,1.58),(-39.96,Y+.25,3.26),24,(2520,1672),shift=.074)
cam(5,'东侧折梁',(-28.32,Y+5.62,1.68),(-40.88,Y,5.62),20)
cam(6,'首层桥底',(-37.39,Y-.45,1.51),(-43.5,Y,5.12),16)
cam(7,'二层越过车道',(-41.18,Y+9.05,5.88),(-40.82,Y-4,6.06),20)
cam(8,'从教学楼接入',(-40.28,-18.05,13.78),(-41.12,-35,13.48),22)
cam(9,'折点看长廊',along(2,0,9.87),along(30,.21,9.34),19,(2580,1510))
cam(10,'回看北端',(-40.42,-49.18,17.69),(-41.28,-21,17.53),24)
cam(11,'东面',(200,-88,10),(-5,-88,10),149,(3140,920),True,True)
cam(12,'西面',(-200,-88,10),(-5,-88,10),149,(3140,920),True,True)
cam(13,'南面',(4,-258,10),(4,-88,10),110,(2770,980),True,True)
cam(14,'北面',(4,77,10),(4,-88,10),110,(2770,980),True,True)
cam(15,'屋顶平面',(0,-88,181),(0,-88,0),155,(3100,2280),True,True).rotation_euler.z=1.57079633
cam(16,'独立轴测',(143,17,103),(1,-88,10),184,(3210,1490),True,True)
cam(17,'东南格栅长立面',along(53,253,10),along(53,0,10),184,(3650,980),True,True)
cam(18,'北段四层平切',(-34,-47,60),(-34,-47,0),64,(2540,1600),False,True,cut=46.38).rotation_euler.z=1.57079633
cam(19,'廊桥纵剖',(-77,Y,5.15),(-40.88,Y,5.15),23,(2650,1300),True,True,cut=36.1)
cam(20,'南一翼转角',(-42.04,-58.96,9.89),(-40.89,-65.3,9.75),19)
cam(21,'南二翼前厅',(-15.29,-107.51,5.96),(-8.13,-101.97,5.88),20)
cam(22,'南三翼前厅',(37.43,-144.72,13.78),(25.54,-148.76,13.55),20)
cam(23,'端塔交接',along(119,.13,9.88),(50.57,-151.85,9.68),19)
cam(24,'南二翼平切',(-6,-101,54),(-6,-101,0),41,(2580,1760),False,True,cut=44.45)
cam(25,'南三翼与端塔平切',(37,-148,48),(37,-148,0),45,(2580,1760),False,True,cut=38.45)
cam(26,'体育馆沿线',along(22,12.6,1.64),along(53,.43,7.05),24,(2670,1540),shift=.065)
cam(27,'格栅分格',along(54,12.6,8.8),along(57,2,9.32),29)
cam(28,'走廊内侧',along(72,-.57,13.78),along(66,2.43,13.47),25)
cam(29,'首层檐下',along(78,.43,2.03),along(62,.25,2.01),22)
cam(30,'三翼接廊背面',(5,-125,11.46),(18,-115,9.35),19)
cam(31,'屋面与排水',along(78,10,29),along(63,0,19.34),25)
cam(32,'栏杆与吊顶',(-40.96,-42.09,13.82),(-43.78,-45.64,14.31),23)
cam(33,'首层路沿',(-44.6,Y+3,1.51),(-40.2,Y+4.03,.71),22)
cam(34,'南端回望',along(134,18,26),along(85,0,8.35),26,(2710,1600))
cam(35,'斜廊对景',along(108,0,17.7),along(65,0,17.34),23,(2530,1420))
cam(36,'格栅廊试灯',along(18,10.66,2),along(40,1.1,5.9),22,(2650,1560),shift=.053)
s.camera=next(o for o in cams.objects if o.name.startswith(prefix+'01_'))
s.render.resolution_x,s.render.resolution_y=s.camera['宽'],s.camera['高']
for screen in bpy.data.screens:
 for area in screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active;v.camera=s.camera;v.region_3d.view_location=(0,-88,10);v.region_3d.view_distance=142;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=1
bpy.context.view_layer.update()
