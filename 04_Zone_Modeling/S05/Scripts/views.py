"""默认公共轴与独立面。"""
X,Y=plan['origin'];W=plan['W'];idx=int(Z[-1])-1
def transform(q):return (q[0]+X,q[1]+Y,q[2])
prefix='ZS'+Z[-1]+'_'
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










cam(1,'东南塔身',(25,-32,11),(0,0,13.14),40,(2120,2260),shift=.015)
cam(2,'沿街主立面',(-17,-31,3.8),(0,0,11.55),36,(1960,2260),shift=.063)
cam(3,'折廊上空',(-16,15,32),(0,0,16.3),26,(2180,1830))
cam(4,'折廊双口',(-7.32,7.26,9.83),(-3.81,3.81,9.81),19)
cam(5,'首层起步',(-2.61,3.76,2.13),(-1.62,-1.8,2.42),16)
cam(6,'临窗回折',(3.01,-3.12,7.80),(-2,-.28,7.92),16)
cam(7,'梯心仰看',(.75,-.42,1.72),(.61,-.41,8.63),14,(1760,2060))
cam(8,'塔冠近景',(11,-15,28),(0,0,23),37)
cam(9,'北向接廊',(11,16,13.8),(0,1,12.78),23,(1930,2030))
cam(10,'塔与三翼',(37,-63,45),(-14,13,9),27,(2560,1510))
for j,n,pos in [(11,'南',(0,-82,13)),(12,'东',(82,0,13)),(13,'北',(0,82,13)),(14,'西',(-82,0,13))]:cam(j,n+'立面',pos,(0,0,13),17.1,(1560,2690),True,True)
cam(15,'屋顶',(0,0,60),(0,0,0),13,(1810,1810),True,True)
cam(16,'单塔轴测',(26,-32,31),(0,0,13.2),21,(1860,2770),True,True)
cam(17,'三层平切',(0,0,80),(0,0,0),12,(1920,1920),True,True,cut=70.13)
cam(18,'首层双口',(-2,2,80),(-2,2,0),16,(1990,1990),False,True,cut=77.84)
cam(19,'天井纵剖',(-48,0,13),(0,0,13),16.5,(1650,2860),True,True,cut=47.76)
cam(20,'五层检修口',(-3.34,1.04,17.60),(-1.31,3.15,17.44),16)
cam(21,'竖窗细部',(6.14,-11,6.4),(.42,-4.15,7.45),35)
cam(22,'端塔夜景',(24,-27,6.2),(0,0,12),36,(1900,2220),shift=.039)
s.camera=next(o for o in cams.objects if o.name.startswith(prefix+'01_'))
s.render.resolution_x,s.render.resolution_y=s.camera['宽'],s.camera['高']
for screen in bpy.data.screens:
 for area in screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active;v.camera=s.camera;v.region_3d.view_location=(X,Y,13);v.region_3d.view_distance=34;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=1
bpy.context.view_layer.update()
