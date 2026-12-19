"""东廊屋面。四翼坡线直接延长到东侧，院间板向下一翼高边上升。
谷底用带纵坡的下凹金属槽接到东侧，保留西边已接各翼的局部收水斗。"""
level('RF',19.95)
retire('T05_RF_(?:纵廊坡屋面|山尖封墙|顶层垫墙|纵廊立边.*|封山泛水|山檐底|东檐底|交接[1-4](?:翼端顺水片|高侧翻边)|通廊沟底|通廊滴边|沟堵头|托带|吊托|东雨水.*)')
q=X+.28
profile=[]
for y in plan['翼轴']:profile.extend([[round(y-8.16,4),21.95],[round(y+8.16,4),20.33]])
plan['折点']=profile
plan['方窗']=[]
valleys=[v[0] for v in profile[1:-1:2]]
val=.207
cw=.137
# 三处谷槽沿 X 跨度找坡，槽底的下层板和墙体封闭到檐底。
def bed(x,y):return 20.263-.0042*(x-E)
for k,((a,za),(b,zb)) in enumerate(zip(profile,profile[1:])):
 wing=k%2==0
 name=('翼坡' if wing else '院坡')+str(k//2+1)
 def h(x,y):return za+(y-a)*(zb-za)/(b-a)
 def zoff(d):
    return lambda x,y:h(x,y)+d
 lo=a+(0 if k==0 else cw if wing else val)
 hi=b-(0 if k==6 else val if wing else cw)
 prism(name+'金属屋盖',rect(E,q,lo,hi),zoff(-.24),h,'顶')
 # 立缝方向顺新坡，脊端和沟端留出折边。
 for x in mid(E+.061,q-.055,31):
    bottom=max(lo,a+.274);top=min(hi,b-.274)
    prism(name+'顺坡立边',rect(x-.012,x+.012,bottom,top),h,zoff(.018),'顶')
 # 东侧与院侧泛水跟随坡度，薄深色滴边下方为白色檐底。
 prism(name+'场侧折边',rect(q,q+.038,lo,hi),zoff(-.101),h,'铁')
 prism(name+'场侧衬边',rect(q,q+.026,lo,hi),zoff(-.252),zoff(-.101),'瓷')
 if not wing:
    # 紧靠任一翼的泛水皆止于所属边线之内。
    prism(name+'内檐滴边',rect(E-.033,E,lo+.10,hi),zoff(-.112),h,'铁')
    prism(name+'内檐板',rect(E-.024,E,lo+.10,hi),zoff(-.24),zoff(-.112),'瓷')
 else:
    # 保留 T01 金属边现状，其余三翼与本区直接拼至同一标高。
    prism(name+'接缝扣片',rect(E-.092,E+.058,max(lo,a+.32),min(hi,b-.29)),h,zoff(.018),'顶')
 # 分两片盖住每道脊，压盖嵌入板面，控制顶标高。
 for left in (True,False):
    if left and k==0 or not left and k==6:continue
    ra,rb=(a,lo) if left else (hi,b)
    peak=wing==left
    if peak:
        prism(name+'脊下板',rect(E,q,ra,rb),zoff(-.24),zoff(-.034),'顶')
        prism(name+'脊压盖',rect(E,q+.038,ra,rb),zoff(-.034),h,'脊')
        prism(name+'压盖端头',rect(q,q+.038,ra,rb),zoff(-.101),zoff(-.034),'铁')
        prism(name+'脊端衬边',rect(q,q+.026,ra,rb),zoff(-.252),zoff(-.101),'瓷')
    else:
        # 两外沿翻边包槽口，内侧形成宽 370 mm 的浅凹槽。
        prism(name+'承沟基板',rect(E,q,ra,rb),zoff(-.24),bed,'顶')
        prism(name+'谷槽',rect(E,q,ra,rb),bed,lambda x,y:bed(x,y)+.014,'铁')
        rr,rs=(rb-.022,rb) if left else (ra,ra+.022)
        prism(name+'谷口收边',rect(E,q,rr,rs),lambda x,y:bed(x,y)+.014,h,'钢')
        prism(name+'西堵',rect(E,E+.026,ra,rb-.022) if left else rect(E,E+.026,ra+.022,rb),lambda x,y:bed(x,y)+.014,h,'铁')
        prism(name+'谷下衬边',rect(q,q+.026,ra,rb),zoff(-.252),bed,'瓷')
 # 扣合东檐内面，末端墙底贴原屋顶封板。高点下开真实洞口。
 start=max(S,a);end=min(N,b)
 edge=Polygon([(start,19.95),(end,19.95),(end,h(0,end)-.24),(start,h(0,start)-.24)])
 if wing:
    c=a+1.96;low=20.17;high=21.102
    opening=rect(c-.466,c+.466,low,high)
    edge=edge-opening
    inside=opening.buffer(-.065,join_style=2)
    prism(name+'方窗外框',opening-inside,X-.155,X-.074,'铁','X')
    inner=inside.buffer(-.032,join_style=2)
    prism(name+'方窗压条',inside-inner,X-.141,X-.094,'钢','X')
    prism(name+'方窗玻璃',inner,X-.124,X-.112,'窗','X')
    prism(name+'方窗台',Polygon([(X-.074,low),(X+.043,low),(X+.043,low+.018),(X-.074,low+.03)]),c-.464,c+.464,'钢','Y')
    plan['方窗'].append([c,(low+high)/2])
 prism(name+'临场封墙',edge,X-.30,X,'墙','X')
 prism(name+'院面封墙',rect(E,E+.30,start,end),19.95,zoff(-.24),'墙')
 if k in (0,6):
    l,r=(S,S+.30) if k==0 else (N-.30,N)
    prism(name+'端头实墙',rect(E+.3,X-.3,l,r),19.95,zoff(-.24),'墙')
    l,r=(a,S) if k==0 else (N,b)
    prism(name+'山檐底板',rect(E,X,l,r),zoff(-.273),zoff(-.24),'瓷')
 prism(name+'场侧檐底',rect(X,q,a,b),zoff(-.264),zoff(-.24),'瓷')
# 南端包边，北端接翼低边沟，保持原 T04 雨斗、接头和向 C03 偏移的立管。
a0=profile[0][0];b0=profile[-1][0]
B('南端檐封',E,q+.038,a0-.047,a0,21.674,21.95,'铁')
d=X+.147;outY=109.03
prism('北端低檐槽',rect(E,q,b0,b0+.262)-oval(d,b0+.131,.065,.065,24),20.062,20.092,'铁')
B('北端滴边',E,q,b0+.262,b0+.29,20.062,20.288,'顶')
B('北端沟挡',q-.024,q,b0,b0+.262,20.092,20.288,'顶')
for x in mid(E,q,14):
 if abs(x-d)<.21:continue
 B('北端沟托',x-.025,x+.025,b0,b0+.29,20.008,20.062,'钢')
 prism('北端檐托',rect(x-.025,x+.025,b0-.155,b0),20.008,lambda x,y:20.33+1.62*(b0-y)/16.32-(.273 if x[0]<X else .264),'钢')
# 每个谷口一个外接雨斗，末端北檐单独收水。第二谷口弯到外机以北。
drops=[-5.71,33.235,70.94,outY];plan['雨水管']=drops
for j,y in enumerate(drops):
 n='折檐落水'+str(j+1);x=X+.163
 if j!=3:
    u=valleys[j];t=q+.164
    # 敞口方斗，开落水孔，槽底越过封板滴入斗内。
    well=rect(q+.034,q+.322,u-.246,u+.246)
    hole=oval(t,u,.065,.065,24)
    prism(n+'斗底',well-hole,19.957,19.985,'顶')
    prism(n+'斗壁',well-well.buffer(-.024,join_style=2),19.985,20.178,'顶')
    prism(n+'引水舌',rect(q,q+.152,u-.185,u+.185),bed,lambda x,y:bed(x,y)+.014,'铁')
    prism(n+'承接',oval(t,u,.081,.081,24),19.829,19.957,'铁')
    B(n+'弯头',x-.067,t+.082,u-.069,u+.069,19.69,19.829,'顶')
    if y>u+.1:B(n+'避让段',x-.067,x+.067,u+.069,y+.069,19.69,19.829,'顶')
 else:
    prism(n+'角斗',oval(d,b0+.131,.086,.086,24),19.83,20.062,'铁')
    B(n+'转角',x-.088,x+.072,y-.07,b0+.214,19.69,19.83,'顶')
 prism(n+'立管',oval(x,y,.055,.055,24),.18,19.69,'影')
 for z in [1.24,5.07,9.02,12.89,16.72,19.38]:
    prism(n+'管箍',oval(x,y,.068,.068,24)-oval(x,y,.055,.055,24),z,z+.044,'钢')
    B(n+'托座',X,x-.068,y-.017,y+.017,z,z+.044,'钢')
 B(n+'落座',x-.118,x+.118,y-.118,y+.118,0,.18,'基')
