"""横向门额。P104 竖肋包过下缘，P019 校内侧重复这一做法。"""
level('BM',7.2)
# 梁、梁间封底与两端承托。净空按原工程两道复测线保留。
for y in [-2.25,2.25]:B('门梁',-A,A,y-.42,y+.42,7.2,7.54,'炭')
B('中间封底',-A,A,-2.67,2.67,7.54,7.725,'铁')
for u1,u2 in [(-5.69,-2.67),(2.67,5.56)]:
 B('进深底板',-A,A,u1,u2,7.36,7.725,'炭')
B('门额内梁',-A,A,-5.69,5.56,7.725,10.87,'拱')
# 前后翼部的水平包梁，靠折墙一侧随墙折入。以面板厚度为界。
for sg in [-1,1]:
 t=A;edge=19.2
 apronwall=Polygon([(A,-5.69),(edge,-5.69),(edge,fold(edge)),(elbow,front),(A,front)])
 rearwing=rect(A,edge,rear,5.56)
 for i,sh0 in enumerate([apronwall,rearwing]):
    q=affinity.scale(sh0,sg,1,origin=(0,0))
    prism('门额翼底',q,7.36,7.725,'炭')
    prism('侧耳内梁',q,7.725,10.87,'拱')
# 结构封边、泛水和抬起的压顶。
full=union_all([rect(-A,A,-5.69,5.56),apronwall,rearwing,affinity.scale(apronwall,-1,1,origin=(0,0)),affinity.scale(rearwing,-1,1,origin=(0,0))])
prism('梁顶防水',full,10.87,lambda x,y:10.906+.009*(y+5.69),'顶')
prism('门额顶包边',full-full.buffer(-.145,join_style=2),lambda x,y:10.906+.009*(y+5.69),11.073,'炭')
B('顶沟',-18.91,18.91,-5.50,-5.311,lambda x,y:10.906+.009*(y+5.69),10.937,'槽')
for x in [-18.77,18.77]:pole('暗排口',x,-5.4,10.937,10.968,.075,'铁')
level('FN',7.2)
# 一百二十八根铝肋，抬顶处包过檐边，立缝延续至底部。中线落在两肋之间。
for side in [-1,1]:
 yn=-5.69 if side<0 else 5.56
 tag='临街' if side<0 else '背街'
 y1,y2=sorted([yn,yn+side*.086])
 B(tag+'铝背板',-19.2,19.2,y1,y2,7.33,11.032,'暗槽')
 for k,x in enumerate(mid(-19.2,19.2,128)):
    edge0,edge1=sorted([yn+side*.086,yn+side*.348])
    B(tag+'竖肋%03d'%k,x-.073,x+.073,edge0,edge1,7.20,11.10,'肋')
    B(tag+'肋帽',x-.073,x+.073,y1,y2,11.032,11.10,'肋')
    B(tag+'肋脚',x-.073,x+.073,y1,y2,7.20,7.33,'肋')
    # 内缘将折回的肋截到斜墙面。避免方端嵌入墙内。
    if side<0:
        foot=rect(x-.073,x+.073,-5.69,-2.67)
        if abs(x)+.073>A:foot=foot-(outer if x>0 else affinity.scale(outer,-1,1,origin=(0,0)))
    else:
        foot=rect(x-.073,x+.073,2.67,5.56)
        if abs(x)+.073>A:foot=foot-(outer if x>0 else affinity.scale(outer,-1,1,origin=(0,0)))
    prism(tag+'檐底肋',foot,7.212,7.36,'肋')
    plan['肋位'].append([tag,x,edge0,edge1])
# 内口底面格栅、嵌灯，间距对齐竖肋。
for x in mid(-9.,9.,60):
 B('门洞格栅',x-.062,x+.062,-1.83,1.83,7.391,7.54,'格栅')
for y in (-2.25,2.25):
 for x in (-6.9,-3.9,3.9,6.9):
    trim('嵌灯托',x,y,7.177,1.20,.139,.023,'铁')
    trim('嵌灯',x,y,7.169,1.1,.108,.008,'暖光')
