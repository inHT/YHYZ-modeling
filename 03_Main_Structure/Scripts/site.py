"""场地只做尺度基准与轮廓。低于路面的池与西厅独立留空。"""
perim=Polygon(np.loadtxt(p.parent/'01_Building_Analysis/Evidence/perimeter.csv',delimiter=',',skiprows=1)*k)
# 门架和场地基准的交界补齐临街落脚面。
apron=affinity.translate(affinity.rotate(rect(-27.5,27.5,-7,7),-45,origin=(0,0)),-159*k,-39*k)
perim=union_all([perim,apron])
region('F02')
cenline=LineString([(131*k,10*k),(131*k,126*k)])
track=cenline.buffer(62*k,quad_segs=64)
grass=cenline.buffer(62*k-9.76,quad_segs=64)
slab('跑道外包',track-grass,0,.16,'场')
slab('内场',grass,0,.16,'坪')
region('F03')
eastpads=rect(194*k,228*k,8*k,190*k)
slab('东场外包',eastpads,0,.16,'场')
for y in mid(8*k,190*k,5):slab('场芯',rect(197*k,225*k,y-10.5,y+10.5),.025,.025,'坪')
region('F04')
southpads=union_all([rect(102*k,178*k,-91*k,-52.5*k),rect(102*k,158*k,-152*k,-91*k),rect(102*k,147*k,-212*k,-152*k)])
slab('南场外包',southpads,0,.16,'场')
for y1,y2,x,n,m in [(-91,-52.5,178,2,1),(-152,-91,158,2,2),(-212,-152,147,2,2)]:
    for x1 in mid(102*k,x*k,n):
        for y in mid(y1*k,y2*k,m):
            w=(x-102)*k/n/2-1.65;d=(y2-y1)*k/m/2-1.6
            slab('场芯',rect(x1-w,x1+w,y-d,y+d),.025,.025,'坪')
region('G02')
courts=[rect(-40*k if j==1 else -52*k,E,a,b) for j,(a,b) in enumerate(gaps)]
bridge=LineString([(-210*k,245*k),(-154*k,189*k)]).buffer(3.4,cap_style=2)
water=affinity.translate(affinity.rotate(pool.buffer(.3,join_style=2),-45,origin=(0,0)),38.5*k,-114.5*k)
cut=union_all([pit.buffer(.32,join_style=2),water,bridge,eastpads,southpads,track,*courts])
road=union_all([rect(38*k,47*k,-32*k,157*k),rect(mx-12,mx+15,-49*k-3.8,-49*k+3.8)])
slab('场地路面基准',road,0,.16,'路')
plaza=union_all([rect(-159*k,-79*k,ym-19,ym+19),LineString([(-159*k,-39*k),(-118*k,2*k),(-118*k,61*k)]).buffer(7.5,cap_style=2,join_style=2)])
slab('前庭平台',plaza,0,.16,'板')
slab('用地控制板',perim-cut-road-plaza,0,.16,'地')
slab('场地底托',perim-pit.buffer(.32,join_style=2)-water-bridge,-.16,.66,'基')
