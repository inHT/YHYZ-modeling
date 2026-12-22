"""独立屋面。与 T01 坡檐相让，塔墙及翼端只做本侧泛水。"""
reset(6)
def clean(q):
 return sh.set_precision(q,.00001)
cutout=rect(A-1,B0+1,-22.17,-20.)
# T01 坡檐低端距板 105 mm，不把女儿墙或金属压顶伸进坡檐。
inset=lambda d:clean(outline.buffer(-d,join_style=2))
parapet=clean((outline-inset(.195))-cutout)
poly('女儿墙',parapet,19.95,20.584,'瓷')
poly('墙顶阴缝',parapet,20.584,20.60,'嵌')
poly('压顶',clean((outline-inset(.222))-cutout),20.60,20.65,'铝')
# 面层与泛水分开。临墙天沟内落口设阻叶篦。
poly('竖泛水',clean((inset(.195)-inset(.237))-cutout),19.95,20.13,'防水')
poly('折边盖',clean((inset(.195)-inset(.259))-cutout),20.13,20.158,'铝')
poly('防水层',inset(.237),19.95,19.976,'防水')
poly('屋面保护层',inset(.518),19.976,20.019,'板')
# 沿内侧设落水篦，按柱位分段。建筑层以下留作内排接驳。
for j in F:
 if j in (2,4,8,11,12,15,16):continue
 L=axes(j,6)
 for s,_ in cols[j][1:-1:3]:
    if j in (0,18) and abs(xyz(j,s,0)[1]-Y)<6:continue
    a,b=xyz(j,s,.377)
    if not (inset(.24)-inset(.514)).contains(Point(a,b).buffer(.123)):continue
    B('落水斗',s-.144,s+.144,.255,.499,19.976,19.984,'暗槽')
    for d0 in [.263,.491]:B('斗边',s-.144,s+.144,d0-.008,d0+.008,19.984,20.007,'铝')
    for dx in mid(-.143,.143,7):
        B('斗篦',s+dx-.009,s+dx+.009,.271,.483,19.984,20.007,'钢')
    plan['排水'].append([j,s,a,b])
reset(6)
jointsX=[]
for x1 in np.arange(-40,52,6.0):
 shape=inset(.558)&rect(x1-.013,x1+.013,-156,-21)
 jointsX.append(shape)
 poly('屋面分区缝',shape,20.019,20.023,'防水')
for y1 in np.arange(-151,-22,6.):
 shape=inset(.558)&rect(-44,53,y1-.013,y1+.013)
 poly('屋面横分格',clean(shape-union_all(jointsX)),20.019,20.023,'防水')
