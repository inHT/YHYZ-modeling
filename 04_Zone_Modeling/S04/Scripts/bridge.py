"""直段车口，按原模型两处短梯和 P056 的折线梁、檐底格片分层制作。"""
reset(1)
def upper(t):return 5.18-.83*np.clip((np.abs(t)-3.5)/1.4,0,1)
def sub(t):return upper(t)-.58
def lateral(x,y,z,h,a,b,c,tag):
 # y 是终点，x 是起点；允许顶、底沿车口剖面线性放样。
 lo=z if callable(z) else lambda t:z
 hi=h if callable(h) else lambda t:h
 g.prism(tag,Polygon([(Y+x,lo(x)),(Y+y,lo(y)),(Y+y,hi(y)),(Y+x,hi(x))]),a,b,c,'X')
# 车行接地层。道路基准不作布尔改动。
B('车道薄面',X-10.6,X+10.6,Y-3.45,Y+3.45,0,.012,'路')
for sg in [-1,1]:
 def ds(a,b):return sorted([Y+sg*a,Y+sg*b])
 for q in [2.95,3.19]:B('路缘标带',X-10.6,X+10.6,*ds(q-.044,q+.044),.012,.014,'米砖')
 for k in range(2):
    lo,hi=ds(3.45+.33*k,3.78+.33*k)
    B('下路踏步',A,B0,lo,hi,0,.15*(k+1),'阶')
    B('踏步防滑条',A+.147,B0-.147,*ds(3.47+.33*k,3.51+.33*k),.15*(k+1),.15*(k+1)+.002,'嵌')
 for x0,x1 in [(X-10.6,A),(B0,X+10.6)]:
    B('路缘石',x0,x1,*ds(3.45,3.64),0,.165,'花岗')
# 居中车道分隔线。
B('路心标线',X-10.6,X+10.6,Y-.046,Y+.046,.012,.014,'暖木')
reset(2)
cut=[-4.9,-3.5,3.5,4.9]
# 中段与两头共用楼板顶，折梁下缘和吊顶底部标高 4.60 m。
lateral(-3.5,3.5,4.81,5.18,A,B0,'板','车口平板')
for side in [-1,1]:
 yy=lambda t:Y+side*t
 for k in range(4):
    a,b=sorted([side*(3.5+k*.35),side*(3.85+k*.35)])
    z=5.18-.166*(k+1)
    lateral(a,b,lambda u:sub(u)+.21,z,A,B0,'阶','桥梯踏板')
    lo,hi=sorted([yy(3.79+k*.35),yy(3.832+k*.35)])
    B('桥梯防滑条',A+.63,B0-.63,lo,hi,z,z+.002,'嵌')
 a,b=sorted([yy(3.43),yy(3.47)])
 B('桥头防滑条',A+.63,B0-.63,a,b,5.18,5.182,'嵌')
# 穿车口托梁，三段折线，木片从两侧延续到桥底。
for a,b in zip(cut,cut[1:]):
 for x0,x1 in [(A,A+.683),(B0-.683,B0)]:
    lateral(a,b,lambda x:sub(x)+.089,lambda x:sub(x)+.21,x0,x1,'瓷','桥底折梁')
    lateral(a,b,lambda x:sub(x)+.070,lambda x:sub(x)+.089,x0+.035,x1-.035,'嵌','折梁阴线')
    lateral(a,b,sub,lambda x:sub(x)+.070,x0+.016,x1-.016,'瓷','桥底收口')
 lateral(a,b,lambda u:sub(u)+.158,lambda u:sub(u)+.21,A+.683,B0-.683,'暗槽','桥底衬板')
 # 每段独立放样，格片沿行驶方向布置，两边底标高随折梁变化。
 for t in mid(a,b,54 if a==-3.5 else 13):
    lateral(t-.019,t+.019,sub,lambda u:sub(u)+.158,A+.683,B0-.683,'格栅','桥底格片')
# 直排灯具嵌入格片之间，背部紧贴暗底。
for k in [-21,-9,9,21]:
 yc=Y+k*7/54
 B('桥洞灯槽',X-.91,X+.91,yc-.035,yc+.035,4.619,4.758,'铝')
 B('桥洞光带',X-.882,X+.882,yc-.028,yc+.028,4.608,4.619,'光')
 plan['照明'].append([X,yc,4.608])
# 两道端梁用同一截面，不给车口中心额外加深。
for x0,x1 in [(A+.10,A+.64),(B0-.64,B0-.10)]:
 for sg in [-1,1]:
    lo,hi=sorted([Y+sg*4.93,Y+sg*5.57])
    floor(1);B('车口石脚',x0-.032,x1+.032,lo-.03,hi+.03,.45,.616,'花岗')
    B('车口边柱',x0,x1,lo,hi,.616,3.77,'肋')
    plan['柱'].append([(x0+x1)*.5,(lo+hi)*.5,.616,3.77])
plan['过车']=[X,Y,6.9,4.6,5.18]
