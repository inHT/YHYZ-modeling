"""保留西厅的六边轮廓、原基坑和座台，折角按同一条外轮廓的里外侧放样。"""
level('HL',1.35)
inner=ol.buffer(-.31,join_style=2)
base0=ol-pit.buffer(.32,join_style=2)
prism('环厅底座',base0,0,1.12,'基')
# 转角构造在局部平面放样，再沿原墙段转换坐标。西侧折墙的首层不对舞台开窗。
plan['折窗']=[];plan['折门']=[]
corn=np.array(ol.exterior.coords);ic=np.array(inner.exterior.coords)
def segment(i0):
 first,last=corn[i0:i0+2]
 uv=last-first;length=np.linalg.norm(uv);uv/=length
 inward=np.array([uv[1],-uv[0]])
 def xy(x,y):return first+uv*x+inward*y
 lo=np.dot(ic[np.argmin(np.linalg.norm(ic-first,axis=1))]-first,uv)
 hi=np.dot(ic[np.argmin(np.linalg.norm(ic-last,axis=1))]-first,uv)
 # 与东段共墙的两端收平，里皮同样到 W。
 if i0==0:lo=0.
 if i0==4:hi=length
 tag=['南门','西南折面','西山墙','西北折面','北门'][i0]
 counts={k:len(vals) for k,vals in g.C.items()}
 nw=len(plan['窗']);nd=len(plan['门'])
 level('WL',1.35)
 wall0=rect(.55,length-.55,1.35,11.07)
 dp=.30 if i0==2 else .31
 ang=np.arctan2(18.98,19.71)
 if i0==2:lo=.31*sqrt(2)-.30;hi=length-(.31-.30*sin(ang))/cos(ang)
 elif i0==1:hi=length-(.30*sqrt(2)-.31)
 elif i0==3:lo=(.30-.31*sin(ang))/cos(ang)
 for shape in [Polygon([(0.,0.),(.55,0.),(.55,dp),(lo,dp)]),Polygon([(length-.55,0.),(length,0.),(hi,dp),(length-.55,dp)])]:
    prism(tag+'斜接角',shape,1.35,11.07,'面')
 if i0 in [0,4]:
    midx=length/2
    wall0-=rect(midx-3.6,midx+3.6,1.35,5.48)
    doors(tag+'入口',midx,1.35,.126,.267,'Y',width=2.4)
    for a0,a1 in [(-3.6,-1.2),(1.2,3.6)]:glass(tag+'侧光',midx+a0,midx+a1,1.35,4.05,.124,.268,'Y',cols=2)
    glass(tag+'门顶亮',midx-3.6,midx+3.6,4.05,5.48,.124,.268,'Y',cols=6)
    wall0-=rect(1.14,length-1.14,7.86,9.76)
    glass(tag+'上窗',1.14,length-1.14,7.86,9.76,.134,.282,'Y',cols=6,rows=[9.21])
 elif i0 in (1,3):
    # 从两翼门厅向厅后过渡，通高玻璃和窄窗分组。
    for offset in [2.37,7.32,12.27]:
        cx=offset if i0==1 else length-offset
        wall0-=rect(cx-1.539,cx+1.539,1.88,6.42)
        glass(tag+'前厅玻璃',cx-1.539,cx+1.539,1.88,6.42,.141,.297,'Y',cols=3,rows=[2.67,5.44])
        wall0-=rect(cx-1.539,cx+1.539,7.86,9.76)
        glass(tag+'高侧窗',cx-1.539,cx+1.539,7.86,9.76,.141,.297,'Y',cols=3)
        B(tag+'窗台',cx-1.595,cx+1.595,-.098,0,1.754,1.879,'砂岩')
        B(tag+'窗眉',cx-1.65,cx+1.65,-.39,0,6.426,6.518,'炭')
        for v0 in mid(cx-1.25,cx+1.25,6):
            B(tag+'遮阳片',v0-.038,v0+.038,-.255,0,6.518,7.75,'暖木')
    for off in [17.,18.65,20.30]:
        cx=off if i0==1 else length-off
        wall0-=rect(cx-.441,cx+.441,3.12,6.14)
        glass(tag+'侧竖窗',cx-.441,cx+.441,3.12,6.14,.12,.27,'Y',rows=[5.46])
 else:
    for k0,x1 in enumerate(mid(1.14,length-1.14,14)):
        wall0-=rect(x1-.604,x1+.604,7.58,9.72)
        glass(tag+'高窗',x1-.604,x1+.604,7.58,9.72,.137,.287,'Y',rows=[9.08])
        for uu in [x1-.742,x1+.742]:B(tag+'窗侧框',uu-.05,uu+.05,-.197,0,7.36,9.80,'钢')
    for cx in [2.14,length-2.14]:
        wall0-=rect(cx-.61,cx+.61,2.36,5.45)
        glass(tag+'后台窗',cx-.61,cx+.61,2.36,5.45,.13,.26,'Y',rows=2)
    um=M-24.82
    wall0-=rect(um-1.1,um+1.1,1.35,4.05)
    doors('后台外门',um,1.35,.126,.267,'Y',width=2.2)
 sidewall(tag,wall0,0,-1,'Y',deep=.30 if i0==2 else .31)
 # 局部 y 轴取向为向内，恢复全局时重新校正面绕序。
 for key,ls in g.C.items():
    for ix in range(counts.get(key,0),len(ls)):
        verts,faces=ls[ix];pts=np.array(verts)
        pts[:,:2]=first+pts[:,0:1]*uv+pts[:,1:2]*inward
        ls[ix]=(pts.round(6).tolist(),[q[::-1] for q in faces])
 for lab,entry,cutoff in [('折窗','窗',nw),('折门','门',nd)]:
    for nm,axis,u,z,aa,bb in plan[entry][cutoff:]:
        plan[lab].append([nm,*xy(u+(.333 if lab=='折门' else 0),aa-.017),z+1.71 if lab=='折门' else z,*inward,.017+(bb-aa)*(.37 if lab=='折门' else .29)])
    del plan[entry][cutoff:]
