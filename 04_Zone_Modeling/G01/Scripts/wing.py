"""一侧斜翼。门头两侧连续折墙，通道面玻璃、上部木格、内院退口和屋面排水。"""
level('RW',0)
inner=outer.buffer(-.39,join_style=2)
wall=outer.buffer(-.064,join_style=2)-inner
gate=rect(19.45,21.55,4.16,4.79)
wnd=rect(9.02,9.6,-1.56,3.12)
# 原门柱贯通到梁底，分层板与柱精确扣合。
prism('原柱开孔台基',outer-seat,0,.45,'基')
prism('侧房地面',inner-seat,.45,.452,'浅石')
prism('侧房下墙',wall-gate-wnd,.45,3.15,'墙')
prism('门过梁',wall-wnd,3.15,3.59,'墙')
prism('上部围护',wall,3.59,12.05,'墙')
prism('下层吊顶',inner-seat,3.86,4.055,'板')
prism('联系楼板',inner-seat,6.95,7.2,'板')
prism('高位封板',outer.buffer(-.064,join_style=2),12.05,12.25,'板')
prism('柱承横梁',rect(9.54,12.24,-2.67,3.1),7.2,7.61,'梁')
# 四面板块与折角。板缝有实体后衬，每面逐行扣除实际洞口。
faceband=outer-outer.buffer(-.064,join_style=2)
corners=np.array(outer.exterior.coords)[:-1];inpts=np.array(outer.buffer(-.064,join_style=2).exterior.coords)[:-1]
vinner=[inpts[np.argmin(np.linalg.norm(inpts-t,axis=1))] for t in corners]
# 进深受保护的门厅侧，开口及上格栅分别填充。
for ix,(title,pitch) in enumerate([('正面',4),('折面',7),('外侧',7),('内院',11),('过道',5)]):
 p1=corners[ix];p2=corners[(ix+1)%5];a1=vinner[ix];a2=vinner[(ix+1)%5]
 vec=p2-p1;unitvec=vec/np.linalg.norm(vec)
 cuts=lin(0,np.linalg.norm(vec),pitch)
 if ix==4:cuts=[0,1.31,2.79,4.41,6.43,7.77]
 for ix2,(x1,x2) in enumerate(zip(cuts,cuts[1:])):
    # 转角留密拼斜接，板边为 8 mm 暗缝。
    aa=p1 if not ix2 else p1+(x1+.004)*unitvec
    ab=p2 if ix2==pitch-1 else p1+(x2-.004)*unitvec
    da=a1 if not ix2 else aa+np.array([-unitvec[1],unitvec[0]])*.064
    db=a2 if ix2==pitch-1 else ab+np.array([-unitvec[1],unitvec[0]])*.064
    shape=Polygon([aa,ab,db,da])
    zcuts=[.45]+[.45+i*.70 for i in range(1,18)]
    for k,(u1,u2) in enumerate(zip(zcuts,zcuts[1:])):
        use=shape
        if ix==3 and u1<3.15:use=shape-gate
        if ix==4 and u1<7.2:use=shape-wnd
        # 对门楣与止口所在两块做整板分割。
        if ix==3 and u1<3.15<u2:prism('门上补板',shape&gate,3.15,u2-.004,'面')
        if ix==4 and u1<7.2<u2:prism('格栅上补板',shape&wnd,7.2,u2-.004,'面')
        if use.area>.0001:
            low=u1+.004;hi=u2-.004
            if k in (13,15):low+=.045
            prism('%s%02d板组'%(title,ix2+1),use,low,hi,'面')
            pt=use.representative_point();plan['侧板'].append([ix,ix2,pt.x,pt.y,(hi+low)/2])
# 分缝后衬由墙体可见。压顶下皮与檐带相接。
prism('立面眉线',faceband,12.35,12.39,'钢')
level('RG',.45)
# 玻璃窗榫接于侧洞，深框四格、上亮及小翻窗压条。
wy0,wy1=-1.56,3.12
panel('过道下槛',rect(wy0,wy1,.45,.57),9.185,9.54,'机')
ring('落地窗外框',rect(wy0,wy1,.57,3.59),9.216,9.382,.078,'炭')
ycuts=lin(wy0+.078,wy1-.078,4)
for yy in ycuts[1:-1]:B('竖挺',9.216,9.36,yy-.032,yy+.032,.648,3.512,'炭')
for ii,(y0,y1) in enumerate(zip(ycuts,ycuts[1:])):
 y0+=.032 if ii else 0;y1-=.032 if ii!=3 else 0
 B('窗腰横档',9.221,9.35,y0,y1,2.48,2.555,'炭')
 for m,(za,zb) in enumerate([(.648,2.48),(2.555,3.512)]):
    ring('窗内压条',rect(y0,y1,za,zb),9.263,9.302,.024,'铁')
    B('玻璃%02d'%ii,9.279,9.297,y0+.024,y1-.024,za+.024,zb-.024,'雾玻')
    plan['内窗'].append([ii,(y0+y1)/2,(za+zb)/2,9.279])
