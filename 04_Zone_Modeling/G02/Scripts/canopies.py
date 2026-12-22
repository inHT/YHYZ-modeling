"""两座临轴休憩亭和四组沿斜路的展窗。共用薄平顶、格扇、栏板及灯盒构造。"""
level('HT',H)
for j,(cx,cy) in enumerate(huts):
 nm='南亭' if j==0 else '北亭'
 sg=1 if j==0 else -1
 def part(s,x,y,z,w,d,h,c):trim(nm+s,cx+x,cy+sg*y,z,w,d,h,c)
 assert surf.contains(pad(cx,cy,6.56,5.03))
 for ix in [-2.78,2.78]:
    for iy in [-1.99,1.99]:
        part('石础',ix,iy,H,.368,.368,.197,'花岗')
        part('柱脚',ix,iy,.209,.242,.242,.147,'嵌')
        part('方柱',ix,iy,.356,.191,.191,3.038,'肋')
        part('柱帽',ix,iy,3.394,.287,.287,.105,'钢')
    part('主梁',ix,0,3.499,.215,4.91,.227,'炭')
    # 山面每边两扇长格，中央留通道。立挺与横档分肉厚。
    for sign in [-1,1]:
        yc=sign*1.274
        for yo in [-.505,.505]:part('边框',ix,yc+yo,H,.124,.038,3.487,'嵌')
        for zz in [H,1.03,2.528,3.451]:
            part('腰档',ix,yc,zz,.124,.972,.048,'嵌')
        for yo in mid(-.486,.486,6):
            for lo,hi in [(H+.048,1.03),(1.078,2.528),(2.576,3.451)]:
                part('格片',ix,yc+yo,lo,.071,.032,hi-lo,'嵌')
        for yo in [-.30,.30]:
            for zz in [1.244,2.346]:
                part('方扣',ix+ .0525,yc+yo,zz,.034,.216,.096,'古金')
                part('方扣',ix- .0525,yc+yo,zz,.034,.216,.096,'古金')
 for i,yy in enumerate(lin(-2.34,2.34,6)):
    for l,h in [(-3.245,-2.8875),(-2.6725,2.6725),(2.8875,3.245)]:
        part('次梁',(l+h)/2,yy,3.579,h-l,.098,.147,'嵌')
    if i in [2,4]:
        for off in [-1.28,1.28]:
            part('槽灯座',off,yy,3.537,2.03,.085,.042,'炭')
            part('灯带',off,yy,3.527,1.998,.063,.01,'光')
 def sheet(k):
    return lambda x,y:3.817+(sg*(y-cy)+2.5)*.018+k
 # 支座随屋面小坡抬高，屋脊不做多余造型。
 for ix in lin(-3.12,3.12,8):
    prism(nm+'屋面骨',pad(cx+ix,cy,.049,4.946),3.726,sheet(0),'炭')
    prism(nm+'压条',pad(cx+ix,cy,.049,4.946),sheet(0),sheet(.052),'嵌')
 for ix in mid(-3.12,3.12,8):
    prism(nm+'透光板',pad(cx+ix,cy,.731,4.946),sheet(.008),sheet(.041),'幕玻')
    for dx in [-.357,.357]:
        prism(nm+'托胶条',pad(cx+ix+dx,cy,.017,4.946),sheet(0),sheet(.008),'铁')
 for ix in [-3.22,3.22]:
    prism(nm+'侧封',pad(cx+ix,cy,.151,4.946),3.726,sheet(.057),'肋')
 for sign in [-1,1]:
    ht=3.876+(.09 if sign>0 else 0)
    part('檐口',0,sign*2.512,3.726,6.591,.078,ht-3.726,'炭')
 part('背沟',0,-2.481,3.666,5.286,.18,.06,'嵌')
 for ix in [-2.49,2.49]:
    pole(nm+'雨管',cx+ix,cy-sg*2.035,.182,3.405,.055,'嵌')
    rod(nm+'管弯',(cx+ix,cy-sg*2.035,3.405),(cx+ix,cy-sg*2.481,3.499),.051,'嵌')
    pole(nm+'管口',cx+ix,cy-sg*2.481,3.488,3.677,.052,'嵌')
    part('落水靴',ix,-2.035,H,.144,.144,.17,'铁')
    for ht in [.42,2.96]:
        part('管箍',ix+math.copysign(.121,ix),-2.035,ht,.147,.126,.034,'钢')
 # 朝中轴开敞，留两组对坐长凳，中间净距约两米。
 for yy in [-1.32,1.32]:
    for ix in [-1.74,0,1.74]:
        part('凳脚',ix,yy,H,.166,.426,.324,'台')
    part('座托',0,yy,.336,4.32,.481,.06,'炭')
    for dy in mid(-.272,.272,6):part('座板',0,yy+dy,.396,4.36,.081,.06,'橡木')
 plan['亭'].append([cx,cy,sg])
# 照片的方格侧架与灰框图板，内容仅做可替换的抽象纸块。
level('SG',0)
display=[(-100.23,1.08,45,2),(-85.12,-11.46,45,3),(-91.8,89.21,-44,2),(-81.04,92.24,-38,1)]
for j,(xx,yy,angle,n) in enumerate(display):
 nm='展窗%d'%j
 def local():
    width=n*3.04
    def pane(name,x,y,z,w,d,h,c):trim(nm+name,x,y,z,w,d,h,c)
    for xl in lin(-width/2,width/2,n):
        pane('脚石',xl,0,.145,.273,.38,.407,'花岗')
        pane('方挺',xl,0,.552,.118,.14,2.09,'嵌')
    for xx0 in mid(-width/2,width/2,n):
        pane('背板',xx0,0,.754,2.922,.124,1.691,'炭')
        for sg1 in [-1,1]:
            pane('纸面',xx0,sg1*.066,.881,2.68,.008,1.41,'纸')
            pane('主色',xx0,sg1*.074,2.108,2.58,.008,.106,'红印')
            for off in mid(-1.27,1.27,4):
                pane('图块' if off<0 else '图块灰',xx0+off,sg1*.073,1.528,.564,.006,.47,'图青' if off<0 else '花岗')
                for h in [1.355,1.191,1.073]:pane('字行',xx0+off,sg1*.073,h,.49,.006,.041,'台')
            pane('玻璃',xx0,sg1*.11,.829,2.78,.012,1.54,'清')
            for zv in [.794,2.369]:pane('收盖',xx0,sg1*.094,zv,2.78,.064,.035,'肋')
    for si in [-1,1]:
        at=si*(width/2+.36)
        pane('格边柱',at+si*.287,0,.552,.055,.106,2.09,'嵌')
        for z0 in lin(.75,2.52,8):
            pane('格横',at-si*.021,0,z0,.56,.065,.034,'嵌')
        for k in range(7):
            pane('折线',at+si*(.115 if k%2 else -.158),0,.784+k*1.77/7,.042,.065,1.77/7-.034002,'嵌')
    pane('挑檐',0,0,2.642,width+1.47,.47,.103,'炭')
 rotateparts(local,(xx,yy),angle)
 plan['展窗'].append([xx,yy,angle,n])
