"""相机定位以实际 T04 世界坐标为准。"""
camgroup=bpy.data.collections['T04 · 联检']
def rel(i,n,pos,at,lens,wh=None,ortho=False,shift=0,cut=.06):
 key='Z04_%02d_'%i
 ob=next((o for o in s.objects if o.name.startswith(key)),None)
 if not ob:
    ob=bpy.data.objects.new(key+n,bpy.data.cameras.new(key+n));camgroup.objects.link(ob)
 ob.name=key+n;ob.data.name=key+n
 if wh:ob['宽'],ob['高']=wh
 ob['隔离']=False
 ob.location=Vector(pos)
 v=Vector(pos)-Vector(at)
 ob.rotation_euler=v.to_track_quat('Z','Y').to_euler() if v.normalized().z<.9999 else (0,0,0)
 if ortho:ob.data.type='ORTHO';ob.data.ortho_scale=lens
 else:ob.data.type='PERSP';ob.data.lens=lens
 ob.data.shift_y=shift;ob.data.clip_start=cut;ob.data.clip_end=750
 return ob
rel(9,'西梯居中门',(-47.65,96.05,5.96),(-47.65,100.02,5.96),13.6,shift=.012)
rel(10,'北上贴窗转折',(-50.42,102.13,6.02),(-50.45,107.67,7.72),17,shift=.014)
rel(26,'贴西墙梯间剖面',(-83,102.2,10.69),(-50.45,102.2,10.69),24,ortho=True,cut=32.55)
rel(29,'二层西梯和小房间',(-46.76,102.16,65),(-46.76,102.16,0),22,ortho=True,cut=59.1)
rel(30,'首层双门与通道',(-48.30,96.06,2.06),(-48.30,100.02,2.06),13.35,shift=.013)
rel(31,'首层通往教餐廊',(-44.37,97.04,2.06),(-43.66,107.4,2.06),21)
rel(35,'北端方格封墙',(12.41,139.4,12.23),(12.41,109.5,10.66),32.8,(2600,1840),shift=-.004)
rel(36,'西梯与教餐廊首层平面',(-46.76,102.16,65),(-46.76,102.16,0),22,(1960,1570),True,cut=62.87)
rel(37,'新房门窗',(-44.3,96.10,5.94),(-44.16,100.1,5.94),18.6,(2150,1360))
rel(38,'小房间室内',(-46.81,101.37,6.01),(-43.92,108.82,6.01),20,(2100,1380))
rel(39,'西梯与低廊北立面',(-46.1,132,11.38),(-46.1,109.5,11.38),31,(2020,1900),shift=.025)
rel(40,'方格窗内侧',(15.23,102.46,5.98),(15.84,109.35,5.98),21,(2080,1340),shift=.046)
rel(41,'C03廊口与封墙',(7.13,122.82,6.95),(15.25,109.37,6.95),23,(2360,1620),shift=.16)
rel(42,'首层西梯与东侧通道',(-45.01,95.97,2.09),(-47.35,100.35,2.09),15.2,(2260,1350))
s.camera=s.objects['Z04_35_北端方格封墙']
s.render.resolution_x=s.camera['宽'];s.render.resolution_y=s.camera['高'];s.render.resolution_percentage=100
for screen in bpy.data.screens:
 for area in screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active;v.camera=s.camera;v.region_3d.view_location=(-20,102.2,10)
        v.region_3d.view_distance=54;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=4
bpy.context.view_layer.update()