# 内侧墙上方木格栅，与 T06 隔片体系同色。
B('木格背衬',9.188,9.214,wy0,wy1,3.59,7.2,'棕')
for z0 in [3.59,7.133]:B('木格包边',9.044,9.188,wy0,wy1,z0,z0+.067,'橡木')
for k,yy in enumerate(mid(wy0,wy1,29)):trim('木格片%02d'%k,9.116,yy,3.657,.144,.068,3.476,'暖木' if k%4 else '橡木')
# 后向双扇门。门框、门芯、踢脚和上亮分件。
B('门槛',19.45,21.55,4.26,4.65,.45,.466,'钢')
for x in [19.49,21.51]:trim('门口边框',x,4.486,.466,.08,.164,2.684,'炭')
for z0 in [2.708,3.07]:B('门上横档',19.53,21.47,4.404,4.568,z0,z0+.08,'炭')
B('门上亮',19.53,21.47,4.465,4.484,2.788,3.07,'窗')
for ii,x in enumerate([20.015,20.985]):
 tag='后门%d'%ii
 ring(tag+'扇框',rect(x-.485,x+.485,.466,2.708),4.453,4.539,.078,'炭','Y')
 B(tag+'护脚',x-.407,x+.407,4.466,4.52,.544,.827,'机')
 B(tag+'玻璃',x-.407,x+.407,4.482,4.499,.827,2.63,'雾玻')
 xh=x+(.346 if not ii else -.346)
 for zz in [1.33,1.88]:rod('门把座',(xh,4.499,zz),(xh,4.618,zz),.02,'钢')
 pole('门把',xh,4.618,1.27,1.94,.018)
 plan['后门'].append([x,4.499,1.72])
# 门卫内部分隔与观察工作台。暗侧为后勤间，保留互通口。
for y0,y1 in [(-3.3,-.18),(1.14,4.26)]:prism('内隔',rect(15.82,16,y0,y1)&inner,.452,3.86,'墙')
B('内隔过梁',15.82,16,-.18,1.14,2.84,3.86,'墙')
for y in [-1.15,1.34]:trim('台柜',11.86,y,.452,.655,.56,.755,'木')
trim('工作面',11.86,.16,1.207,.85,3.4,.058,'暖')
for x in (12.52,19.8,22.6):trim('室内灯',x,.2,3.807,.15,2.1,.053,'光')
level('RT',12.25)
# 檐口、压顶、屋面缓坡与天沟。排水在后侧低点引下。
rim=outer.buffer(-.251,join_style=2)
prism('屋面压边',outer.buffer(-.064,join_style=2)-rim,12.25,12.47,'板')
prism('通长照明带',faceband,12.39,12.458,'暖光')
prism('板顶包口',faceband,12.458,12.47,'面')
prism('斜翼压顶',outer.buffer(.055,join_style=2)-rim.buffer(-.04,join_style=2),12.47,12.6,'面')
prism('屋面找坡',rim,12.25,lambda x,y:12.29+.012*(4.4-y),'浅灰')
ch=rect(9.56,24.56,4.08,4.37)
prism('集水沟',ch,lambda x,y:12.29+.012*(4.4-y),12.307,'嵌')
for y1 in (4.08,4.35):B('集水沟沿',9.56,24.56,y1,y1+.02,12.307,12.355,'铁')
pole('雨水斗',23.84,4.23,12.307,12.332,.109,'槽')
for m in range(-3,4):trim('雨水格栅',23.84+.025*m,4.23,12.332,.009,.174,.007,'钢')
pole('后立管',23.84,4.79,.174,12.24,.066,'炭')
pole('雨水脚',23.84,4.79,0,.174,.11,'基')
rod('出水弯',(23.84,4.65,12.2),(23.84,4.79,12.2),.062,'炭')
for z0 in [1.1,4.25,7.25,10.41]:
 trim('雨水支托',23.84,4.683,z0,.043,.066,.04,'嵌')
 prism('雨水管箍',Point(23.84,4.79).buffer(.074,quad_segs=6)-Point(23.84,4.79).buffer(.066,quad_segs=6),z0-.005,z0+.046,'钢')
