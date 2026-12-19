"""保留四组原基座。六道直栏按实景半实半透，椭圆弧栏按弧长分片。
沿用 T06 的 16 mm 夹层、底槽、立夹与压顶分层。扶手顶均为 +6.95 m。"""
Z=5.65
for side,y,sg in [('南',u,1),('北',v,-1)]:
 def slabedge(n,l,r,a,b,z,h,c):
    B(side+n,l,r,*sorted([y+sg*a,y+sg*b]),z,h,c)
 # 矮缘已有 270 高。上接保留层，外表皮下翻至梁侧，板底留阴影线。
 slabedge('上部实板',W,E,.0,.17,5.92,6.554,'墙')
 slabedge('外披边',W,E,-.021,0,5.373,6.554,'墙')
 slabedge('下口滴沿',W,E,-.028,-.009,5.347,5.373,'瓷')
 slabedge('披边阴脚',A,D,-.009,.0,5.347,5.373,'缝')
 slabedge('内脚板',W,E,.17,.185,Z,5.765,'中石')
 slabedge('墙帽',W,E,-.031,.196,6.554,6.615,'浅石')
 slabedge('底槽',W+.016,E-.016,.049,.121,6.615,6.659,'钢')
 slabedge('承接条',W+.016,E-.016,.056,.114,6.659,6.67,'缝')
 slabedge('扶手衬条',W+.016,E-.016,.056,.114,6.888,6.904,'轨')
 slabedge('扶手',W+.016,E-.016,.061,.109,6.904,6.95,'饰')
 for x0 in [W+.016,E-.028]:
    slabedge('扶手端',x0,x0+.012,.061,.109,6.67,6.888,'钢')
 xx=lin(W+.045,E-.045,6)
 for k,(x1,x2) in enumerate(zip(xx,xx[1:])):
    a=x1+.025;b=x2-.025
    slabedge('RA2上段玻璃',a,b,.077,.093,6.67,6.888,'清')
    for x0 in [a,b-.0025]:
        slabedge('夹层封线',x0,x0+.0025,.093,.095,6.67,6.888,'轨')
 for x0 in xx:
    slabedge('栏柱',x0-.017,x0+.017,.065,.105,6.67,6.888,'钢')
 plan['外缘'].append([j+1,side,y+sg*.085,xx])
if j==1:
 # 复用原有 220 高翻边。夹槽以下的深色承台与浅色石压顶构成两条收边线。
 strip('环口下挂',-.016,0,5.038,5.87,'墙')
 strip('环下滴边',-.016,0,5.015,5.038,'瓷')
 strip('环口压座',-.018,.18,5.87,5.923,'浅石')
 strip('RA2环槽',.037,.129,5.923,5.979,'钢')
 strip('槽内衬',.064,.102,5.979,5.989,'缝')
 strip('弧栏扶手垫',.065,.101,6.889,6.904,'轨')
 strip('弧栏连续扶手',.059,.107,6.904,6.95,'饰')
 # 复用环廊等弧长分段法。用闭合偏移带限定盖板，恒定玻璃厚度。
 path=LineString(loop(.083).exterior.coords)
 length=path.length;count=18;pitch=length/count
 # 在首尾拼接处增加一圈以便跨起点取样。
 line=LineString(list(path.coords)[:-1]*2+[path.coords[0]])
 for k in range(count):
    s0=(k+.5)*pitch
    t=path.interpolate(s0);glassmid=path.interpolate((s0+pitch*.5)%length)
    plan['孔沿'].append([k,t.x,t.y,glassmid.x,glassmid.y,pitch])
    def section(t0,t1,w):
        return substring(line,s0+t0,s0+t1).buffer(w,cap_style=2,join_style=2)
    pane=section(.024,pitch-.024,.008)
    prism('弧玻璃%02d'%(k+1),pane,5.989,6.889,'清')
    # 立夹带胶垫。两组扁夹压在玻璃两侧，独立于玻璃实体。
    prism('内环立夹',section(-.018,.018,.008),5.989,6.889,'钢')
    cover=section(-.084,.084,.023)-section(-.09,.09,.008)
    for z0 in [6.174,6.687]:
        cut('双面夹板',cover,z0,z0+.035,'饰')
