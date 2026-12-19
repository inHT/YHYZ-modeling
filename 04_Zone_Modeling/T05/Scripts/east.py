"""临路窄窗、退进半开扇、板头菱格和廊侧分间。按原图分区，不标注未经证实的用途。"""
def narrow(n,c,base,opened):
 # 单窗三段，中段悬开。局部剖面从外表面退进 120 mm，留可见内外台。
 a=c-.4;b=c+.4
 cells=[rect(a+.055,b-.055,base+lo,base+hi) for lo,hi in [(.055,.702),(.755,2.117),(2.17,2.945)]]
 patch(n+'框梃',rect(a,b,base,base+3)-union_all(cells),X-.215,X-.12,'铁','X')
 for j,q in enumerate(cells):
    if j!=1:
        patch(n+'玻璃',q,X-.168,X-.16,'窗','X')
        continue
    leaf=q.buffer(-.012,join_style=2);glass=leaf.buffer(-.041,join_style=2)
    if opened:
        # 以顶部外角为轴，准确旋转活动框与玻璃，避免下梃相交。
        ang=radians(14)
        top=base+2.105
        for nm,shape,s,t,cl in [('悬开框',leaf-glass,.187,.139,'铁'),('开扇玻璃',glass,.168,.16,'窗')]:
            patch(n+nm,shape,X-s,X-t,cl,'X')
            key=('T05',g.fl,round(g.datum,4),n+nm,cl)
            pts,fc=g.C[key][-1]
            x,y,h0=np.array(pts).T;x=x-X+.139;h0=h0-top
            a1=X-.139+x*cos(ang)-h0*sin(ang)
            h1=top+x*sin(ang)+h0*cos(ang)
            g.C[key][-1]=(np.array([a1,y,h1]).T.round(6).tolist(),fc)
        for y in (c-.23,c+.23):B(n+'悬窗轴',X-.154,X-.139,y-.04,y+.04,top,top+.012,'钢')
    else:
        patch(n+'内压框',q-glass,X-.196,X-.12,'铁','X')
        patch(n+'窗芯',glass,X-.168,X-.16,'窗','X')
 patch(n+'窗台',Polygon([(X-.12,base),(X+.042,base),(X+.042,base+.025),(X-.12,base+.035)]),a+.003,b-.003,'钢','Y')
 notes['窗'].append([n,c,base,3.])
def lattice(n,c,b):
 # 带暗衬的外装菱格，在板头与上下窗间形成通风屏。
 plate=rect(c-.40,c+.40,b-.445,b+.445);inside=plate.buffer(-.045,join_style=2)
 patch(n+'暗衬',inside,X,X+.019,'影','X')
 patch(n+'外框',plate-inside,X,X+.073,'瓷','X')
 for j,sign in enumerate([1,-1]):
    for off in np.arange(-.72,.73,.212):
        q=LineString([(c+off-1,b-sign),(c+off+1,b+sign)]).buffer(.022,cap_style=2).intersection(inside)
        if q.area>.00001:patch(n+'斜格'+str(j),q,X+.019+.018*j,X+.037+.018*j,'栏','X')
