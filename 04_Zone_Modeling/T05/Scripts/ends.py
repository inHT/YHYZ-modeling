"""P060 南侧实景为主。延续白框、窄宽两组方孔和首层入口。北端重复构造属推定。"""
def sc(tag,c,w,cnt,y,sg):
 b=z+.89;top=b+1.86
 inside=rect(c-w*.5,c+w*.5,b,top)
 holes=[rect(x-.098,x+.098,cz-.098,cz+.098) for x in mid(c-w*.5+.022,c+w*.5-.022,cnt) for cz in mid(b+.022,top-.022,7)]
 patch(tag+'SC1方孔',inside-union_all(holes),y+sg*.032,y+sg*.17,'瓷')
 patch(tag+'内嵌玻璃',inside,y+sg*.244,y+sg*.252,'窗')
def enddoor(y,sg,c):
 tag='南端门厅'
 # 独立门框、双扇观察玻璃、踢板、把手和上亮。门内保留楼梯门厅。
 def panel(name,shape,u,v,cl):
    patch(tag+name,shape,y+sg*u,y+sg*v,cl)
 opening=rect(c-1.05,c+1.05,z,z+2.70)
 trans=rect(c-.98,c+.98,z+2.31,z+2.63)
 panel('门套',opening-rect(c-.98,c+.98,z,z+2.24)-trans,.086,.242,'铁')
 panel('上亮',trans,.166,.174,'窗')
 for sign in [-1,1]:
    x=c+.49*sign;gl=rect(x-.406,x+.406,z+.34,z+2.12)
    panel('双扇',rect(x-.489,x+.489,z+.008,z+2.238)-gl,.142,.194,'铁')
    for z0 in (.23,1.02,2.0):
        edge=c+sign*.98
        panel('边铰',rect(min(edge,edge-sign*.001),max(edge,edge-sign*.001),z+z0,z+z0+.115),.15,.187,'钢')
    panel('玻璃',gl,.166,.174,'窗')
    panel('护脚',rect(x-.46,x+.46,z+.04,z+.21),.136,.142,'钢')
    cx=c+.051*sign
    for f in [.82,1.38]:panel('拉杆座',rect(cx-.016,cx+.016,z+f,z+f+.025),.074,.142,'钢')
    panel('拉杆',rect(cx-.018,cx+.018,z+.76,z+1.48),.04,.074,'钢')
 flight('南厅踏步',S-.6,c-1.39,2.78,0,.45,3,axis='X',base=0,col='铺')
 for k0 in [0,1]:
    yy=S-.60+k0*.30
    B('南厅防滑',c-1.38,c+1.38,yy+.027,yy+.047,.15*(k0+1),.15*(k0+1)+.002,'影')
 for dz in [.06,.19]:B('南厅门楣',c-1.15,c+1.15,S-.047,S,z+2.7+dz,z+2.75+dz,'瓷')
for i,z in enumerate(T[:-1],1):
 level(i,z);t=T[i];h=t-.23;under=t-.60
 for n,y,sg in [('南',S,1),('北',N,-1)]:
    y0=min(y,y+sg*.30)
    small=19.63;big=23.51
    ports=[(big,4.20,.89,1.86)]
    if sg==1 and i==1:
        ports.append((small,2.1,0,2.7))
        enddoor(y,sg,small)
    else:
        ports.append((small,2.10,.89,1.86))
        sc(n+'端窄',small,2.1,8,y,sg)
    sc(n+'端宽',big,4.2,16,y,sg)
    wall(n+'端山墙',D,X,y0,.30,z,h,ports)
    # 院廊至转角通长开间，灰栏板在主框后侧。
    B(n+'端转柱',E,E+.45,y0,y0+.3,z,under)
    # 封闭翼端纵横两排栏杆之间的缺口，北侧不侵入 C03。
    if sg>0:B(n+'转角接板',E,E+.17,S+.30,S+1.01,z,z+1.30,'墙')
    else:B(n+'转角接板',E,E+.17,N-.40,N-.30,z,z+1.30,'墙')
    B(n+'端额',E,D,y0,y0+.3,under,h,'墙')
    for d in [.043,.185]:B(n+'端分层线',E,D,min(y,y-sg*.051),max(y,y-sg*.051),under+d,under+d+.066,'瓷')
    fence(n+'端廊',E+.45,D,y+sg*.165,z)
    if i in (2,4):
        patch(n+'端白带',rect(E+.45,D,z,z+.33),y if sg<0 else y-sg*.03,y+sg*.085,'瓷')
    B(n+'端板贴面',E,D,min(y,y-sg*.032),max(y,y-sg*.032),h,t,'瓷')
    # 两个端头的厚墙接至坡顶，楼板边收白。
    B(n+'端板腰线',D,X,min(y,y-sg*.012),max(y,y-sg*.012),h,t,'墙')
