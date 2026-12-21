"""沿真实入口的地坪收头。不改变校园控制板、T07 地下孔或原门区顺坡。"""
level('PV',0)
east=-57.677
a1,a2=fromgate(-9.15,7.38),fromgate(9.15,7.38)
outline=Polygon([a1,a2,(-100,-28.33),(-90.7,-19.03),(-73.62,-19.03),(-70.,-15.41),(-57.677,-10.),(east,33.63),(-66.52,33.63),(-66.52,37.08),(-60.37,37.08),(-60.37,51.98),(-66.52,51.98),(-66.52,55.43),(east,55.43),(east,95.5),(-115.97,95.5),(-115.97,62.53),(-110.064,62.53),(-110.064,26.53),(-112.477,26.53),(-112.477,4.48),(-115.97,4.48),(-115.97,-9.49)])
assert outline.is_valid
# 门区末端由 +1 mm 过渡到 +12 mm 面层。相邻坡道接口保留约 1 mm。
throat=move(rect(-9.15,9.15,6.6,7.38),*zero,-45)
prism('门内过渡',throat,0,lambda x,y:.001+((x+y+144.54)/sqrt(2)-6.6)*(.011/.78),'浅石')
ramps=[]
for i,(ya,yb) in enumerate([(33.63,37.08),(51.98,55.43)]):
 pp=rect(-67.27,-66.52,ya,yb);ramps.append(pp)
 prism('教学坡口',pp,0,lambda x,y:.001+(-66.52-x)*.011/.75,'浅石')
pp=rect(-115.88,-112.48,3.73,4.48);ramps.append(pp)
prism('图书馆坡口',pp,0,lambda x,y:.002+(4.48-y)*.010/.75,'浅石')
for j,(x,y) in enumerate(pool):
 assert outline.contains(pad(x,y,3.46,3.46))
# 座树池、雕塑、地面种植岛均扣掉底部，原位板作为承托。
holes=[pad(x,y,3.38,3.38) for x,y in pool]+gardens+[mound]+ramps
no=union_all(holes)
assert sum(a.area for a in holes)-no.area<1e-5
assert no.difference(outline).area<.00001
surf=outline-no
plan['边界']=list(outline.exterior.coords)
plan['净铺面']=surf.area
def p0(n,q,l,h,c):
 if q.is_empty:return
 for sub in get_parts(sh.set_precision(q,.00001)):
    if sub.geom_type=='Polygon' and sub.area>1e-6:prism(n,sub,l,h,c)
# 避免单块包含过多凹角，按主铺装分区裁切砂浆层。
for ua,ub in zip([-120,-104,-88,-72],[-104,-88,-72,-57]):
 for va in range(-32,96,16):p0('灰缝承托',surf&rect(ua,ub,va,va+16),0,S,'砂缝')
# 南北两边的实开槽沟篦，短跨肋在盖边以内。
level('DR',0)
features=[]
for j,(x,ya,yb) in enumerate([(-109.17,4.84,82.24),(-68.04,1.86,83.16)]):
 for k,(l,h) in enumerate([(ya,M-6.6),(M+6.6,yb)]):
    q=rect(x-.104,x+.104,l,h);assert surf.contains(q)
    features.append(q)
    p0('排水暗底',q,S,.008,'槽')
    for off in [-.094,.094]:trim('排水口包角',x+off,(h+l)/2,.008,.020,h-l,.004,'嵌')
    # 带孔预制盖板分成侧带、端肋与中间条，净槽 26 mm。
    for t in [-.065,.065]:trim('沟盖边条',x+t,(h+l)/2,.008,.038,h-l,.004,'花岗')
    nt=round((h-l)/.144)
    for yy in mid(l,h,nt):
        trim('篦肋%02d'%j,x,yy,.008,.092,(h-l)/nt-.026,.004,'花岗')
        plan['排水'].append([x,yy])
level('PV',0)
# 旋转铺装向门区收束，横向深浅带让出中轴。用 600 × 900 铺片，中心改为窄条。
deck=surf-union_all(features)
entry=move(rect(-14.8,14.8,7.38,35.20),*zero,-45)
path0=move(rect(-7.5,7.5,7.38,35.20),*zero,-45)
bands=[]
for yy in [M+v for v in [-20.4,-12,-6,6,12,20.4]]:
 bands.append(rect(-116,-57,yy-.064,yy+.064))
for xx in [-107.54,-99.44,-89.54,-85.04,-75.14,-65.24,-62.54]:
 bands.append(rect(xx-.051,xx+.051,-31,96))
for yy in [M-1.38,M+1.38]:bands.append(rect(-110.07,-59.77,yy-.045,yy+.045))
bands=(union_all(bands)-entry)|move(union_all([rect(x-.07,x+.07,7.38,35.2) for x in [-7.5,7.5]]+ [rect(-14.8,14.8,y-.06,y+.06) for y in [9.18,15.48,21.78,35.2]]),*zero,-45)
p0('灰石分隔',bands&deck,S,H,'中石')
field=deck-bands
rng=random.Random(8637)
def pave(n,q,origin,dx,dy,angle=0):
 q=affinity.rotate(q,-angle,origin=origin)
 x1,y1,x2,y2=q.bounds;u,v=origin
 sh.prepare(q)
 for j in range(floor((y1-v)/dy),ceil((y2-v)/dy)):
    for k in range(floor((x1-u)/dx),ceil((x2-u)/dx)):
        cell=rect(u+k*dx,u+(k+1)*dx,v+j*dy,v+(j+1)*dy)
        if not q.intersects(cell):continue
        bit=cell if q.contains(cell) else cell&q
        for piece in get_parts(bit.buffer(-.0025,join_style=2)):
            if piece.area<.00013:continue
            if angle:piece=affinity.rotate(piece,angle,origin=origin)
            piece=sh.set_precision(piece,.00005)
            if piece.is_empty:continue
            c=rng.choice(['灰砖','灰砖','暖砖','米砖','灰砖','灰砖','灰砖','米砖','灰砖','深砖'])
            nm=n+'%02d'%((j+189)//6)+c
            prism(nm,piece,S,H,c)
            if piece.area>.06:
                xq,yq=sh.point_on_surface(piece).coords[0]
                if piece.boundary.distance(Point(xq,yq))>.001:plan['铺装'].append([xq,yq,nm])
pave('门前斜铺',field&entry,fromgate(0,7.38),.60,.90,-45)
stripe=rect(-113,-57,M-1.38,M+1.38)
pave('中纹',field&stripe,(-89.54,M),.6,.15)
pave('广场',(field-entry)-stripe,(-89.54,M),.9,.60)
