"""东立面及四翼接楼检查相机。可在只读预览中使用同视点重放初版。"""
def cam(i,n,pos,aim,lens,wh=(2048,1280),isol=False,ortho=False,shift=0,cut=.06):
 name='Z05_%02d_'%i+n
 o=next((v for v in cams.objects if v.name.startswith('Z05_%02d_'%i)),None)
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



cam(41,'西侧东廊与三院',(-152,-25,80),(4,43,14),149,(3300,1480),False,True)
cam(42,'操场侧峰谷',(246,44,86),(21,44,17.6),141,(3800,820),False,True)
cam(43,'院侧折坡',(-180,43,91),(16,43,18.5),141,(3800,820),False,True)
cam(44,'四翼接缝俯视',(11,44,176),(11,44,0),140,(1150,4000),False,True)
cam(45,'二翼高点与方窗',(47,5,28.8),(19,18.3,19.8),39,(2432,1460))
cam(46,'二翼谷口',(38.1,41.26,25.42),(23.7,32.64,19.7),38,(2260,1420))
cam(47,'二翼开放入口',(14.49,20.44,5.96),(21.71,20.44,5.96),21,(2280,1520),shift=.015)
cam(48,'一翼首层开放入口',(14.45,-18.98,2.06),(21.7,-18.98,2.06),22,(2280,1520),shift=.014)
cam(49,'四翼顶层梯口',(14.33,97.82,17.65),(21.30,97.82,17.65),21,(2280,1520),shift=.02)
cam(50,'三翼梯厅回望廊道',(20.83,58.29,9.85),(14,59.12,9.85),19,(2100,1400),shift=.012)
cam(51,'一翼二层入口',(14.45,-18.98,5.96),(21.7,-18.98,5.96),22,(2280,1520),shift=.014)
cam(52,'二翼至三翼院侧接坡',(-18,33,36),(15,44,20.2),41,(2620,1330))
cam(53,'东廊单区折坡',(150,-1,66),(20,44,11),143,(3000,1210),True,True)
cam(54,'西南俯瞰折坡',(-141,-26,77),(3,38,15.9),38,(3320,1430))
cam(55,'操场侧长檐',(242,44,77),(22,44,19.8),140,(4200,620),False,True)
cam(56,'四翼与东廊高位俯视',(-37,44,215),(-12,44,12),147,(3280,2140),False,True)
cam(19,'东檐集水',(33.05,-10.42,22.71),(27.2,-5.71,19.52),29,(2150,1360))
s.camera=next(obj for obj in cams.objects if obj.name.startswith('Z05_47_'))
s.render.resolution_x,s.render.resolution_y=s.camera['宽'],s.camera['高']
for screen in bpy.data.screens:
 for area in screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active;v.camera=s.camera;v.region_3d.view_location=(20,44,10);v.region_3d.view_distance=80;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=7
bpy.context.view_layer.update()
