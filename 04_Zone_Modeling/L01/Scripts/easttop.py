"""屋脊在中部及南北端抬高，两处低谷配横向集水槽。"""
level('RF',18.90)
folds=[(S-1.36,21.6),(M-20.25,19.62),(M,21.53),(M+20.25,19.62),(N+1.36,21.6)]
def rz(y):return np.interp(y,*zip(*folds))
# 顶层东面在格栅后退，近人视线可见窄窗。屋顶退台对应原四层楼板标高。
topwall=rect(S+.31,N-.31,15,18.67)
for j,yy in enumerate(mid(S+1,N-1,24)):
 opening=rect(yy-.974,yy+.974,15.37,18.34)
 topwall-=opening
 glass('高窗',yy-.974,yy+.974,15.37,18.34,E-.116,E-.282,rows=[16.37,17.62],cols=2)
sidewall('顶层东墙',topwall,E,1,pan=False)
# 双坡折檐以真实厚度覆盖通风层，前后立墙分别内收。
for j,((u,z),(v,h1)) in enumerate(zip(folds,folds[1:])):
 poly=Polygon([(u,z-.269),(v,h1-.269),(v,h1-.053),(u,z-.053)])
 prism('折檐芯',poly,W-1.05,E+3.52,'板','X')
 prism('钛灰面层',Polygon([(u,z-.053),(v,h1-.053),(v,h1),(u,z)]),W-1.05,E+3.52,'顶','X')
 for l,h0 in [(E+3.52,E+3.59),(W-1.13,W-1.05)]:
    prism('折沿包口',Polygon([(u,z-.29),(v,h1-.29),(v,h1),(u,z)]),l,h0,'钢','X')
 u1=max(S+.25,u);v1=min(N-.25,v)
 # 低谷在水平屋面板之上，檐带沿折线压实。
 for x0 in [W,E-.24]:
    B('封檐背板',x0,x0+.24,u1,v1,18.9,lambda x,y:rz(y)-.269,'深')
 for x0 in np.arange(W+.72,E-.4,3.53):
    B('屋面纵肋',x0,x0+.04,u,v,lambda x,y:rz(y),lambda x,y:rz(y)+.026,'嵌')
for u in [S,N-.25]:B('屋面端封',W,E,u,u+.25,18.90,lambda x,y:rz(y)-.269,'深')
# 在低点上方按两段斜面分别泛水，后坡向两根立管。
for yy in [M-20.25,M+20.25]:
 for u in [yy-.165,yy]:
    B('谷沟',W-1.05,E+3.52,u,u+.165,lambda x,y:rz(y)+.026,lambda x,y:rz(y)+.052,'铁')
 # 立管仅到低厅屋面，杆件固定在墙外，避开高窗。
 xx=W-.144
 pole('西雨管',xx,yy,11.96,19.13,.068,'嵌')
 rod('上口横接',(W-.25,yy,19.13),(W,yy,19.13),.07,'嵌')
 for zz in [12.04,14.91,18.83]:
    B('立管支座',xx+.058,W,yy-.026,yy+.026,zz,zz+.046,'铁')
 B('落水承靴',xx-.114,W,yy-.118,yy+.118,11.90,11.96,'基')
# 平台帽和退台边，不覆盖四层室内楼面。
B('前框露台面',E,F-.31,A,D,15.,15.041,'浅灰')
B('框顶收边',F-.31,F,A,D,15.,15.103,'炭')
for yy in [A,D-.142]:B('端框顶边',E,F-.31,yy,yy+.142,15.041,15.103,'嵌')
level('SC',15.)
# 带窗之上的竖片随檐逐根变高，三侧回包到山墙。分段横梁跨至楼面。
sc=E+1.98;ys=S-.426;yn=N+.426
for j,((u,z),(v,h1)) in enumerate(zip(folds,folds[1:])):
 lo=max(u,ys);hi=min(v,yn)
 for a1,a2,off0,off1 in [(sc-.12,sc,.38,.269)]:
    B('顶栅挂梁',a1,a2,lo,hi,lambda x,y:rz(y)-off0,lambda x,y:rz(y)-off1,'嵌')
 B('中栅挂梁',sc-.12,sc,lo,hi,16.76,16.87,'嵌')
 B('底栅挂梁',sc-.12,sc,lo,hi,15.12,15.23,'嵌')
 for k0,yy in enumerate(mid(lo,hi,round((hi-lo)/.257))):
    B('东折栅%02d_%03d'%(j,k0),sc,sc+.179,yy-.057,yy+.057,15.12,lambda x,y:rz(y)-.269,'暖木' if k0%5 else '格栅')
    plan['竖栅'].append([sc+.179,yy,15.12,float(rz(yy)-.269)])
for j0,yy in enumerate(mid(A+.7,D-.7,19)):
 B('平台托架',sc-.118,sc,yy-.049,yy+.049,15.041,15.12,'炭')
for yy,sg in [(ys,1),(yn,-1)]:
 ya,yb=sorted([yy,yy+sg*.12]);yc,yd=sorted([yy,yy-sg*.18])
 for z in [15.12,16.76]:
    B('端栅横梁',W,sc-.12,ya,yb,z,z+.11,'嵌')
 B('端顶挂梁',W,sc-.12,ya,yb,lambda x,y:rz(y)-.46,lambda x,y:rz(y)-.269,'炭')
 for k0,x1 in enumerate(mid(W,sc-.12,83)):
    B(('南' if sg>0 else '北')+'端折栅%03d'%k0,x1-.057,x1+.057,yc,yd,15.12,lambda x,y:rz(y)-.269,'暖木')
 for x1 in [W+.6,W+9,E-2.7]:
    a1,a2=sorted([yy+sg*.12,S if sg>0 else N])
    B('山墙栅脚',x1,x1+.112,a1,a2,15.12,15.23,'炭')
