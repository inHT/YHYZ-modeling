"""东侧四座封闭梯，套用已验收的 T01 v03 西梯剖面，平面旋转负九十度后装入各翼。"""
cores=[-18.98,20.44,58.4,97.82]
notes['东梯']=cores
def ends(j):return (-20.87 if not j else cores[j]-2.09,cores[j]+2.09)
# 门厅墙只占本梯段，不带入 T01 教室旁补墙。首座南面由整片通风山墙收口。
take='梯间中墙 层厅墙裙 层厅压边 北上梯段 南返梯段 贴窗半层平台 平台承梁 北行墙裙 北行压边 南返墙裙 南返压边 平台墙裙 平台压边 北行木扶手 北行扶手托 北行短撑 南返木扶手 南返扶手托 南返短撑 梯级防滑纹 梯间窄框 梯间框芯 内墙裙接长 压边接长 首层梯下封墙 顶层井口封墙'.split()
for i,z in enumerate(T[:-1],1):
 level(i,z);h=T[i]-.23
 plate=rect(E,X,S,N)
 if i==2:
    for m,w in bridges:plate-=rect(22.86,X+.1,m-w/2,m+w/2)
 for j,cy in enumerate(cores):
    tag='东梯'+str(j+1)
    l,r=ends(j)
    for q,f,z0,n,col,solids in db:
        if f!=g.fl or not (n in take or n.startswith(('居中门','上行门','下行门'))):continue
        new=tag+n.replace('北行','东行').replace('北上','东上').replace('南返','西返')
        notes['复用'][new]=n
        for pts,faces in solids:
            u,v,t=np.array(pts).T
            a=np.stack((D+16.05+v,cy-44.94-u,t),axis=1).round(6)
            if j==0 and i==1 and n in ['层厅墙裙','层厅压边','内墙裙接长','压边接长'] and a[0,1]<cy:continue
            g.C['T05',g.fl,round(z,4),new,col].append((a.tolist(),faces))
    spans=[(cy-.99,1.8,0,2.36),(cy+.99,1.8,0,2.36)] if i==1 else [(cy,1.8,0,2.36)]
    if j==0 and i==1:
        # 门洞左侧到南山墙，切形越界 10 mm，防止边界浮点数残留零面积薄片。
        spans[0]=(cy-.995,1.81,0,2.36)
    wall(tag+'廊墙',l,r,D,.30,z,h,spans,'X')
    wall(tag+'踢脚',l,r,D-.025,.025,z,z+.15,spans,'X','基')
    if j:B(tag+'南侧墙',D+.30,I,l,l+.20,z,h)
    B(tag+'北侧墙',D+.30,I,r-.20,r,z,h)
    if i>1:plate-=rect(21.01,X+.1,cy-1.89,cy+1.89)
 if i>1:slab('楼板',plate,z,.23,'石')
# 半层的窗跨过标准层带，墙脚与楼板的旧洞同时重开。
level(1,.45)
for j,cy in enumerate(cores):
 tag='东梯'+str(j+1)
 hole=[]
 for a in (-1.16,0,1.16):
    hole.append((cy+a,.8,.40,1.45))
    for z in T[:4]:hole.append((cy+a,.80,z+1.95+.74-.45,2.72))
 wall(tag+'东窗墙',cy-1.89,cy+1.89,I,.30,.45,19.72,hole,'X')
 for idx,z in enumerate(T[:-1],1):
    level(idx,z)
    for k0,a in enumerate((-1.16,0,1.16)):
        b=.85 if idx==1 else z-1.21
        ht=1.45 if idx==1 else 2.72
        window(tag+'半层W2',cy+a,X,b,.80,ht,1,1,-1,'X',.44 if idx==1 else .69)
        notes['窗'].append([tag+'半层W2',cy+a,b,ht])
    if j:B(tag+'窗墙南垛',I,X,cy-2.09,cy-1.89,z,T[idx]-.23)
    B(tag+'窗墙北垛',I,X,cy+1.89,cy+2.09,z,T[idx]-.23)
 level(1,.45)
