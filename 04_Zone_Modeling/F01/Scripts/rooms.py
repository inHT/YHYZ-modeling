"""墙线、两端附房、沿路柱廊、北端通场门和独立升降联系。"""
def facade(no,x,y,z,w,h,sg=-1,door=False,wide=False):
    # 洞口真实内退，外侧为有坡度的压口及窗台，内侧玻璃与压条分层。
    code=('DR2' if door else 'W1')+no
    def plane(name,shape,t,b,c):panel(code+name,shape,x-sg*t,x-sg*b,c)
    a=y-w/2;b=y+w/2
    head=z+h;out=rect(a,b,z,head)
    front=.108;deep=.207
    rail=head-(.435 if not wide else .54)
    gap=rect(a+.066,b-.066,z+(.0 if door else .064),rail-.064)
    top=rect(a+.066,b-.066,rail,head-.066)
    plane('框料',out-top-gap,front,deep,'铁')
    def light(q,num,high):
        left,low,right,up=q.bounds
        ribs=lin(left,right,num)
        for t in ribs[1:-1]:plane('中梃',rect(t-.028,t+.028,low,up),front+.009,deep-.006,'铁')
        for i,(l,o) in enumerate(zip(ribs,ribs[1:])):
            pane=rect(l+(.028 if i else 0),o-(.028 if i+1<num else 0),low,up)
            pane2=pane.buffer(-.019,join_style=2)
            plane('压条',pane-pane2,.122,.171,'影')
            plane('高窗' if high else '玻璃',pane2,.15,.164,'窗')
    light(top,2 if w>1.6 else 1,True)
    if not door:
        plan['窗口'].append([no,x,y,z,w,h,sg])
        light(gap,4 if w>=2.66 else 3 if w>=2 else 2,False)
        B(code+'外窗台',min(x+sg*.048,x-sg*.108),max(x+sg*.048,x-sg*.108),a,b,z,z+.038,'陶')
        B(code+'内窗板',min(x-sg*.207,x-sg*.33),max(x-sg*.207,x-sg*.33),a,b,z,z+.042,'瓷')
        return
    plan['门'].append([no,x,y,z,w,h,sg])
    for st in [-1,1]:
        l,rh=sorted([y+st*.004,y+st*(w/2-.07)])
        leaf=rect(l,rh,z+.008,rail-.068)
        inner=leaf.buffer(-.092,join_style=2)
        plane('门扇边框',leaf-inner,.126,.184,'铁')
        plane('门芯',inner,.136,.177,'窗' if wide else '墨')
        pole(code+'拉手',x-sg*.057,y+st*.113,z+.85,z+1.42,.016,'钢',16)
        for dz in [.905,1.365]:
            span(code+'支架',(x-sg*.057,y+st*.113,z+dz),(x-sg*.136,y+st*.113,z+dz),.011,'钢')
        for dz in [.22,1.14,2.0]:
            pole(code+'合页',x-sg*.100,y+st*(w/2-.052),z+dz,z+dz+.112,.011,'钢',12)
            plate=sorted([y+st*(w/2-.052),y+st*(w/2-.126)])
            plane('铰接翼',rect(plate[0],plate[1],z+dz+.011,z+dz+.102),.098,.108,'轨')
            plate0=sorted([y+st*(w/2-.075),y+st*(w/2-.126)])
            plane('铰接衬',rect(plate0[0],plate0[1],z+dz+.011,z+dz+.102),.108,.126,'轨')
    plane('门下槛',rect(a+.066,b-.066,z,z+.008),.104,.223,'钢')
def louver(n,a,b,x,z,h,axis='Y'):
    shape=rect(a,b,z,z+h)
    ring(n+'外框',shape,x+.026,x+.183,.047,'铁',axis)
    panel(n+'内网',shape.buffer(-.047,join_style=2),x+.158,x+.171,'底',axis)
    for f in mid(z+.047,z+h-.047,10):
        panel(n+'斜百叶',rect(a+.047,b-.047,f-.021,f+.021),x+.037,x+.158,'轨',axis)