def room(x0,x1,num):
 n='东间%02d'%num
 w=x1-x0;m=(x0+x1)/2
 if w<2.4:
    wall(n+'检修墙',x0,x1,D,.24,z,h,[(m,.84,0,2.13)],'X')
    B(n+'检修门',D+.034,D+.087,m-.42,m+.42,z,z+2.13,'栏')
    B(n+'锁',D+.008,D+.034,m+.292,m+.333,z+.94,z+1.032,'钢')
    B(n+'设备挡墙',I,X,x0,x1,z,h)
    B(n+'排风暗衬',X,X+.018,m-.46,m+.46,z+.32,h-.29,'底')
    for t0 in mid(z+.32,h-.29,34):B(n+'百叶',X+.018,X+.09,m-.46,m+.46,t0-.021,t0+.021,'栏')
    return
 dc=x0+.90; wc=m+.54;ww=min(2.10,w-2.86)
 wall(n+'廊侧分隔',x0,x1,D,.24,z,h,[(dc,1.10,0,2.25),(wc,ww,1.26,1.54)],'X')
 door(n+'DR1',dc,D,z,'X',-1)
 notes['房门'].append([n,dc,z])
 window(n+'廊窗',wc,D,z+1.26,ww,1.54,-1,2,-1,'X',.42)
 wall(n+'廊侧踢脚',x0,x1,D-.025,.025,z,z+.15,[(dc,1.1,0,2.25)],'X','基')
 # 逐跨校核窗带，保留灰白实墙。三联间的服务竖带单独调整。
 step=1.24 if w>5 else 1.14
 offsets=[-step,0,step]
 wall(n+'临路墙',x0,x1,I,.30,z,h,[(m+a,.8,.45,3.) for a in offsets],'X')
 for k0,a in enumerate(offsets):
    narrow(n+'W2_'+str(k0+1),m+a,z+.45,(i*5+num*7+k0*3)%11 in (2,3))
    if i>1:lattice(n+'层间',m+a,z)
 # 轻型外机位按照片间断设置，避开窗扇和雨水管。保留安装座，设备详图后续核定。
 if num in [2,4,7,10] and i in [2,3,4,5] and w>5.15:
    y=x1-.49
    for y1 in [y-.257,y+.257]:
        B(n+'托架',X,X+.43,y1-.023,y1+.023,z+.396,z+.45,'钢')
        B(n+'承脚',X+.08,X+.34,y1-.023,y1+.023,z+.45,z+.504,'铁')
    B(n+'机箱',X+.054,X+.385,y-.352,y+.352,z+.504,z+1.093,'机')
    B(n+'进气口',X+.385,X+.393,y-.297,y+.218,z+.569,z+1.032,'影')
    for k0 in mid(z+.57,z+1.03,12):
        B(n+'机栅',X+.393,X+.405,y-.295,y+.217,k0-.009,k0+.009,'机')
# 桥头两边有独立剪力墙，短梯逐层错台的侧边全数封闭。
zones=[];prevY=ends(0)[1]
for j,(m,w) in enumerate(bridges):
 a=m-w/2;b=m+w/2
 zones.extend([(prevY,a-.20),(b+.20,ends(j+1)[0])]);prevY=ends(j+1)[1]
zones.append((prevY,N-.3))
notes['分间']=[]
for i,z in enumerate(T[:-1],1):
 level(i,z);h=T[i]-.23
 for j,(m,w) in enumerate(bridges):
    for a in [m-w/2-.2,m+w/2]:
        B('短梯隔墙',D,X,a,a+.20,z,h)
        if i>=3:
            # 开敞挑台两肩实墙从楼板顶面起。
            B('挑台侧翼',X,X+.36,a,a+.20,z,h)
            B('台端包边',X,X+.36,a,a+.20,z-.23,z,'瓷')
 num=0
 for lo,hi in zones:
    seq=lin(lo,hi,max(1,round((hi-lo)/5.54)))
    for j,(a,b) in enumerate(zip(seq,seq[1:])):
        num+=1;room(a,b,num)
        if i==1:notes['分间'].append([a,b])
        if j:B('内分隔墙',D+.24,I,a-.08,a+.08,z,h,'瓷')
        # 外墙到走廊的进深通过中间柱和梁分担。
        if hi-lo>3:
            for q0 in ([a+.34,b-.34] if j==0 else [b-.34]):
                post(22.34,q0,z,h-.34,.42,.42,'内柱')
                B('横框梁',D+.24,I,q0-.146,q0+.146,h-.34,h,'墙')
            B('跨间纵梁',22.20,22.48,a+(.486 if not j else .08),b-.486,h-.28,h,'墙')
