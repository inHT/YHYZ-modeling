"""按实景双层白框比例组织三座庭院的柱廊、收边和接楼。"""
for i,z in enumerate(T[:-1],1):
 level(i,z);t=T[i];h=t-.23;under=t-.60
 spans=[]
 for j,(a,b) in enumerate(gaps):
    n='院'+str(j+1)
    centers=lin(a+.39,b-.39,4)
    face=a+(.19 if j==0 else 0.)
    for y in centers:
        post(E+.42,y,z,under,.55,.55,n+'框架柱')
        B(n+'竖白框',E-.078,E+.145,max(face,y-.275),y+.275,z,under,'墙')
    B(n+'梁底横框',E-.078,E+.12,face,b,under,h,'瓷')
    B(n+'板端白框',E-.078,E,face,b,h,t,'瓷')
    for d in [.043,.185]:B(n+'双分层线',E-.117,E-.078,face,b,under+d,under+d+.068,'墙')
    if i in (2,4):
        for y1,y2 in zip(centers,centers[1:]):
            B(n+'双层框腰',E-.078,E+.19,y1+.275,y2-.275,z,z+.33,'墙')
    if i>1:
        fence(n+'RA1',a,b,E+.95,z,'Y',False)
    else:
        # 首层整跨直下院地。主踏步对齐桥口方向，沿庭院一侧的实体矮栏在入口断开。
        k0=2 if j!=1 else 1
        u=centers[k0]+.38;v=centers[k0+1]-.38
        fence(n+'南段',a,u,E+.95,z,'Y')
        fence(n+'北段',v,b,E+.95,z,'Y')
        flight(n+'下院踏步',E-.60,u,v-u,0,.45,3,base=0,col='铺')
        notes.setdefault('院阶',[]).append([u,v])
    # 与教学翼栏板、北墙相接，封闭端柱后侧缝隙。
    B(n+'院角墙',E,E+1.03,a-.4,a,z,h)
    B(n+'栏端返板',E,E+1.03,b,b+1.03,z,z+1.3,'墙')
    B(n+'栏端压条',E,E+1.03,b,b+1.03,z+1.30,z+1.33,'瓷')
    for u,v in zip(centers,centers[1:]):spans.append((u,v))
    for y in centers:B(n+'廊顶横梁',E+.72,D,y-.145,y+.145,under+.05,h,'瓷')
 # 跨翼处留净宽，廊顶沿连续轴线敷设，灯具和暖色木格分片入槽。
 for j,y in enumerate(ay):
    c=13.14
    # T01 自带西半幅压条，另三翼待后续按同一轴接入。
    B('翼端平接'+str(j+1),c,c+.04,y-6.27,y-2.21,z,z+.003,'钢')
    a=S+.3 if not j else y-7.3+.53
    b=N-.3 if j==3 else y+7.3-.53
    for q,r in zip(lin(a,b,3),lin(a,b,3)[1:]):spans.append((q,r))
    for c0 in lin(a,b,3)[1:-1]:B('接翼横梁',E,D,c0-.145,c0+.145,under+.05,h,'瓷')
 for idx,(a,b) in enumerate(sorted(spans)):
    u=a+.145;v=b-.145
    n='廊顶%02d'%idx
    B(n+'托板',E+.72,D,u,v,h-.087,h,'底')
    for x in mid(E+.72,D,25):
        if abs(x-15.885)<.163:continue
        B(n+'条片',x-.033,x+.033,u,v,h-.19,h-.087,'暖')
    B(n+'灯槽',15.765,16.005,u,v,h-.154,h-.087,'影')
    B(n+'面板',15.833,15.937,(u+v)*.5-.68,(u+v)*.5+.68,h-.176,h-.154,'光')
