"""用扶手中线检查全部临空边。去除原有实柱及扶手覆盖后，按实际缺段补角。"""
plan['收角']=[]
for j in F:
 L=frame(j)[3];l,r0=joints(j)
 st=.14 if j==0 else .212 if j in (2,6,10) else 0
 en=.14 if j==18 else .212 if j in (4,8) else 0
 cover=union_all([rect(a,b,0,.72) for a,b in bays[j] if b-a>=.135]+[rect(t-h/2,t+h/2,0,.72) for t,h in cols[j]])
 # 双柱间以折弯金属收角，转折按等距斜切，窄缝连续封闭。
 q=band(j,.365,.481)-cover
 for idx,sh0 in enumerate(get_parts(q)):
    if sh0.area<.000001:continue
    m0=.423;u1=sh0.intersection(LineString([(-3,m0),(L+3,m0)]))
    if u1.length<.003:continue
    s0=u1.centroid.x
    plan['收角'].append([j,idx,s0,u1.length,*xyz(j,s0,m0)])

    for floor0 in range(2,6):
        axes(j,floor0);h=T[floor0-1]
        poly('转角封边'+fmt(j),sh0,h,h+3.32,'肋')
        if j==0 and s0<1 or j==18 and s0>30:
            # T01 口柱竖框距板边八十五毫米。留出 T01 檐条，沿本侧回折。
            x0,x1=sorted([0,.14] if j==0 else [L-.14,L])
            B('接教学端补口'+fmt(j),x0,x1,.365,.481,h,h+3.30,'肋')
            B('接教学折边'+fmt(j),.006 if j==0 else L-.08,.08 if j==0 else L-.006,-.085,.365,h,h+3.30,'肋')
        if j==0 and s0>28:
            B('首翼接墙折边',L-.10,L,.212,.365,h,h+3.32,'肋')