level('RD',.45)
# 沿用原底板尺寸，南侧坡道局部开槽。西侧门前三步与既有桥墩分开，收边截到道路外侧线。
cuts=[S,-10.6,-3.7,J,12.82,22.44,31.74,55.82,65.94,75.32,K,87.83,98.65,N]
centers=[-14.70,-7.18,-.725,6.139,16.13,23.858,41.577,59.296,70.47,77.015,None,94.734,102.15]
for i,y in enumerate(cuts):
    a=0 if i==0 else .12
    t=.3 if i==0 else .24
    if y==N:a=.3;t=.3
    south=y-a;north=y-a+t
    if y==J:south=J-.24;north=J
    if y==K:south=K;north=K+.24
    long=y<=J or y>=K
    end=H if long else D
    u=A
    if i in [6,7]:u=A
    if i in (0,len(cuts)-1):
        vent=(45.85,1.75,2.25,1.02)
        wall('端面实墙',u,end,south,t,.45,4.85,[vent])
        louver('端墙',44.975,46.725,south,2.7,1.02)
    elif y in (K,87.83):
        # 通场槽底与实墙各占一侧。
        B('通道内壁',u,end,south,north,.45,4.85)
    else:B('附房隔墙',u,end,south,north,.45,4.85,'瓷')
    plan['隔墙'].append([u,end,south,north])
# 厚墙落在当层底板，中央三开间作为店面，独立门头不填未经确认的招牌。
for j,(u,v,dr) in enumerate(zip(cuts,cuts[1:],centers)):
    y0=u+(.3 if u==S else .12);y1=v-(.30 if v==N else .12)
    if u==J:y0=J
    if v==J:y1=J-.24
    if v==K:y1=K
    if u==K:y0=K+.24
    no='%02d'%(j+1)
    wallx=36.93 if j==6 else A
    windows=[];holes=[]
    if j==10:
        # 北侧贯通通道，西端在两柱间，东端落至跑道边标高。
        holes=[(85.88,2.54,0,3.4)]
    elif j==6:
        windows=[(35.95,3.85,2.48),(46.3,3.78,2.48),(51.72,3.7,2.48)]
        for t in [41.577]:
            holes.append((t,2.34,0,3.12));facade(no,wallx,t,.45,2.34,3.12,door=True,wide=True)
        for t in [32.28,37.85,44.53,50.08,55.29]:
            trim('门廊柱',35.34,t,.45,.5,.5,4.4,'墙')
            B('柱脚',35.066,35.09,t-.252,t+.252,.45,.63,'基')
            trim('门廊壁灯',35.054,t,2.87,.072,.226,.158,'铁')
            trim('门廊壁灯底',35.054,t,2.835,.058,.201,.035,'光')
        B('门楣底',36.827,wallx,y0+.32,y1-.32,3.66,4.41,'砂')
        for l,h in [(32.27,33.85),(40.32,42.84),(53.81,55.22)]:
            for t in mid(l,h,round((h-l)/.073)):trim('门头竖格',36.787,t,3.66,.08,.042,.75,'木')
        B('灯槽',36.73,36.827,y0+.32,y1-.32,4.41,4.47,'铁')
        for l,h in [(32.98,37.15),(38.55,43.85),(45.2,49.32),(50.81,54.64)]:
            B('柱廊线灯',35.88,36.01,l,h,4.795,4.85,'光')
    else:
        holes=[(dr,2.1,0,2.88)]
        if j==2:
            facade(no,wallx,dr,.015,2.1,3.315,door=True)
        else:facade(no,wallx,dr,.45,2.1,2.88,door=True)
        for l,h in [(y0+.39,dr-1.52),(dr+1.52,y1-.39)]:
            if h-l>=1.43:windows.append(((l+h)/2,min(2.70,h-l-.06),2.1))
        if j in (3,7,8,9):
            B('门头暗槽',34.954,A,dr-.498,dr+.498,3.51,3.626,'铁')
            B('门头灯',34.94,34.954,dr-.47,dr+.47,3.53,3.59,'光')
    for k,(t,w,h) in enumerate(windows):
        sill=.64 if j==6 else .90
        holes.append((t,w,sill,h))
        facade(no+'_'+str(k),wallx,t,.45+sill,w,h)
    wall('路侧外墙'+no,y0,y1,wallx,.30,.45,4.85,holes,'X')
    # 门口梯级与浅槽防滑线。
    if dr is not None and j!=2:
        gap=1.25 if j!=6 else 1.89
        flight('路侧踏步',34.44,dr-gap,2*gap,0,.45,3,.3,base=0,col='阶')
        for ii in range(2):
            B('踏步条',34.476+.3*ii,34.511+.3*ii,dr-gap+.03,dr+gap-.03,(ii+1)*.15,(ii+1)*.15+.003,'影')
    if j==10:
        flight('路侧踏步',34.44,85.168,1.424,0,.45,3,.3,base=0,col='阶')
    if j in (0,1,2,10,11,12):continue
    B('附房后墙',D-.3,D,y0,y1,.45,4.85)
    B('后墙踢脚',D-.326,D-.30,y0,y1,.45,.588,'陶')
    for t in mid(y0,y1,max(1,round((y1-y0)/4.8))):
        trim('附房灯座',(wallx+D)/2,t,4.79,.21,1.26,.06,'瓷')
        trim('附房灯罩',(wallx+D)/2,t,4.776,.16,1.2,.014,'光')
    for t in [y0,y1-.26]:B('下挂梁',wallx+.30,D-.3,t,t+.26,4.52,4.85,'墙')
