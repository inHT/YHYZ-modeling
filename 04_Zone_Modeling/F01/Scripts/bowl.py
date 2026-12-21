"""七段分区座席、八条楼梯和中央台口。按航拍逐把配色，保留座面厚度和背弧。"""
aisles=[(J,4.66),(14.60,16.34),(26.45,28.19),(37.04,U),(V,56.4),(65.,66.74),(76.2,77.94),(82.21,K)]
run=.30;dz=5.65/34
level('IS',0)
for ii,(a,b) in enumerate(aisles):
    tag='梯%02d'%(ii+1);m=(a+b)/2
    flight(tag+'直梯',H,a,b-a,0,5.65,34,run,sg=-1,base=0,col='黄')
    for j in range(33):
        x=H-run*j;z=(j+1)*dz
        B(tag+'防滑口',x-.064,x-.032,a+.033,b-.033,z,z+.003,'金')
        B(tag+'防滑副线',x-.076,x-.068,a+.033,b-.033,z,z+.003,'阶')
        if j%3==0:
            for t in [a+.062,b-.062]:
                trim(tag+'嵌灯',x+.003,t,z-.096,.006,.085,.038,'闪')
        plan['台阶'].append([ii,j,x-.15,m,z])
    # 分段中扶手。收头下弯接立柱，间断处可横移换列。
    for sub,(j1,j2) in enumerate([(1,9),(12,20),(23,31)]):
        def cap(j):return (H-(j+.5)*run,m,(j+1)*dz+.946)
        for j in [j1,j1+4,j2]:
            x,y,z=cap(j)
            pole(tag+'扶手座',x,y,z-.946,z-.895,.070,'铁',16)
            pole(tag+'扶手柱',x,y,z-.895,z-.013,.022,'银',12)
        span(tag+'扶手',cap(j1),cap(j2),.028,'银',16)
level('ST',0)
# 每三个通场踏步对应一排座席；中央下部保留六排，后部连通中桥高台。
rows=[(u[1],v[0]) for u,v in zip(aisles,aisles[1:])]
for j,(a,b) in enumerate(rows):
    count=6 if j==3 else 11
    line=[]
    for h in range(count):
        x=H-.9*h;z=(1+3*h)*dz
        line.extend([(x,z),(x-.9,z)])
    poly=Polygon(line+[(x-.9,0),(H,0)])
    prism('阶座%02d'%(j+1),poly,a,b,'阶','Y')
    for h in range(count):
        x=H-.9*h;z=(1+3*h)*dz
        B('阶口线'+str(j),x-.038,x-.013,a+.015,b-.015,z,z+.005,'影')
        B('座台蓝边'+str(j),x,x+.009,a+.02,b-.02,z-.097,z-.012,'暗蓝')
if True:
    level('CB',5.65)
    # 前排仍有完整座面。台口面向场内有实体护面，两侧留出上部横移口。
    E=H-5.4
    B('中央台基',D,E,U,V,0,5.65,'板')
    B('台口饰面',E,E+.035,U,V,3.13,5.65,'瓷')
    B('台口底影',E,E+.069,U,V,3.045,3.13,'铁')
    B('前挡墙',E-.19,E,U,V,5.65,6.51,'墙')
    B('台口饰面',E,E+.035,U,V,5.65,6.51,'瓷')
    B('上边封',E-.22,E+.059,U,V,6.51,6.585,'银')
    for t in lin(U+.12,V-.12,9):
        B('台面竖缝',E+.035,E+.041,t-.005,t+.005,3.13,6.51,'阶')
    for a,b in [(U,U+.16),(V-.16,V)]:
        B('侧面腰板',D,E-.19,a,b,5.65,6.51,'墙')
        B('侧面收口',D,E-.22,a,b,6.51,6.585,'银')
    # 横向通道和边缘防护。
    for x in [D+.35,42.5,E-.10]:
        for t in [U+.08,V-.08]:
            pole('侧竖挺',x,t,6.585,6.928,.026,'铁',16)
    for t in [U+.08,V-.08]:
        rod('侧面栏顶',(D,t,6.928),(E-.10,t,6.928),.022,'银')
        for l,h in [(D,D+.324),(D+.376,42.474),(42.526,E-.126)]:
            B('侧面玻璃',l,h,t-.009,t+.009,6.604,6.906,'清')
            B('侧面下槽',l,h,t-.025,t+.025,6.585,6.604,'轨')
    for t in lin(U+.08,V-.08,13)[1:-1]:
        pole('前竖挺',E-.1,t,6.585,6.928,.026,'铁',16)
    rod('前栏顶',(E-.1,U+.08,6.928),(E-.1,V-.08,6.928),.022,'银')
    for a,b in zip(lin(U+.08,V-.08,13),lin(U+.08,V-.08,13)[1:]):
        B('前栏玻璃',E-.109,E-.091,a+.026,b-.026,6.608,6.906,'清')
        B('前栏下槽',E-.132,E-.068,a+.026,b-.026,6.585,6.608,'轨')
    # 台口内侧小台阶和两列分区长凳，台前留出行走区。
    B('中央矮台',41.62,42.95,U+1.82,V-1.82,5.65,5.80,'台')
    for i,t in enumerate([U+2.22,V-2.22]):
        B('侧踏边',41.62,42.95,t-.036,t+.036,5.80,5.806,'银')
    for a,b in [(U+2.56,46.03),(47.41,V-2.56)]:
        for xx,zz in [(42.14,5.80),(43.716,5.65)]:
            for y in mid(a,b,4):
                trim('长凳支腿',xx,y,zz+.022,.284,.075,.324,'铁')
                trim('凳板横托',xx,y,zz+.346,.444,.11,.044,'铁')
                trim('长凳底脚',xx,y,zz,.39,.193,.022,'轨')
            for x in mid(xx-.224,xx+.224,5):trim('长凳板',x,(a+b)/2,zz+.39,.082,b-a,.052,'木')
