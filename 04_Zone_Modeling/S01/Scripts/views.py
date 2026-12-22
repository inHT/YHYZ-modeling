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









cam(1,'临街主视角',(-34,-29,8.1),(7,1.15,10.52),29,(2480,1600),shift=.035)
cam(2,'山墙与端廊',(-37,1.62,4.65),(-1,1.40,10.57),34,(1940,1640),shift=.040)
cam(3,'内院与南廊',(52,-41,21),(26,-2,10),22,(2210,1450),True)
cam(4,'北面窗组',(22,55,16.8),(25,15,10.4),21,(2190,1330),True)
cam(5,'端廊向东',(-1.22,2.07,9.87),(22,2.05,9.52),18)
cam(6,'西楼梯平台',(1.98,5.44,5.92),(1.41,14.2,7.25),18)
cam(7,'南折廊入口',(W+3.3,2.34,9.90),(W-7,2.41,9.64),21)
cam(8,'错坡屋面',(-14,-16,33),(14,1,19),30,(2220,1420))
cam(9,'临街底层',(-16,-6.75,1.7) if idx==0 else (-13,5,1.7),(-1,-5.50,2.45) if idx==0 else (-2,1.2,3.6),25,(2070,1320))
cam(10,'短翼深窗',(9.45,-25.75,10.19),(10.4,-11.4,10.94),22)
for num,n,pos,ratio in [(11,'西立面',(-130,2.5,11),36),(12,'东立面',(130,2.5,11),36),(13,'南立面',(W/2-1,-150,11),64),(14,'北立面',(W/2-1,150,11),64)]:
 cam(num,n,pos,(W/2-1,2.5,11),ratio,(2140,1570) if num<13 else (2560,1140),True,True)
cam(15,'屋顶平面',(W/2-1,2.5,100),(W/2-1,2.5,0),64,(2540,1490),True,True)
cam(16,'单区轴测',(-49,-64,59),(W/2-1,2.5,10),76,(2600,1890),True,True)
cam(17,'三层平切',(W/2-1,2.5,80),(W/2-1,2.5,0),63,(2610,1480),True,True,cut=70.29)
cam(18,'首层与接口',(W/2+2,2,80),(W/2+2,2,0),71,(2600,1470),False,True,cut=78.08)
cam(19,'梯井纵剖',(-40,9,10),(1,9,10),30,(1960,1690),True,True,cut=41.16)
cam(20,'端廊回望',(19,1.87,13.8),(-1,1.94,13.49),22)
cam(21,'主室内侧',(16.33,5.42,9.92),(24.85,14.8,9.75),21)
cam(22,'夜间山墙',(-26,-10,3.5),(0,.64,10.18),25,(2100,1520),shift=.03)
tx=23.77+(W-.40-23.77)*[2.5,1.5,3.5][idx]/6
cam(23,'南侧入口',(tx+1,-9,1.62),(tx,1.23,2.47),23)
cam(24,'东端回折梯',(W-1.82,8.80,13.77),(W-2.05,13.55,13.25),17)
if idx==1:cam(25,'退进南门',(18.4,-19,1.75),(20.68,-10.1,2.21),30)
if idx==2:cam(27,'格栅收端',(31,-17,6.2),(22.22,-9.03,7.81),27)
if idx==2:cam(25,'街侧望三翼',(-178,-77,92),(-10,44,10),37,(2900,1510))
if idx==2:cam(26,'南组鸟瞰',(94,-96,159),(5,46,6),30,(2520,2180))
s.camera=next(o for o in cams.objects if o.name.startswith(prefix+'01_'))
s.render.resolution_x,s.render.resolution_y=s.camera['宽'],s.camera['高']
for screen in bpy.data.screens:
 for area in screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active;v.camera=s.camera;v.region_3d.view_location=(X+24,Y,10);v.region_3d.view_distance=59;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=1
bpy.context.view_layer.update()