# 跑道一侧两端附房。北端保留通场口，踏面由 0.45 逐渐落回路面。
level('EN',.45)
for j,(l,h) in enumerate([(S,J),(K,N)]):
    if j==0:prism('南附房底板',rect(D,H,l,h)-rect(D,41.86,-1.775,.325),0,.45,'板')
    else:
        B('北附房底板',D,H,l,K+.24,0,.45,'板')
        B('北附房底板',D,H,87.71,h,0,.45,'板')
        B('通场底板',D,41.36,K+.24,87.71,0,.45,'板')
        prism('通场斜道',rect(41.36,49.19,K+.24,87.71),0,lambda x,y:.012+(49.19-x)*(.438/7.83),'阶')
        B('场边落地',49.19,H,K+.24,87.71,0,.012,'阶')
        for y in [K+.24,87.52]:
            prism('通场反边',rect(41.36,49.19,y,y+.19),lambda x,t:.012+(49.19-x)*(.438/7.83),.55,'墙')
            B('通场边脚',D,41.36,y,y+.19,.45,.55,'墙')
            B('通场边脚',49.19,H,y,y+.19,.012,.55,'墙')
        for x in mid(40.4,49.85,4):trim('通场灯',x,85.87,4.77,.14,1.36,.08,'光')
    B('端房承台',D,H,l,h,4.85,5.51,'板')
    B('端台防水面',D,H,l,h,5.51,5.65,'台')
    for t in mid(l+.65,h-.65,5):
        B('板缝',D+.33,H-.375,t-.012,t+.012,5.65,5.653,'嵌')
    B('场面明檐',H,H+.056,l,h,5.29,5.49,'瓷')
    B('场面滴水',H,H+.051,l,h,5.24,5.29,'缝')
for j,cy in [(0,[-17.67,-14.42,-11.96]),(1,[-6.85]),(2,[-1.16]),(11,[89.27,94.36,97.13]),(12,[101.72,105.36])]:
    lo=cuts[j]+(.3 if j==0 else .12);hi=cuts[j+1]-(.3 if j==12 else .12)
    if j==2:hi=J-.24
    openings=[]
    for k,t in enumerate(cy):
        w=1.52 if t not in [-11.96,97.13] else 1.42
        openings.append((t,w,.88,2.28))
        facade('场'+str(j)+'_'+str(k),H,t,1.33,w,2.28,1)
    if j in (1,11):
        t=-4.96 if j==1 else 91.9
        openings.append((t,.94,2.82,.77));louver('场侧',t-.47,t+.47,H-.30,3.27,.77,'X')
    wall('东立面'+str(j),lo,hi,H-.3,.3,.45,4.85,openings,'X')
    for t in mid(lo,hi,max(1,round((hi-lo)/3.6))):
        for x in (38.12,46.62):trim('房顶灯',x,t,4.78,.16,1.28,.07,'光')
    if j!=2:
        B('纵承梁',D-.18,D+.18,lo,hi,4.43,4.85,'瓷')
        for t in [lo+.19,hi-.19]:
            trim('附房柱',D,t,.45,.36,.38,3.98,'墙')
