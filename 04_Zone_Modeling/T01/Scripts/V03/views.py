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


# 09 及 37 至 40 沿同一条轴线观察各层，保留教室门与完整接缝。
for j,(i,z) in enumerate(zip([37,9,38,39,40],[.45,4.35,8.25,12.15,16.05]),1):
 cam(i,'一二三四五'[j-1]+'层门厅与教室',(-43.20,-20.025,z+1.61),(-43.20,-16.05,z+1.61),13.50,(2530,1152),shift=.010)
cam(30,'首层实景机位',(-45.28,-19.52,1.8),(-44.98,-16.0,1.8),23.5,(2160,1620),shift=.057)
cam(35,'南廊看西梯',(-41.33,-19.85,5.94),(-45.02,-16.05,5.94),24,(2216,1450),shift=-.055)
cam(41,'原凹槽位置',(-41.84,-19.98,5.97),(-41.84,-16.05,5.97),16.80,(2176,1244),shift=.0)
cam(42,'楼上居中门',(-44.94,-19.99,9.80),(-44.94,-16.05,9.80),25,(2064,1496),shift=-.044)
s.camera=next(obj for obj in cams.objects if obj.name.startswith('Z01_09_'))
s.render.resolution_x,s.render.resolution_y=s.camera['宽'],s.camera['高']
for screen in bpy.data.screens:
 for area in screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active;v.camera=s.camera;v.region_3d.view_location=(-44.94,-12.95,6.5);v.region_3d.view_distance=12;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=7
bpy.context.view_layer.update()
