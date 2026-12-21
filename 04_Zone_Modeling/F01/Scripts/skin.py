"""曲面分片闭合；后折边明显，朝场地一侧收成薄直檐。"""
level('SK',14.4)
def membrane(key,ya,yb,d,c):
    nu=18;nv=10
    vec=[];faces=[]
    for off in [-.048,0]:
        for i,x in enumerate(lin(W,F,nu)):
            for j,y in enumerate(lin(ya,yb,nv)):
                f=abs(y-d)/half
                h=fabric(x,f)+off
                vec.append((x,y,h))
    n=(nu+1)*(nv+1)
    for i in range(nu):
        for j in range(nv):
            k=i*(nv+1)+j;t=k+nv+1
            for t0 in [[k,t,t+1],[k,t+1,k+1]]:
                faces.extend([t0[::-1],[v+n for v in t0]])
            for a,b,v in [(k,t,j==0),(t,t+1,i==nu-1),(t+1,k+1,j==nv-1),(k+1,k,i==0)]:
                if v:faces.append([a,b,b+n,a+n])
    add(key,vec,faces,c)
for j,y in enumerate(ridge):
    for sg in [-1,1]:
        edge0=y+sg*(half-.089)
        a,b=sorted([y,edge0])
        key='折棚%02d'%(j+1)+('南幅' if sg<0 else '北幅')
        membrane(key,a,b,y,'棚')
        # 细压条顺坡落在拼接处，最上缘不超过总控。
        for t in [.25,.50,.75]:
            yy=y+sg*t*half
            span(key+'拼缝',(W,yy,fabric(W,t)-.006),(F,yy,fabric(F,t)-.006),.013,'膜',10)
        for x in [W,F]:
            for i in range(10):
                def edgept(k):
                    t=k*.10*(1-.089/half)
                    return (x,y+sg*t*half,fabric(x,t)-.053)
                span(key+('后扣管' if x==W else '前扣管'),edgept(i),edgept(i+1),.052,'架',12)
        prism(key+'薄檐',Polygon([(v,fabric(F,abs(y-v)/half)-.078) for v in lin(a,b,11)]+[(b,13.063),(a,13.063)]),F-.05,F+.012,'银','X')
        B(key+'檐口底线',F-.15,F+.021,a,b,13.015,13.063,'轨')
    rod('脊封管',(W,y,crest(W)-.022),(F,y,crest(F)-.022),.021,'棚',12)
level('DR',5.65)
# 天沟向路侧找坡，后檐汇水斗转接斜管，落入柱脚旁的预留套管。
for j,y in enumerate(gully):
    t='沟%02d'%(j+1)
    def h(x,y):return valley(x)-.144
    prism(t+'底盘',rect(W-.025,F,y-.089,y+.089),h,lambda x,y:h(x,y)+.018,'轨')
    for a,b in [(y-.089,y-.071),(y+.071,y+.089)]:
        prism(t+'翻边',rect(W-.025,F,a,b),lambda x,y:h(x,y)+.018,lambda x,y:valley(x)+.015,'银')
    B(t+'檐口封板',F,F+.021,y-.089,y+.089,13.015,valley(F),'银')
    trim(t+'集水盒',W-.117,y,10.762,.184,.361,.477,'轨')
    trim(t+'斗沿',W-.117,y,11.239,.208,.40,.044,'银')
    # 一号和末号折外沿分别落在相邻端柱，其他每组取一侧。
    k=min(j,8);sg=1 if j<9 else -1
    yy=ridge[k]-sg*.372
    xx=C-.149
    path=[(W-.117,y,10.762),(W-.117,y,10.24),(W+.43,y+.44*sg,10.025),(xx,yy,9.86),(xx,yy,6.763)]
    for a,b in zip(path,path[1:]):span(t+'落水管',a,b,.061,'银',16)
    for a,b in zip(path,path[1:]):
        ax=np.array(b)-a;ax/=np.linalg.norm(ax)
        span(t+'接管套',a+ax*.011,a+ax*.099,.071,'轨',16)
    pole(t+'脚套',xx,yy,6.30,6.763,.067,'轨')
    for z in [6.87,8.345,9.52]:
        pole(t+'箍',xx,yy,z,z+.042,.071,'轨',16)
        span(t+'箍座',(xx,yy,z+.021),(C,y*0+ridge[k],z+.021),.017,'轨',10,.06,.225)
    plan['排水'].append(path)
