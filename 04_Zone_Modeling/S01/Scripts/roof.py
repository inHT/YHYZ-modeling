"""高低山墙、接缝和落水。东口齐 S04 及首层板边。"""
level('RF',19.95)
slab('端廊顶封板',rect(-2,0,0,3.70),19.95)
def roofset():
 z=T[-1];peak=3.7;yn=N+1.01;ys=C-.96
 def long(y):return 22.95-.168*(y-peak)
 def high(y):return 22.95+.204*(y-peak)
 def short(y):return 21.92+.089*(y-peak)
 # 正坡与返坡共脊。短翼高点伸到端廊，侧面齐接主翼山墙。
 def shell(n,t,u,a,b,fn,side=(1,1)):
    def skin(tag,lo,hi,dt,thk,style):
        slope(n+tag,[(y,fn(y)+dt) for y in [t,u]],lo,hi,col=style,t=thk)
    skin('面板',a,b,0,.181,'顶')
    for xx in mid(a+.032,b-.032,round((b-a)/.435)):skin('折肋',xx-.013,xx+.013,.036,.036,'影')
    for xx,ena in zip([a,b-.032],side):
        if ena:skin('封边',xx,xx+.032,.04,.040,'钢')
    for xx in mid(a+.23,b-.23,9):plan['屋面'].append([xx,(t+u)/2,fn((t+u)/2)])
 shell('正坡',peak,yn,-.73,W,long)
 shell('前坡',-.56,peak,-.73,W,high)
 shell('低坡',ys,0,-2.79,E+(.29 if idx==2 else .63),short)
 shell('端廊挑坡',0,peak,-2.79,0,short)
 for a,b1 in [(0,.3),(W-.30,W)]:
    edge('高侧山墙',[(y,high(y)-.181) for y in [0,peak]]+[(N,long(N)-.181)],a,b1,z)
 # 整面山墙向外封檐，前后披水齐板。
 for a,b1 in [(-2,-1.7),(E-.30,E)]:
    end=peak if a<0 else 0
    edge('低侧山墙',[(y,short(y)-.181) for y in [C,end]],a,b1,z)
 for name,x0,x1,t,u,fn in [('高翼前封',.3,W-.3,0,.24,high),('高翼后封',.30,W-.30,N-.24,N,long),('低翼前封',-1.7,E-.30,C,C+.24,short),('低翼背封',-1.7,E-.30,-.24,0,short),('挑坡封板',-1.7,0,peak-.24,peak,short)]:
    prism(name,rect(x0,x1,t,u),z,lambda x,y:fn(y)-.181,'墙')
 B('接坡泛水',0,E,-.033,0,short(0)+.036,short(0)+.17,'铝')
 for k in range(1,6):
    yc=2.9*k
    ht=long(yc) if yc>peak else high(yc)
    edge('屋面内横肋',[(yc,ht-.181),(yc+.18,(long(yc+.18) if yc>peak else high(yc+.18))-.181)],.3,W-.3,z,col='板')
 # 主脊下轨与压顶，避开纵向咬合缝。
 for a,b1 in [(-.73,-.698),(W-.032,W)]:
    prism('脊座',Polygon([(peak-.14,high(peak-.14)+.04),(peak,22.99),(peak+.14,long(peak+.14)+.04),(peak+.14,long(peak+.14)+.126),(peak,23.076),(peak-.14,high(peak-.14)+.126)]),a,b1,'嵌','X')
 slope('高脊盖',[(peak-.25,23.061),(peak,23.112),(peak+.25,23.07)],-.73,W,col='肋',t=.036)
 # 檐沟凹槽和暗色衬底，外侧分散排水。
 def gutter(name,x0,x1,y,sg,fn,wall_y,loc):
    z0=fn(y)-.173
    def put(n,t0,t1,k0,k1,c0):
        y1,y2=sorted([y+t0*sg,y+t1*sg])
        B(name+n,x0,x1,y1,y2,z0+k0,z0+k1,c0)
    put('檐板',0,.046,-.083,.203,'肋')
    put('槽底',.046,.241,-.083,-.028,'影')
    put('外唇',.241,.274,-.083,.123,'肋')
    put('卷边',.220,.287,.123,.148,'钢')
    for x in loc:
        yy=wall_y+.133*sg
        end=y+.147*sg
        l,r0=sorted([yy-.066*sg,end+.067*sg])
        B('落水斗',x-.068,x+.068,l,r0,z0-.238,z0-.083,'肋')
        prism('雨水立管',oval(x,yy,.061,.061,18),.11,z0-.238,'影')
        for h in [1.08,4.97,8.87,12.77,16.67,19.55]:
            prism('管箍',oval(x,yy,.071,.071,18)-oval(x,yy,.061,.061,18),h,h+.042,'钢')
            t0,t1=sorted([wall_y-(.023 if sg>0 else 0)*sg,yy-.071*sg])
            B('管卡脚',x-.012,x+.012,t0,t1,h,h+.042,'钢')
        prism('落水端头',oval(x,yy,.072,.072,18),.03,.11,'肋')
 gutter('北檐',-.73,W,yn,1,long,N+.705,[.24,14.95,34.84,W-.30])
 gutter('南檐',-2.79,E+(.29 if idx==2 else .63),ys,-1,short,C-.57,[-1.74,E-.30])
roofset()
