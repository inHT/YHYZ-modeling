"""门口范围。沿原 G02 场地顶面接出，保留前庭控制面。"""
level('AP',0)
# 门下净宽 18.30，侧边各留 2.55。中心车道宽 13.20。
B('街前承板',-23.48,23.48,-17,-7,-.26,0,'基')
h=.028
B('行车道',-6.6,6.6,-17,6,0,h,'台')
B('入校顺坡',-9.15,9.15,6,6.6,0,lambda x,y:.028-.045*(y-6),'中石')
B('临街顺坡',-23.48,23.48,-17.55,-17,-.012,lambda x,y:.028+.05*(y+17),'边')
rng=random.Random(452)
def pave(name,shape,origin,dx,dy,angle):
 u,v=origin
 rot=affinity.rotate(shape,-angle,origin=origin)
 x1,y1,x2,y2=rot.bounds
 for j in range(floor((y1-v)/dy),ceil((y2-v)/dy)):
    for k in range(floor((x1-u)/dx),ceil((x2-u)/dx)):
        piece=rect(u+k*dx,u+(k+1)*dx,v+j*dy,v+(j+1)*dy)&rot
        if piece.area<.003:continue
        part=affinity.rotate(piece.buffer(-.003,join_style=2),angle,origin=origin)
        if part.area<.002:continue
        c=rng.choice(['灰砖','暖砖','灰砖','米砖','灰砖','深砖','灰砖'])
        prism(name+c,part,.018,h,c);q=part.representative_point()
        plan['铺装'].append([q.x,q.y])
for sg in [-1,1]:
 def side(shape):return affinity.scale(shape,sg,1,origin=(0,0))
 shape=union_all([rect(6.6,23.48,-17,-7),rect(6.6,A,-7,6),rect(A,23.48,-7,front)-outer])
 prism('灰缝层',side(shape),0,.018,'砂缝')
 prism('侧缘',side(rect(6.6,6.77,-17,6)),.018,h,'浅石')
 prism('边沟',side(rect(6.77,6.94,-17,6)),.018,.022,'槽')
 for a0 in [6.77,6.92]:prism('边沟框',side(rect(a0,a0+.02,-17,6)),.022,h,'钢')
 for yl in mid(-17,6,184):trim('排水条',sg*6.855,yl,.022,.13,.079,.006,'嵌')
 bands=union_all([rect(6.94,23.48,v-.06,v+.06) for v in [-16.55,-13.55,-10.55,-7.55]]+[rect(x-.06,x+.06,-16.55,-7.55) for x in [7.4,11.65,15.9,20.15,23.25]])
 prism('铺石分格带',side(bands),.018,h,'边')
 deck=shape-rect(6.6,6.94,-17,6)-bands
 pave('斜铺',side(deck & rect(6.94,23.48,-17,-10.55)),(sg*7.4,-13.55),.661,.661,sg*45)
 pave('正铺',side(deck & rect(6.94,23.48,-10.55,6)),(sg*6.94,-7.55),.85,.75,0)
