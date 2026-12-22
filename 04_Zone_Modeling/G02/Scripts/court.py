"""景柱、树池坐凳与路灯。实景面材退进，树池和立柱沿源模型四行分布。"""
level('TR',0)
for j,(cx,cy) in enumerate(pool):
 nm='树座%02d'%(j+1)
 trim(nm+'基石',cx,cy,0,3.38,3.38,.111,'中石')
 prism(nm+'树土',pad(cx,cy,2.444,2.53)|pad(cx,cy,2.53,2.444),.111,.325,'棕')
 lawn=pad(cx,cy,2.412,2.412)-Point(cx,cy).buffer(.317,quad_segs=12)
 for sg in (-1,1):lawn=lawn-Point(cx+sg*.967,cy+sg*.967).buffer(.162,quad_segs=8)
 prism(nm+'草皮',lawn,.325,.349,'草')
 for a0 in range(4):
    def bench():
        # 四角留小缝，悬挑石帽与硬木条在同一标高收边。
        loft(nm+'边座',[[(-1.22,-hi,z),(1.22,-hi,z),(1.22,-1.265,z),(-1.22,-1.265,z)] for hi,z in [(1.69,.111),(1.754,.393)]],'花岗')
        for k in range(5):
            trim(nm+'凳面',0,-1.698+k*.094,.393,2.42,.085,.061,'深木')
        # 角石由两块相切的封闭截面组成。
        loft(nm+'角石',[[(1.222,-r0,z),(r0,-r0,z),(r0,-1.222,z),(1.222,-1.222,z)] for r0,z in [(1.69,.111),(1.768,.464)]],'浅石')
    rotateparts(bench,(cx,cy),90*a0)
 for sx,sy in [(1,1),(-1,-1)]:
    x0=cx+sx*.967;y0=cy+sy*.967
    pole(nm+'地灯座',x0,y0,.325,.357,.135,'铁')
    pole(nm+'地灯圈',x0,y0,.357,.371,.128,'钢')
    pole(nm+'灯芯',x0,y0,.371,.376,.099,'光')
    plan['灯'].append([x0,y0,.376])
 plan['树池'].append([cx,cy,.325])
level('PC',H)
for j,(cx,cy) in enumerate(posts):
 nm='景柱%02d'%(j+1)
 trim(nm+'底板',cx,cy,H,.794,.794,.09,'花岗')
 sq(nm+'收脚',cx,cy,[(H+.09,.723),(H+.162,.664)],'砂岩')
 # 顶和脚的分层线脚均为石材实体，四角回纹按照片分段。
 for end,lo in [('脚',.162),('头',3.176)]:
    trim(nm+end+'芯',cx,cy,H+lo,.60,.60,.424,'砂岩')
    for k,(bot,height,sz) in enumerate([(0,.042,.686),(.055,.034,.67),(.112,.102,.664),(.236,.104,.664),(.352,.025,.67),(.387,.037,.686)]):
        prism(nm+end+'勒线',pad(cx,cy,sz,sz)-pad(cx,cy,.60,.60),H+lo+bot,H+lo+bot+height,'浅石')
 trim(nm+'石身',cx,cy,H+.586,.567,.567,2.59,'砂岩')
 for side in [-1,1]:
    for sx in [-1,1]:
        trim(nm+'竖框',cx+sx*.265,cy+side*.294,H+.586,.037,.021,2.59,'浅石')
        trim(nm+'面框',cx+side*.294,cy+sx*.265,H+.586,.021,.037,2.59,'浅石')
    for hh in [.586,3.14]:
        trim(nm+'框线',cx,cy+side*.294,H+hh,.493,.021,.036,'浅石')
        trim(nm+'横线',cx+side*.294,cy,H+hh,.021,.493,.036,'浅石')
 sq(nm+'顶盖',cx,cy,[(H+3.6,.68),(H+3.66,.68),(H+3.708,.556)],'浅石')
 plan['景柱'].append([cx,cy,H+3.708])
level('LT',H)
for i,(xx,yy) in enumerate([(-107.45,10.56),(-107.45,80),(-80.16,9.85),(-79.19,76.72),(-64,16),(-64,72),(-99.42,1.597),(-80.89,-6.11),(-98.41,86.24)]):
 if not surf.buffer(-.265).contains(Point(xx,yy)):continue
 nm='庭灯%02d'%i
 drum(nm+'铁杆',xx,yy,[(H,.197),(.096,.197),(.132,.119),(.5,.09),(3.5,.064),(3.636,.12)],'铁',16)
 drum(nm+'透光体',xx,yy,[(3.636,.109),(4.051,.274)],'光',16)
 drum(nm+'帽',xx,yy,[(4.051,.315),(4.105,.315),(4.204,.096)],'炭',16)
 for phi in mid(0,2*pi,4):
    rod(nm+'护肋',(xx+.116*cos(phi),yy+.116*sin(phi),3.606),(xx+.284*cos(phi),yy+.284*sin(phi),4.052),.014,'炭',8)
 plan['灯'].append([xx,yy,4.204])