B('通场过梁',H-.35,H,K+.24,87.71,3.79,4.85,'墙')
# 升降联系，外壳落位在南端附房既有实墙内侧，平台开井在扩展板内单独扣除。
level('LF',.45)
prism('附房底板',rect(A,D,S,N)-rect(A-.01,D+.01,-1.775,.325),0,.45,'板')
for t in [-1.775,.259]:
    B('坡道边垛',35.35,41.86,t,t+.066,.4502,.588,'轨')
    for x in [35.453,37.62,39.74,41.75]:
        z=.015+.435*(x-35.59)/6.27
        pole('坡道扶手柱',x,t+.033,.588,z+.96,.019,'钢',14)
    span('坡道扶手',(35.453,t+.033,.015+.435*(35.453-35.59)/6.27+.96),(41.75,t+.033,.015+.435*(41.75-35.59)/6.27+.96),.026,'钢',16)
B('入门平段',A,35.59,-1.775,.325,0,.015,'阶')
prism('入口坡道',rect(35.59,41.86,-1.775,.325),0,lambda x,y:.015+.435*(x-35.59)/6.27,'阶')
for y in [-1.775,.259]:
    B('平段侧板',35.34,35.59,y,y+.066,.015,.4502,'瓷')
    prism('坡道侧板',rect(35.59,41.86,y,y+.066),lambda x,y:.015+.435*(x-35.59)/6.27,.4502,'瓷')
shape=rect(43.6700,46.4200,-2.15,.70)
void=rect(43.8700,46.2200,-1.95,.50)
for key in list(g.C):
    if key[3] in ('端房承台','端台防水面'):
        verts,faces=g.C[key].pop(0)
        z=min(v[2] for v in verts);zt=max(v[2] for v in verts)
        prism(key[3],rect(D,H,S,J)-shape,z,zt,key[4])
for key in list(g.C):
    if key[3]=='板缝':
        g.C[key]=[o for o in g.C[key] if not -2.17<o[0][0][1]<.72]
for q,z in enumerate([.45,5.65]):
    h=5.65 if q==0 else 8.805
    wall('井口前墙',-2.15,.70,43.6700,.20,z,h,[(-.725,1.42,0,2.42)],'X')
    prism('井身',rect(43.8700,46.4200,-2.15,.70)-void,z,h,'瓷')
    for t in [-1.435,-.075]:B('升降门框',43.6400,43.8700,t,t+.06,z,z+2.42,'轨')
    B('升降门框',43.6400,43.8700,-1.375,-.075,z+2.30,z+2.42,'轨')
    for a1,a2 in [(-1.375,-.728),(-.722,-.075)]:B('升降门扇',43.7700,43.8200,a1,a2,z,z+2.30,'饰')
    B('升降门封',43.8200,43.8700,-.728,-.722,z,z+2.30,'底')
    trim('呼梯盒',43.6470,.254,z+.96,.046,.13,.28,'铁')
    trim('呼梯盒灯',43.6200,.254,z+1.07,.008,.063,.063,'光')
    B('层显',43.6320,43.6700,-.95,-.50,z+2.55,z+2.68,'铁')
    B('层显灯',43.6200,43.6320,-.82,-.62,z+2.59,z+2.63,'金')
B('升降顶板',43.5800,46.5100,-2.24,.79,8.805,8.975,'顶')
B('升降封檐',43.5700,46.5200,-2.25,.80,8.975,9.03,'铁')
