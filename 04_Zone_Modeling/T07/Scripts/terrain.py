"""沿建筑边线做周边检修带和线性排水。分仓铺砌，测算每种覆盖面的面积，平面不重复。"""
rng=random.Random(799+j)
def clean(P):
 return sh.set_precision(P,0.00001,mode='valid_output').simplify(.00005)
def addlayer(tag,shape,z0,z1,c):
 for geom in get_parts(shape):
    if geom.geom_type=='Polygon' and geom.area>.00001:
        prism(tag,geom,z0,z1,c)
# 全区承托，真实预留下沉洞口。
substrate=frame-cuts
addlayer('院地承板',substrate,-.16,-.102,'基')
inner=frame.buffer(-.96,join_style=2)
edgebase=frame-inner
# 南北边沟距墙 .815 m，避让现有 0.60 m 踏步与 0.47 m 落管中心线。
channels=[];gates=[]
for yy in (l+.815,h-.815):
    x0=a+1.05;x1=bx-1.05
    gutter=rect(x0,x1,yy-.07,yy+.07);channels.append(gutter)
    plan['边沟'].append([j,x0,x1,yy])
    B('沟底深槽',x0,x1,yy-.07,yy+.07,-.102,-.086,'槽')
    for sign in [-1,1]:
        u,v=sorted([yy+.07*sign,yy+.055*sign])
        B('沟肩角钢',x0,x1,u,v,-.086,0,'嵌')
        u,v=sorted([yy+.055*sign,yy+.0045*sign])
        B('槽盖压边',x0,x1,u,v,-.023,0,'铁')
    n=round((x1-x0)/.6)
    for ii,x in enumerate(mid(x0,x1,n)):
        B('不锈钢桥片',x-.009,x+.009,yy-.055,yy+.055,-.04,-.023,'钢')
        if abs(x-Xn)<2.65 and yy>ym:
            for dx in np.arange(-.26,.266,.036):B('踏步口细篦',x+dx-.008,x+dx+.008,yy-.0045,yy+.0045,-.023,0,'钢')
        elif ii%n in (3,n//2,n-4):
            for dx in np.arange(-.105,.110,.030):B('边沟清扫篦',x+dx-.006,x+dx+.006,yy-.0045,yy+.0045,-.023,0,'嵌')
channel=union_all(channels)
# 草地与硬地互补。平面软转角处用窄石条分开花池和铺装。
lawn=clean((lawn&inner)-cuts)
if j==3:
 # 北院绕行汀步，实心石板拥有单独基座
 for i,o in enumerate(patio):
    assert lawn.buffer(.001).covers(o),(i,o.bounds,lawn.intersection(o).area)
    B('汀步%02d基座'%i,o.bounds[0]+.09,o.bounds[2]-.09,o.bounds[1]+.06,o.bounds[3]-.06,-.102,-.052,'基')
    prism('汀步%02d整石'%i,o,-.052,.008,'浅石')
    plan['节点'].append([j,'汀步',o.centroid.x,o.centroid.y,.008])
# 草边 9 cm 收口。转角泛水石与踏步口各自收边。
rim=clean((lawn.buffer(.090,quad_segs=4,join_style=2,mitre_limit=1.6)-lawn)&inner)
hard=clean(inner-(lawn|rim|cuts))
glines=clean(union_all(grooves)&hard)
hard=clean(hard-glines)
pitshapes=[]
for i,(x,y) in enumerate(trees):
 disk=Point(x,y).buffer(.57,quad_segs=14)
 assert lawn.contains(disk),(x,y,'树池越界',round(lawn.intersection(disk).area,2))
 pitshapes.append(disk)
 addlayer('树穴%02d护圈'%i,disk-disk.buffer(-.036),-.102,.009,'嵌')
 addlayer('树穴%02d覆盖层'%i,disk.buffer(-.036),-.102,-.012,'树皮')
 plan['树池'].append([j,x,y,.57])
grass=clean(lawn-union_all(patio+pitshapes))
addlayer('种植面',grass,-.102,0,'草')
addlayer('草坪灰石镶边',rim,-.102,0,'裙')
addlayer('中轴导向嵌带',glines,-.102,0,'中石')
addlayer('墙脚通边石',edgebase-channel,-.102,0,'浅石')
addlayer('铺地透水找平层',hard,-.102,-.034,'砂缝')
# 按 M11 的 900×600 分仓。中院根据 P029 将 600 对剖，错缝 300。
dy=.3 if j==2 else .60
originY=45.0 if j==2 else round(ym,2)
pal=['灰砖','暖砖','米砖','深砖'];num=0;tilearea=0.
for row in range(floor((l-originY)/dy),ceil((h-originY)/dy)):
 y=round(originY+row*dy,5);dx=(row%3)*.3
 for k in range(floor((a-dx)/.9),ceil((bx-dx)/.9)):
    x=round(.90*k+dx,5)
    tile=box(x+.0025,y+.0025,x+.8975,y+dy-.0025)
    if not sh.intersects(hard,tile):continue
    geom=tile if hard.covers(tile) else clean(tile&hard)
    col=rng.choices(pal,[6,4,3,2])[0]
    for sub in get_parts(geom):
        if sub.area<.0008:continue
        part=sub.simplify(.00001)
        if part.geom_type=='Polygon':
            num+=1
            tilearea+=part.area
            prism('铺石带%02d%s'%((row+62)//6,col),part,-.034,0,col)
# 几何分区并集、重复面积与名义基面一致。缝底及篦槽为实际下凹。
layers=[grass,rim,glines,hard,edgebase-channel,channel,*pitshapes,*patio]
cov=union_all(layers)
err=cov.symmetric_difference(substrate).area;dupl=sum(m.area for m in layers)-cov.area
assert err<.002 and dupl<.002,(err,dupl)
plan['铺装'].append(dict(院=j,面域=round(frame.area,3),铺装净面=round(tilearea,3),分块=num,草坪=round(grass.area,2),拼合差=err,重合差=dupl))
# 记录铺装和草地俯视界线用于独立抽检。
dump(e/('foot%d.json'%j),{k:sh.to_geojson(v) for k,v in dict(院地=frame,草地=grass,铺石=hard,边带=rim,井口=cuts,边沟=channel).items()})
