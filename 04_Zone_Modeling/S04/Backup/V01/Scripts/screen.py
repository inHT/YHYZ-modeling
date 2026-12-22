"""白腰带、通高竖栅、栏杆与桥头过渡。外圈与栏杆分离，栏高从可站面计。"""
def spanpieces(lo,hi):
    ks=[lo]+[x for x in knots if lo+.00001<x<hi-.00001]+[hi]
    return zip(ks,ks[1:])
def slat(tag,lo,hi,va,vb,low,high,col):
    for left,right in spanpieces(lo,hi):
        prism(tag,rect(left,right,va,vb),low,high,col)
for i in range(2,7):
 z=T[i-1]
 for j in F:
    L=axes(j,i)
    nm=fmt(j)
    bridge=i==2 and j in (0,18)
    center=abs(Y-pairs[j][0][1])
    knots=[center+t for t in cut] if bridge else []
    def vals(offset):
        if not bridge:return z+offset
        return lambda a,b:upper(a-center)+offset
    # 斜接转角，底部两道滴水线。
    for tag,d0,d1,h0,h1,c in [('白腰带',-.078,0,-.58,.433 if i<6 else .018,'瓷'),('檐下阴线',-.063,-.016,-.602,-.58,'嵌'),('滴水口',-.081,-.063,-.616,-.58,'白漆')]:
        if bridge:
            # 车口外缘留出层次，折梁内退显出双道收边。
            h0+=.157
            if h1<0:h1+=.157
        rim=band(j,d0,d1)
        lo,_,hi,_=rim.bounds
        for aa,bb in spanpieces(lo,hi):
            poly(tag+nm,rim&rect(aa,bb,-1,.05),vals(h0),vals(h1),c)
    if i==6:continue
    # 按结构跨定距，格栅按整跨均分，侧支座托住上下框。
    for a,b in bays[j]:
        width=b-a
        if width<.135:continue
        slat('窗下反沿'+nm,a,b,0,.262,vals(.204 if bridge else 0),vals(.412),'瓷')
        if bridge:
            # 以踏步真实齿形为底，盖住直梁与踏步的空隙。
            for aa,bb in spanpieces(a,b):
                if 3.5<abs((aa+bb)*.5-center)<4.9:
                    for aa0,bb0 in zip(lin(aa,bb,4),lin(aa,bb,4)[1:]):
                        v0=5.18-.166*math.ceil((abs((aa0+bb0)/2-center)-3.5)/.35)
                        prism('折梯反坎'+nm,rect(aa0,bb0,0,.262),v0,vals(.204),'瓷')
                else:prism('折梯反坎'+nm,rect(aa,bb,0,.262),vals(0),vals(.204),'瓷')
        slat('格栅底轨'+nm,a,b,.018,.234,vals(.412),vals(.476),'中框')
        B('格栅顶轨'+nm,a,b,.018,.234,z+3.242,z+3.32,'中框')
        qty=max(1,round(width/.245))
        pen=min(.082,width/qty*.41)
        for xx in mid(a,b,qty):
            slat('木色竖片'+nm,xx-pen/2,xx+pen/2,.034,.216,vals(.476),z+3.242,'格片')
        plan['栅'].append([i,j,a,b,qty,*xyz(j,a+width/(qty*2),.125)])
        # 底槽与扶手相互独立，金属细杆宽度和间距沿整跨均分。
        if bridge:
            for aa,bb in spanpieces(a,b):
                if 3.5<abs((aa+bb)*.5-center)<4.9:
                    for aa0,bb0 in zip(lin(aa,bb,4),lin(aa,bb,4)[1:]):
                        v0=5.18-.166*math.ceil((abs((aa0+bb0)/2-center)-3.5)/.35)
                        prism('折梯踢脚'+nm,rect(aa0,bb0,.353,.493),v0,vals(.213),'阶')
                else:prism('桥上栏基'+nm,rect(aa,bb,.353,.493),vals(0),vals(.213),'阶')
            base0=.213
        else:
            B('栏基'+nm,a,b,.353,.493,z,z+.097,'花岗')
            base0=.097
        slat('扶手'+nm,a,b,.383,.463,vals(1.252),vals(1.30),'钢')
        slat('压槽'+nm,a,b,.392,.454,vals(base0),vals(base0+.038),'嵌')
        steps=max(1,math.ceil(width/1.34))
        for jj,x0 in enumerate(lin(a+.021,b-.021,steps)):
            slat('主立杆'+nm,x0-.019,x0+.019,.395,.451,vals(base0+.038),vals(1.252),'钢')
            if jj==steps:continue
            v1=x0+(width-.042)/steps
            for xx in lin(x0,v1,max(1,ceil((v1-x0)/.119)))[1:-1]:
                slat('栏杆芯'+nm,xx-.009,xx+.009,.414,.432,vals(base0+.038),vals(1.252),'铝')
        mx=(a+b)*.5
        plan['栏'].append([i,j,*xyz(j,mx,.423),float(upper(mx-center) if bridge else z)+1.30])
# 过车带两侧的包边，不侵入踏步面。
for i in [1]:
 reset(i)
 for sg in [-1,1]:
    for xx in (A,B0-.116):
        prism('入口侧缘',Polygon([(Y+sg*3.45,.15),(Y+sg*3.45,.254),(Y+sg*4.11,.555),(Y+sg*4.11,.30),(Y+sg*3.78,.30),(Y+sg*3.78,.15)]),xx,xx+.116,'瓷','X')
# 首层落地口。直段和斜段保留原首层通透开间。
for j,ix in [(18,1),(17,4),(17,11),(17,18),(6,1),(10,2)]:
 axes(j,1)
 spanlist=[(a,b) for a,b in bays[j] if b-a>3.05]
 a,b=spanlist[min(ix,len(spanlist)-1)]
 m0=(a+b)/2;width=min(4.6,b-a-.13)
 for t in range(2):
    B('下庭踏步'+fmt(j),m0-width/2,m0+width/2,-.68+t*.34,-.34+t*.34,0,.15*(t+1),'阶')
    B('外阶条'+fmt(j),m0-width/2+.04,m0+width/2-.04,-.654+t*.34,-.619+t*.34,.15*(t+1),.15*(t+1)+.002,'拉丝')
 plan.setdefault('下庭',[]).append([j,m0,width])
