"""默认公共轴与独立面。"""
def transform(q):return q
prefix='ZL1_' if is1 else 'ZL2_'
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






if is1:
 cam(1,'前庭望立春',(-65.1,44.53,2.3),(-117.2,44.53,2.3),23,(2990,1530),shift=.119)
 cam(2,'北端折檐',(-76,101,10),(-123,48,10),24,(2700,1460),shift=.027)
 cam(3,'南侧入口',(-82,6.73,2),(-118.6,36.8,2),25,(2680,1430),shift=.149)
 cam(4,'宽弧与题字',(-87.83,44.53,2.97),(-116,44.53,2.97),23,(2780,1320),shift=.087)
 cam(5,'穿过缓弧',(-109.47,39.74,2.46),(-120.94,45,3.3),21)
 cam(6,'坡台与窗脚',(-107,9.1,2.25),(-116.9,23.2,2.8),19,shift=.17)
 cam(7,'前厅通高',(-119.2,41.32,2.94),(-134.6,45,4.39),19)
 cam(8,'阅览与挑空',(-135.19,33.1,8.74),(-121,47.3,6.92),20)
 cam(9,'北廊接口',(-123.64,96.7,2.65),(-132,90.3,3),22)
 cam(10,'转角竖栅',(-103,93.6,17.7),(-121.1,76.1,16.12),24)
 cam(11,'正面',(-9,44.89,10.8),(-132,44.89,10.8),98,(3140,1020),True,True)
 cam(12,'背面',(-260,44.89,10.8),(-132,44.89,10.8),98,(3140,1020),True,True)
 for i,y in [(13,-64),(14,158)]:cam(i,'南端' if i==13 else '北端',(-126,y,10.8),(-126,44.9,10.8),39,(2030,1360),True,True)
 cam(15,'正俯',(-126,44.9,150),(-126,44.9,0),98,(2840,1220),True,True).rotation_euler.z=1.57079633
 cam(16,'独立轴测',(-21,103,61),(-128,44.9,9),111,(2720,1500),True,True)
 cam(17,'四层剖视',(-11,44,10.8),(-135,44,10.8),98,(3140,1110),True,True,cut=116)
 cam(18,'折檐屋面',(-92,11,49),(-134,46,13),22,(2630,1630))
 cam(19,'窗墙交接',(-109.3,78.13,6),(-116,69,8.1),25)
 cam(20,'通高楼梯',(-139.18,6.52,2.97),(-132.2,5.92,4.22),19)
 cam(21,'入口回望',(-129.27,43.85,2.86),(-115,44.53,3.4),19)
 cam(22,'北侧阅览',(-124,67,12.7),(-135.81,76.74,12.64),23)
 cam(23,'上层屏风',(-118,54.73,17.44),(-122.2,44.41,17.71),25)
 cam(24,'立春图书馆全景',(-60,44.53,6),(-120,44.53,6),19,(3260,1360),shift=.041)
else:exec((p/'Scripts/westviews.py').read_text('utf-8-sig'))
s.camera=next(o for o in cams.objects if o.name.startswith(prefix+'01_'))
s.render.resolution_x,s.render.resolution_y=s.camera['宽'],s.camera['高']
for screen in bpy.data.screens:
 for area in screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active;v.camera=s.camera;v.region_3d.view_location=(-137,44.53,9);v.region_3d.view_distance=142;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=1
bpy.context.view_layer.update()