# 蓝红分色与照片中 Y H Y Z 的位置对应。弯背、坐面与脚座为闭合实体。
level('SE',0)
def shell(key,x,y,z,c):
    # 横向拱度随靠背收窄，前缘向下卷折，后片微倾。
    profile=[(.222,.397),(.225,.423),(.208,.448),(.167,.452),(-.090,.435),(-.14,.445),(-.169,.476),(-.192,.579),(-.191,.687),(-.207,.721),(-.237,.721),(-.251,.693),(-.245,.561),(-.226,.436),(-.196,.396),(-.111,.379),(.176,.379)]
    vec=[];faces=[];n=len(profile)
    for t in [-1,-.91,-.64,0,.64,.91,1]:
        for dx,dz0 in profile:
            s0=min(1.,max(0.,(dz0-.44)/.246))
            px=x+dx+(t*t)*(.038*s0-.017*(1-s0))
            pz=z+dz0+.024*(t*t)*(1-s0)-max(0,abs(t)-.84)*.20*s0
            if dz0==.379:pz=z+.379;px=x+dx
            vec.append((px,y+t*(.217-.008*s0),pz))
    for i in range(6):
        for k in range(n):
            a=i*n+k;b=i*n+(k+1)%n
            faces.append([a,b,b+n,a+n])
    faces.extend([list(range(n))[::-1],list(range(6*n,7*n))])
    # 两端盖用扇区三角化处理凹形坐面，避免非平面多边形跨过椅背。
    from shapely import constrained_delaunay_triangles,orient_polygons
    faces=faces[:-2]
    for j in [0,6]:
        outline=[(v0[0],v0[2]) for v0 in vec[j*n:(j+1)*n]]
        polygon=Polygon(outline);assert polygon.is_valid
        for tr in orient_polygons(constrained_delaunay_triangles(polygon)).geoms:
            ix=[j*n+outline.index(w) for w in list(tr.exterior.coords)[:-1]]
            faces.append(ix[::-1] if j else ix)
    # 局部截面为 XZ 坐标系，经 Y 方向放样时修正卷绕。
    for i in range(6*n):faces[i]=faces[i][::-1]
    add(key,vec,faces,c)
letters={1:'Y',2:'H',4:'Y',5:'Z'}
def red(k,i,j,n):
    if k not in letters or j in (0,10):return False
    x=(i+.5-n/2)/(n*.45)
    if letters[k]=='H':return abs(abs(x)-.45)<.142 or (4<=j<=5 and abs(x)<.45)
    if letters[k]=='Z':return (j in [1,2,8,9] and abs(x)<=.59) or abs(x-.135*(j-5))<.174
    return (j<5 and abs(x)<.166) or (j>=5 and abs(abs(x)-min(.43,(j-5)*.165))<.172)
for k,(a,b) in enumerate(rows):
    n=floor((b-a-.22)/.493)
    coords=mid(a+.11,b-.11,n)
    for j in range(6 if k==3 else 11):
        x=H-.9*j-.610+(.105 if k==3 and j==5 else 0);z=(1+3*j)*dz;key='%02d区%02d排'%(k+1,j+1)
        for i,y in enumerate(coords):
            c='红' if red(k,i,j,n) else '蓝'
            plan['座椅'].append([k,j,i,x,y,z,c])
            plan['座位颜色'][c]=plan['座位颜色'].get(c,0)+1
            shell(key+c+'椅',x,y,z,c)
            trim(key+'脚座',x,y,z,.30,.25,.032,'轨')
            trim(key+'座杆',x,y,z+.032,.119,.095,.306,'铁')
            trim(key+'承板',x,y,z+.338,.212,.245,.041,'轨')
print('座椅',plan['座位颜色'])
