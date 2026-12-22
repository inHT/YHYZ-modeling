"""门内照片 P019 的五角星与起伏红带。中央镂空，两侧星面带有折边和刻字。"""
level('AR',0)
q0=mound.buffer(-.083,join_style=2)
prism('星带石座',q0,0,.267,'中石')
prism('花槽收口',mound,.267,.326,'花岗')
q1=mound.buffer(-.196,join_style=2)
prism('花槽台边',mound-q1,.326,.565,'砂岩')
prism('星带花土',q1,.326,.509,'棕')
def motif():
 def star(cx,cz,rad,t):
    return Polygon([(cx+rad*(1 if j%2==0 else .399)*cos(pi/2+t+j*pi/5),cz+rad*(1 if j%2==0 else .399)*sin(pi/2+t+j*pi/5)) for j in range(10)])
 central=star(0,2.287,1.395,0.)
 prism('红星外圈',central-central.buffer(-.105,join_style=2),-.112,.112,'丝红','Y')
 for sx in [-1,1]:
    xx=sx*.66
    zz=central.intersection(LineString([(xx,.55),(xx,3.04)])).bounds[1]
    pole('星柱',xx,0,.509,zz+.025,.026,'丝红')
 # 侧带用沿两条三次曲线放样的薄板，在背面落到托杆。
 def ribboncurve(n,side,control):
    samples=[];ang=[]
    for k in range(0,len(control)-1,3):
        A,B1,C,D=np.array(control[k:k+4])
        for t in np.linspace(0,1,26,endpoint=False):
            samples.append(A*(1-t)**3+3*B1*t*(1-t)**2+3*C*t*t*(1-t)+D*t**3)
    samples.append(control[-1])
    vs=[];faces=[]
    for i0,(x,z,h,d0) in enumerate(samples):
        vs.extend([(side*x,d0-.049,z-h/2),(side*x,d0+.049,z-h/2),(side*x,d0+.049,z+h/2),(side*x,d0-.049,z+h/2)])
        if i0:
            for k in range(4):
                a=i0*4+k;b=i0*4+(k+1)%4
                faces.append([a-4,b-4,b,a])
    k=len(vs)-4;faces.extend([[3,2,1,0],[k,k+1,k+2,k+3]])
    add(n,vs,faces if side>0 else [v[::-1] for v in faces],'绯')
    for i in [19,58]:
        x,z,h,d0=samples[i]
        pole('带托',side*x,d0,.509,z-h/2+.026,.022,'丝红')
 ribboncurve('东侧飘带',-1,[(1.03,2.74,.025,.221),(1.56,2.6,.34,.178),(1.66,2.3,.46,.102),(2.57,2.28,.51,.074),(3.06,2.251,.64,.058),(3.68,2.08,.53,.132),(4.10,2.17,.72,.154),(4.49,2.25,.65,.152),(4.7,2.54,.53,.224),(5.07,2.86,.04,.314)])
 ribboncurve('西侧飘带',1,[(.58,2.15,.026,.20),(1.21,1.48,.28,.17),(2.07,1.68,.414,.041),(2.60,1.87,.513,.017),(2.96,2.02,.39,.015),(3.14,1.45,.256,.046),(3.65,1.49,.411,.149),(4.46,1.55,.62,.224),(4.31,2.26,.46,.14),(5.02,2.35,.045,.242)])
 for j,(xx,zz,sz,theta,c0,txt,dy) in enumerate([
    (-4.46,2.68,.414,-.3,'标金','',-.14),(-3.76,2.01,.46,-.12,'棚','',-.192),
    (-3.23,1.41,.469,.07,'标金','文明和谐',-.248),(-1.78,2.417,1.027,.36,'肋','自由平等',-.134),
    (1.976,2.472,.778,-.26,'标金','公正法治',-.18),(3.399,2.216,.388,.18,'肋','',-.196)]):
    nm='星饰%d'%j
    q=star(xx,zz,sz,theta);d0=dy-.093
    sub=q.buffer(-.045*sz,join_style=2)
    prism(nm+'基面',q,dy-.07,dy+.04,c0,'Y')
    prism(nm+'扣边',q-sub,d0,dy-.07,'钢' if c0!='标金' else '古金','Y')
    bot=q.intersection(LineString([(xx,.51),(xx,zz)])).bounds[1]
    pole(nm+'托柱',xx,dy,.509,bot+.071,.018 if sz<.6 else .026,c0)
    for k,ch in enumerate(txt):
        wd=.176*sz
        letter(nm+str(k),ch,xx+(-1 if k%2==0 else 1)*.113*sz,zz+(1 if k<2 else -1)*.111*sz,dy-.07,wd,wd,'灯金' if c0=='肋' else '羊皮','simhei',.022)
 for x,z in [(-4.14,1.04),(-2.49,1.126),(-.17,.94),(1.,2.28),(2.071,1.824),(3.73,2.24),(4.29,1.035)]:
    pole('球灯支杆',x,-.406,.509,z-.113,.014,'钢')
    ball('灯球',x,-.406,z,.119,'球灯',20)
rotateparts(motif,(-95.265,-7.665),225)
