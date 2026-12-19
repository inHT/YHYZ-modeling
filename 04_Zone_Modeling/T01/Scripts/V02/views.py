"""T01 相机。以北向教室窗面为正面，东左西右。"""
def cam(i,n,pos,aim,lens,wh=(2048,1280),isol=False,ortho=False,shift=0,cut=.06):
 name='Z01_%02d_'%i+n
 o=next((v for v in cams.objects if v.name.startswith('Z01_%02d_'%i)),None)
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
 return o


cam(9,'西梯封闭门厅',(-45.21,-19.82,5.93),(-44.98,-15.6,5.93),23,(2220,1540),shift=-.046)
cam(10,'平台望向南廊',(-44.01,-7.68,7.87),(-43.96,-13.61,8.00),20,(1920,1550))
cam(26,'西梯南北剖面',(-74,-11.48,10.13),(-45.93,-11.48,10.13),23.6,(1776,2160),True,True,cut=28.07)
cam(30,'按照片看梯口',(-45.32,-18.93,5.70),(-44.92,-15.6,5.70),23.5,(2160,1620),shift=.057)
cam(31,'入门看北窗',(-45.98,-15.19,5.94),(-45.91,-9.1,6.74),20,(2016,1680))
cam(32,'楼梯间横剖面',(-44.94,-60,10.1),(-44.94,-11.35,10.1),22.85,(1250,2180),True,True,cut=48.65)
cam(33,'半层临窗转身',(-43.43,-9.93,7.49),(-45.7,-7.38,7.66),18,(2000,1580))
cam(34,'西端二层平面',(-46.52,-13.65,70),(-46.52,-13.65,0),17.1,(1872,2120),False,True,cut=64.12)
cam(35,'南廊看西梯',(-41.59,-19.55,5.99),(-45.59,-15.61,5.99),23,(2208,1450),shift=-.055)
cam(36,'南返剖面',(-19,-11.48,10.13),(-43.95,-11.48,10.13),23.6,(1776,2160),True,True,cut=24.95)
s.camera=next(obj for obj in cams.objects if obj.name.startswith('Z01_09_'))
s.render.resolution_x,s.render.resolution_y=s.camera['宽'],s.camera['高']
for screen in bpy.data.screens:
 for area in screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active;v.camera=s.camera;v.region_3d.view_location=(-44.94,-12.95,6.5);v.region_3d.view_distance=12;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=7
bpy.context.view_layer.update()
