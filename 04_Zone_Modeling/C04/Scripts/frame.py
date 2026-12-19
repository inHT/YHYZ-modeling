"""梁底受既有道路控制。将整块代理桥板分为边梁、纵横梁、环梁、面板与两端的缝。"""
deck=outline(A,D,u,v)
prism('跨路桥面结构板',deck,5.30,5.55,'板')
# 两端承台、剪力传递梁与伸缩空隙。西端接已建 T05 承梁，东端接路肩柱。
for side,edge,sign in [('西',W,1),('东',E,-1)]:
 def xr(a,b):return sorted((edge+sign*a,edge+sign*b))
 def plate(tag,start,end,bottom,top,col,lo=u,hi=v):
    B('跨路桥面'+side+tag,*xr(start,end),lo,hi,bottom,top,col)
 plate('缝底胶条',0,.04,4.871,4.895,'缝')
 plate('缝内衬',0,.04,5.258,5.30,'缝')
 plate('滑动座',0,.146,5.55,5.605,'铁')
 plate('固定边',0,.016,5.605,5.65,'钢')
 plate('止水条',.016,.044,5.605,5.65,'缝')
 plate('防滑盖板',.044,.136,5.605,5.65,'钢')
 plate('弹性收边',.136,.146,5.605,5.65,'缝')
 for y0 in [u,v-.034]:plate('边封',0,.04,4.895,5.258,'铁',y0,y0+.034)
# 侧梁外口内收，板端白色翻边投出一道阴影。
for side,l,h in [('南',u+.058,u+.638),('北',v-.638,v-.058)]:
 B(side+'边梁',A,D,l,h,4.85,5.30,'墙')
for side,l,h in [('南',u,u+.058),('北',v-.058,v)]:
 B(side+'底口线',A,D,l,h,5.238,5.30,'瓷')
lo=u+.638;hi=v-.638
xw=27.926;xe=34.122
B('西侧系梁',A,xw,lo,hi,4.85,5.30,'墙')
B('看台侧系梁',xe,D,lo,hi,4.85,5.30,'墙')
field=rect(xw,xe,lo,hi)
if j==1:
 strip('椭圆洞口环梁',0,.355,4.85,5.30,'墙')
 field=field-loop(.355)
 cross=[m-6.57,m-3.10,m,m+3.10,m+6.57]
else:cross=[m]
for yc in cross:
 girder=rect(xw,xe,yc-.196,yc+.196)
 cut('跨路主梁',field&girder,4.85,5.30,'墙')
 field=field-girder
for x in [29.32,32.73]:
 cut('板下次梁',field&rect(x-.122,x+.122,lo,hi),4.971,5.30,'瓷')
# 支柱净离道路边线，柱冠托在东侧系梁或边梁上。
for idx,y in enumerate(ys):
 x=34.653
 tag='支柱'+str(idx+1)
 plan['支承'].append([j+1,x,y])
 B(tag+'石基',x-.258,x+.258,y-.267,y+.267,0,.21,'基')
 B(tag+'柱身',x-.235,x+.235,y-.24,y+.24,.21,4.725,'墙')
 B(tag+'承压板',x-.258,x+.258,y-.27,y+.27,4.725,4.773,'板')
 B(tag+'支座',x-.201,x+.201,y-.23,y+.23,4.773,4.832,'缝')
 B(tag+'顶托',x-.224,x+.224,y-.249,y+.249,4.832,4.85,'钢')
 # 竖管在路肩一侧沿柱背转落，接口止于地面。
 sg=-1 if idx==len(ys)-1 else 1
 dx=x+.006;dy=y+sg*.354
 prism(tag+'管脚',oval(dx,dy,.087,.087,24),0,.167,'基')
 prism(tag+'雨水管',oval(dx,dy,.055,.055,24),.167,4.77,'瓷')
 prism(tag+'雨水套筒',oval(dx,dy,.073,.073,24),4.77,4.85,'铁')
 for ht in [.48,2.18,3.91,4.63]:
    prism(tag+'管箍',oval(dx,dy,.065,.065,24)-oval(dx,dy,.055,.055,24),ht,ht+.038,'钢')
    B(tag+'箍座',dx-.021,dx+.021,*sorted([y+sg*.24,dy-sg*.065]),ht,ht+.038,'钢')
# 梁间线灯安装到板底，避开环口、梁和既有净高线。
for yc in ([m-5.546,m+5.546] if j==1 else [m-1.49,m+1.49]):
 for x in [28.62,33.43]:
    B('板底灯座',x-.079,x+.079,yc-.467,yc+.467,5.245,5.30,'铁')
    B('板底灯片',x-.057,x+.057,yc-.437,yc+.437,5.231,5.245,'光')
# 中间保存也保证完整步行面。
if 'paving' not in plan['模块']:
 prism('跨路桥面临时面层',outline(W+.146,E-.146,u,v),5.55,5.65,'铺')
