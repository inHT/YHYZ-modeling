"""步行面保持既有通行标高。条沟、石带和橡胶缝分层避让。"""
L=W+.146;H=E-.146
mat=outline(L,H,u,v)
# 半埋排水槽在石材下留槽。环沟和侧沟不穿出桥面，暗排接柱位。
channels=[]
for side,sign,y in [('南',1,u),('北',-1,v)]:
 def yy(s,t):return sorted((y+sign*s,y+sign*t))
 a,b=yy(.295,.397)
 trench=rect(L+.044,H-.044,a,b)
 channels.append(trench)
 B(side+'边沟底',L+.044,H-.044,a,b,5.55,5.561,'槽')
 for lo,hi in [(.295,.309),(.383,.397)]:
    B(side+'水槽肩',L+.044,H-.044,*yy(lo,hi),5.561,5.65,'钢')
 # 短格栅拼段，窄缝入水。
 for i,x in enumerate(mid(L+.044,H-.044,166)):
    B(side+'雨箅%02d'%(i//28),x-.017,x+.017,*yy(.309,.383),5.624,5.65,'嵌')
if j==1:
 channels.append(band(.343,.395))
 strip('环沟底',.343,.395,5.55,5.579,'槽')
 for a,b in [(.343,.360),(.378,.395)]:
    strip('环口不锈钢肩',a,b,5.579,5.65,'钢')
 for i in range(2):
    path=LineString(loop(.369).exterior.coords)
    for j0 in range(12):
        h=(i+2*j0)*path.length/24
        prism('环槽隔片',substring(path,h+.001,h+.012).buffer(.009,cap_style=2,join_style=2),5.579,5.634,'嵌')
rest=mat-union_all(channels)
prism('跨路桥面找平层',rest,5.55,5.616,'板')
# 石材拼缝有实体嵌缝，整个面层不加浮贴。两端齐平。
field=rect(L+.211,H-.211,u+.533,v-.533)
if j==1:field=field-loop(.604)
border=rest-field
# 贴边石、弧石和深色引导带。
for k,(a,b) in enumerate([(L,L+.211),(H-.211,H)]):
    bands=rect(a,b,u,v)
    cut('跨路桥面端石',border&bands,5.616,5.65,'中石')
    border=border-bands
for yy in [u+.447,v-.447]:
 guide=rect(L,H,yy-.024,yy+.024)
 cut('跨路桥面侧带',border&guide,5.616,5.65,'嵌')
 border=border-guide
if j==1:
 # 椭圆压边随净空线放样，石带径向分缝，不用缩放椭圆替代等距偏移。
 for k,(a,b,c) in enumerate([(.16,.343,'中石'),(.395,.554,'暖石'),(.554,.604,'嵌')]):
    ann=band(a,b)
    layout=LineString(loop((a+b)/2).exterior.coords)
    pitch=layout.length/24
    cuts=[]
    for step in range(24):
        u0=layout.interpolate((step+.5)*pitch);dx=u0.x-R;dy=u0.y-M
        cuts.append(LineString([(R,M),(R+1.5*dx,M+1.5*dy)]).buffer(.0028,cap_style=2))
    joins=union_all(cuts)&ann
    cut('跨路桥面环石'+str(k),ann-joins,5.616,5.65,c)
    cut('跨路桥面石缝',joins,5.616,5.65,'缝')
    border=border-ann
cut('跨路桥面边石',border,5.616,5.65,'浅石')
# 600 × 900 级石板沿通行方向连续分格。平缝嵌入，无高于门槛的叠面。
X0=L+.211;X1=H-.211;Y0=u+.533;Y1=v-.533
cols=lin(X0,X1,8);rows=lin(Y0,Y1,24 if j==1 else 10)
tiles=[]
for ix,(l,d) in enumerate(zip(cols,cols[1:])):
 for iy,(a,b) in enumerate(zip(rows,rows[1:])):
    shape=field&rect(l+.0025,d-.0025,a+.0025,b-.0025)
    if shape.area<.006:continue
    tiles.append(rect(l+.0025,d-.0025,a+.0025,b-.0025))
    c='砂' if (ix+2*iy)%7 in (2,6) else '浅石'
    cut('跨路桥面铺石%02d'%ix+c,shape,5.616,5.65,c)
cut('跨路桥面平缝',field-union_all(tiles),5.616,5.65,'浅灰')