for j0 in range(5):segment(j0)
# 南北次入口与两侧供夹层使用的楼梯，踏步起点落在外门平台。
level('LB',1.35)
mx=(W-152.57)*.5
for sg,yy in [(-1,5.11),(1,84.68)]:
 ya,yb=sorted([yy,yy+sg*2.93])
 B('侧门平台',mx-4.54,mx+4.54,ya,yb,0,1.35,'浅石')
 flight('侧门大阶',yy+sg*5.33,mx-3.75,7.5,0,1.35,9,sg=-sg,axis='X',base=0)
 for j in range(8):plan['踏步'].append([mx,yy+sg*(5.18-.3*j),.15*(j+1)])
 for side in [-1,1]:
    xx=mx+side*3.68
    for j in [0,3,7]:
        u=yy+sg*(5.18-.3*j);h0=.15*(j+1)
        pole('石阶手柱',xx,u,h0,h0+.955,.025)
    rod('石阶手栏',(xx,yy+sg*5.18,1.105),(xx,yy+sg*3.08,2.155),.026,'钢')
    fence('侧平台栏',mx+side*4.477,yy+sg*.11,mx+side*4.477,yy+sg*2.86,1.35,1.35,1.25)
 # 轻薄金属挑檐及两根后拉杆
 B('侧檐底板',mx-4.58,mx+4.58,ya,yb,5.724,5.886,'炭')
 B('侧檐封边',mx-4.58,mx+4.58,ya,yb,5.886,5.942,'钢')
 for xx in [mx-3.62,mx+3.62]:
    rod('拉杆',(xx,yy+sg*.063,7.36),(xx,yy+sg*2.46,5.942),.029,'钢')
    trim('拉座',xx,yy+sg*.042,7.256,.172,.084,.21,'嵌')
 for xx in mid(mx-4.42,mx+4.42,36):
    B('侧檐木格',xx-.048,xx+.048,ya,yb,5.67,5.724,'橡木')

B('后台出挑平台',-174.86,-172.28,M-2,M+2,0,1.35,'浅石')
flight('后台外阶',-177.26,M-1.54,3.08,0,1.35,9,base=0)
B('后台雨篷',-174.86,-172.28,M-2,M+2,4.32,4.51,'炭')
for side in [-1,1]:
 yy=M+side*1.86
 fence('后门临边',-174.80,yy,-172.36,yy,1.35,1.35,1.25,False)
for j in range(8):plan['踏步'].append([-177.11+j*.30,M,.15*(j+1)])

# 高窗下的连续出檐、后门框和防雨窄肋，末端不跨出折角。
B('高窗下缘',-172.63,-172.28,25.71,64.82,7.27,7.348,'炭')
for vy in mid(25.96,64.52,28):
 B('下缘托片',-172.54,-172.28,vy-.044,vy+.044,7.106,7.27,'钢')
for sg in [-1,1]:
 yy=M+sg*2.16
 trim('后门框柱',-172.478,yy,0,.396,.32,4.51,'嵌')
 for delta in ([.73,1.18,1.63] if sg>0 else []):
    xx=-172.28-delta
    trim('后门檐灯',xx,M,4.296,.074,3.66,.024,'光')
 for band in range(3):
    y0=M+sg*(5.2+band*4.44)
    for step in range(8):
        yy=y0+sg*(step-3.5)*.185
        trim('西墙装饰肋',-172.373,yy,2.35,.186,.075,3.91,'橡木')

for sg in [-1,1]:
 yy=M+sg*1.47
 for j in [0,4,7]:
    pole('后阶端柱',-177.11+j*.30,yy,.15*(j+1),.15*(j+1)+.937,.025)
 rod('后台梯栏',(-177.11,yy,1.087),(-175.01,yy,2.137),.029,'钢')
