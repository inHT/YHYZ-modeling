"""单坡屋盖高南低北。顶紧 T05 交界，西端挑台上方退檐。"""
level('RF',19.95)
replace('RF','长翼坡屋面')
y0=S-.86;y1=N+.86
def h(x,y):return 20.33+1.62*(y1-y)/(y1-y0)
def soff(x,y):return h(x,y)-.24
# 原坡角不动，只在西端挑台之上收回檐线，避免双重悬挑。
edge=rect(A-.90,E,y0,y1)-rect(A-1,A-.19,-20.88,-16.86)
prism('单坡屋面',edge,soff,h,'顶')
prism('外折边',((edge.buffer(.055,join_style=2)-edge)&rect(A-1,E,y0-.055,y1)),lambda x,y:soff(x,y)-.035,lambda x,y:np.minimum(h(x,y),21.95),'铁')
# 檐底靠墙留阴影，直接连接原坡底。
under=(edge-rect(A,E,S,N))
prism('檐底压条',under,lambda x,y:soff(x,y)-.033,soff,'陶')
# 带肋屋面板，顶部按控制标高削止。每组约 0.46 m。
for j,x in enumerate(mid(A-.18,E,143)):
    prism('立边'+str(j//24),rect(x-.011,x+.011,y0+.226,y1-.04),h,lambda x,y:h(x,y)+.018,'顶')
# 北檐集水槽和穿板预留。T06 顶面上方不设穿越西廊的雨水管。
drops=[-52.03,-28.93,-7.03,12.88]
holes=union_all([oval(x,y1+.131,.055,.055,24) for x in drops])
prism('北檐沟底',rect(A-.955,E,y1,y1+.262)-holes,20.062,20.092,'铁')
B('沟外翻边',A-.955,E,y1+.262,y1+.291,20.062,20.287,'顶')
for x in (A-.955,E-.029):B('沟端板',x,x+.029,y1,y1+.262,20.092,20.27,'铁')
for x in mid(A-.955,E,57):
 if min(abs(x-i) for i in drops)<.10:continue
 B('檐沟托座',x-.024,x+.024,y1,y1+.291,20.006,20.062,'钢')
 prism('檐底托板',rect(x-.024,x+.024,y1-.24,y1),20.006,lambda x,y:soff(x,y)-.033,'钢')
# 横管与弯头分段，底部接地漏台。立管在竖带旁单列布置。
for j,x in enumerate(drops):
 n='雨落'+str(j+1)
 y= N+.47 if j!=0 else N-.36
 # 方斗、短管、横向移位和立管上口。
 prism(n+'落斗',oval(x,y1+.131,.081,.081,24),19.84,20.062,'顶')
 B(n+'弯头',x-.069,x+.069,y-.069,y1+.20,19.705,19.84,'顶')
 prism(n+'立管',oval(x,y,.055,.055,24),.19,19.705,'影')
 for z in [1.16,4.68,8.74,12.49,16.52,19.26]:
    rim=oval(x,y,.069,.069,24)-oval(x,y,.055,.055,24)
    prism(n+'管箍',rim,z,z+.048,'钢')
    if j:
        u=y-.069;v=N+.19
        B(n+'箍座',x-.019,x+.019,v,u,z,z+.048,'钢')
    else:
        B(n+'箍座',x+.069,A,y-.019,y+.019,z,z+.048,'钢')
 B(n+'集水座',x-.128,x+.128,y-.128,y+.128,0,.19,'基')
