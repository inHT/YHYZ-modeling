"""将前庭白框扩至原模型两侧的突出面。按实景恢复连续带窗和窄竖窗。"""
level('EF',1.35)
# 与原门厅平台、阅读楼板分别接合，不重叠铺板。
for sg in [-1,1]:
 y0,y1=sorted([M+18*sg,M+39.6*sg])
 B('外框台基',E,F,y0,y1,0,1.35,'基')
 B('下层翼板',E,F-.31,y0,y1,6.97,7.20,'板')
 first,last=sorted([M+16.80*sg,M+18*sg])
 B('翼板内补',E,F-.31,first,last,6.97,7.2,'板')
for z in [11.10,15.]:
 B('临窗楼板',E,F-.31,A,D,z-.23,z,'板')
# 把横向带窗接通窄竖窗下边洞，层间深色背板藏住楼板。
front0=rect(A,D,1.35,15.)-rect(M-16.5,M+16.5,1.35,7.68)
slots=[]
for sign in [-1,1]:
 for step,wd in [(20.8,1.15),(23.5,1.15),(26.2,1.15),(33.6,2.10)]:
    yy=M+step*sign
    slots.append(rect(yy-wd/2,yy+wd/2,1.35,11.1))
    glass('通高窗',yy-wd/2,yy+wd/2,1.35,11.10,F-.127,F-.287,rows=[2.57,3.78,5.01,6.28,6.965,7.28,8.55,9.814],cols=2 if wd>2 else 1,shadow=[5])
# 窄窗台继续向下到室外基座的暗盘，避免在窗前另加厚楼板。
band=rect(M-34.65,M+34.65,11.1,12.34)
front0-=union_all(slots+[band])
# 在通长窗顶处分段，避免狭长的背面三角形。板缝仍按全高统一分仓。
panel('前庭外框墙体',front0 & rect(A,D,1.35,12.34),F-.31,F-.053,'墙')
for u,v in zip(lin(A,D,12),lin(A,D,12)[1:]):B('带窗过梁',F-.31,F-.053,u,v,12.34,15.,'墙')
plates('前庭外框',front0,F-.053,F)
glass('通长带窗',M-34.65,M+34.65,11.10,12.34,F-.128,F-.289,rows=2,cols=66)
for sg in [-1,1]:
 y0=A if sg<0 else D
 sidewall('折边',rect(E,F-.31,1.35,15)-union_all([rect(E,F-.31,z-.23,z) for z in [7.2,11.1,15]]),y0,sg,'Y',deep=.298)
# 门额后的两条短墙与通高大厅相连，侧翼楼板端头独立收边。
for sg in [-1,1]:
 ya,yb=sorted([M+sg*18,M+sg*16.8])
 B('高窗边梁',E,F-.31,ya,yb,7.2,7.42,'梁')
# 端墙、共用大厅和北侧坡廊。
level('EW',1.35)
for sign in [-1,1]:
 y0=N if sign>0 else S
 wall0=rect(W,E,1.35,18.67)-union_all([rect(W,E,z-.23,z) for z in H[1:-1]])
 for i,(z,hi) in enumerate(zip(H,H[1:])):
    # 玻璃压座与上亮随层高分别分格。
    for j,xx in enumerate([W+3.6,W+5.39,W+7.18,W+12.21,W+14.,W+15.79]):
        w0=.469;zt=min(z+3.45,hi-.46)
        wall0-=rect(xx-w0,xx+w0,z+.45,zt)
        glass('端窗',xx-w0,xx+w0,z+.45,zt,y0-sign*.116,y0-sign*.28,'Y',rows=[zt-.71])
    strip=rect(S+.31,A,1.35,14.77) if sign<0 else rect(D,N-.31,1.35,14.77)
 if sign>0:
    wall0-=rect(-133.755,-130.505,1.35,4.38)
    doors('北廊门',-132.13,1.35,N-.136,N-.27,'Y',width=2.20)
    for x1,x2 in [(-133.755,-133.23),(-131.03,-130.505)]:glass('北廊侧光',x1,x2,1.35,4.05,N-.126,N-.281,'Y')
    glass('北廊上亮',-133.755,-130.505,4.05,4.38,N-.126,N-.28,'Y',cols=3)
 sidewall('山墙',wall0,y0,sign,'Y')
 if sign<0:strip=rect(S+.31,A,1.35,14.77)
 else:strip=rect(D,N-.31,1.35,14.77)
 sidewall('端部退墙',strip-union_all([rect(S,N,z-.23,z) for z in H[1:-1]]),E)
# 西面与低厅共享墙。低厅屋盖以上开高窗，夹层出口对准两翼。
level('WW',1.35)
outerwall=rect(S+.31,N-.31,1.35,18.67)-union_all([rect(S+.31,N-.31,z-.23,z) for z in H[1:-1]])
cut=[rect(M-5,M+5,1.35,5.35)]
for sg in [-1,1]:
 yy=M+sg*26
 cut.append(rect(yy-1.25,yy+1.25,1.35,4.05))
 doors('侧厅门',yy,1.35,W+.04,W+.225,width=2.5,wood=True)
 yy=M+sg*20.5
 cut.append(rect(yy-1.05,yy+1.05,7.2,9.90))
 doors('夹层门',yy,7.20,W+.047,W+.223,width=2.1,wood=True)
# 长条阅览窗与隔断错开。
for idx,(z,zt) in enumerate([(12.27,14.38),(15.72,18.1)]):
 for j,yy in enumerate(mid(S+.84,N-.84,14)):
    if j in (0,13):continue
    cut.append(rect(yy-2.18,yy+2.18,z,zt))
    glass('西阅览窗',yy-2.18,yy+2.18,z,zt,W+.12,W+.26,cols=3,rows=[zt-.58])
sidewall('西墙',outerwall-union_all(cut),W,-1,deep=.30)
# 两侧折面只延伸至前框内口，避免透明带窗下出现横向空洞。
