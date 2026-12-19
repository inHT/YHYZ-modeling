"""门廊、双侧坡、侧翼构造。坐标与 P002 对位，拱腹以 03 弧线为准。"""
level('EN',.45)
replace('侧坡道','正面踏步','弧上支肋','框架柱','门厅侧翼')
# 侧坡在拱前先汇入水平转向平台，避开正对封闭侧窗的旧上口。
u=F-2.1;v=u-6.75
B('转向平台',u,F,M-10.9,M+10.9,0,.45,'铺')
g.flight('三级广阶',u-.60,M-7.45,14.9,0,.45,3,base=0,col='铺')
for side in (-1,1):
 l,r=sym(7.45,10.9,side)
 prism('缓坡',Polygon([(v,0),(u,0),(u,.45)]),l,r,'铺','Y')
 for j,dy in enumerate([7.54,10.81]):
    y=M+dy*side
    # 护轮坎及立柱沿坡顶延伸，内侧在平台转向处断开。
    def ramp(q,c):return (q-v)/15+c
    def profile(tag,c,h,w,col):
        prism(tag,Polygon([(q,ramp(q,h0)) for q,h0 in [(v,c),(u,c),(u,c+h),(v,c+h)]]),y-w/2,y+w/2,col,'Y')
    profile('坡道护轮',0,.105,.14,'基')
    for z in [.31,.51,.71,.926]:
        h=.048 if z>.9 else .024
        offset=.058 if z<.9 else 0
        y+=offset
        profile('坡道扶手',z,h,h,'钢')
        if j:B('平台返栏',u,F,y-h/2,y+h/2,.45+z,.45+z+h,'钢')
        y-=offset
    for x in mid(v,u,6)+[v+.055,u-.055]:
        prism('坡道扶柱',rect(x-.022,x+.022,y-.022,y+.022),lambda q,k:ramp(q,.105),lambda q,k:ramp(q,.926),'钢')
        for d in (.31,.51,.71):
            prism('坡道连接耳',rect(x-.014,x+.014,y+.022,y+.046),lambda q,k:ramp(q,d+.003),lambda q,k:ramp(q,d+.021),'钢')
    if j:
        B('平台矮坎',u,F,y-.07,y+.07,.45,.555,'基')
        for x in [u+1.05,F-.08]:
            post(x,y,.555,1.376,.044,tag='平台扶柱',col='钢')
            for d in (.31,.51,.71):B('平台连接耳',x-.014,x+.014,y+.022,y+.046,.453+d,.471+d,'钢')
# 保留原基座下部，面层正中嵌齐平的进门除尘带。踏步前缘开止滑槽。
replace('入口基座')
mat=rect(F+.32,A-.38,M-3.92,M+3.92)
apron=rect(F,A,M-16.2,M+16.2)
prism('入厅台基',apron,0,.405,'基')
prism('入厅磨石',apron-mat,.405,.45,'石')
prism('地垫边框',mat-mat.buffer(-.065,join_style=2),.405,.45,'钢')
prism('嵌入地垫',mat.buffer(-.065,join_style=2),.405,.45,'底')
# 入口首两级踏板各压入两道等长防滑条，两端与坡道间留出边距。
for i in range(2):
    for offset in (.045,.078):
        left=u-.6+i*.3+offset
        B('阶沿防滑条',left,left+.017,M-7.35,M+7.35,.15*(i+1),.15*(i+1)+.002,'缝')
# 拱后深色肋，按原弧背逐根裁切。侧柱从拱脚到横额通高。
R=10.8**2/(8*4.2)+2.1
alpha=acos((R-4.2)/(R+.48))
arc=[(M+(R+.48)*sin(w),.45+(R+.48)*cos(w)-(R-4.2)) for w in lin(-alpha,alpha,80)]
edge=arc[-1][0]-M
for y in mid(M-edge,M+edge,13):
 prism('退进弧肋',rect(y-.215,y+.215,.45,6.30)-Polygon(arc),F+.60,F+1.18,'拱','X')
# 暗底上分板，开窗部位切穿，所有接缝均露底。
def facing(tag,x,lo,hi,bt,tp,rows,cols,cut=Polygon()):
 for z0,z1 in zip(lin(bt,tp,rows),lin(bt,tp,rows)[1:]):
    for y0,y1 in zip(lin(lo,hi,cols),lin(lo,hi,cols)[1:]):
        q=rect(y0+.005,y1-.005,z0+.005,z1-.005)-cut
        prism(tag,q,x-.042,x,'瓷','X')
facing('檐额分板',F,M-16.2,M+16.2,6.30,8.62,4,26)
for s in (-1,1):
 y0,y1=sym(edge,edge+.77,s)
 B('拱脚包柱',F,F+1.25,y0,y1,.45,6.30,'缝')
 facing('门柱分板',F,y0,y1,.45,6.30,10,1)
 post(A-.48,M+s*15.65,.45,6.30,.86,tag='檐后柱')
 l,r=sym(10.91,16.2,s)
 holes=[(M+s*d,h) for d in (12.52,13.55,14.58) for h in (.73,3.56)]
 cuts=union_all([rect(y-.335,y+.335,h,h+2.52) for y,h in holes])
 prism('侧翼洞墙',rect(l,r,.45,6.3)-cuts,F,F+.50,'缝','X')
 facing('侧墙分板',F,l,r,.45,6.3,10,4,cuts.buffer(.004,join_style=2))
 # 侧窗是成排的两段窄窗，玻璃内退，横梃分片。
 for j,(y,h) in enumerate(holes):
    op=rect(y-.335,y+.335,h,h+2.52)
    g1=rect(y-.28,y+.28,h+.055,h+1.775)
    g2=rect(y-.28,y+.28,h+1.83,h+2.465)
    key='W2侧窗'+('北' if s>0 else '南')+str(j+1)
    prism(key+'框',op-(g1|g2),F+.12,F+.215,'铁','X')
    prism(key+'玻璃',g1|g2,F+.16,F+.168,'窗','X')
    B('外挑窗台',F-.086,F+.12,y-.332,y+.332,h,h+.035,'钢')
 # 返墙、花格和顶下纵梁，柱脚与边墩对齐。
 ll,rr=sym(15.9,16.2,s)
 B('翼端返墙',F+.50,A-.91,ll,rr,.45,6.30,'瓷')
 ll,rr=sym(10.91,11.13,s)
 B('侧厅边梁',F+.50,A,ll,rr,5.76,6.30,'墙')
 B('花格下槛',F+.50,A,ll,rr,.45,.68,'基')
 for x in mid(F+.50,A,20):
    B('透空花格立框',x-.03,x+.03,ll,ll+.12,.68,5.76,'墙')
 for z in mid(.68,5.76,19):
    B('花格横片',F+.50,A,ll+.12,rr,z-.03,z+.03,'墙')
 for x in mid(F+1.25,A,30):
    B('门廊条顶',x-.029,x+.029,M-10.91,M+10.91,6.10,6.3,'板') if s==1 else None
# 把拱上支肋与浅色门柱分开。分段缝沿拱圈放射。
for i in range(4,80,4):
 inner=acos((R-4.2)/R)
 points=[(M+(R+d)*sin(w),.45+(R+d)*cos(w)-(R-4.2)) for d,ang in [(0,inner),(.48,alpha)] for w in [ang*(i/40-1)]]
 seg=LineString(points).buffer(.006,cap_style=2)
 prism('拱圈径缝',seg,F+.097,F+.10,'铁','X')
# 前框外沿是深色金属折边。
B('檐口下折',F-.272,F-.25,M-16.38,M+16.38,8.545,8.66,'铁')
B('檐口上盖',F-.32,F-.25,M-16.38,M+16.38,8.66,8.85,'顶')
for s in [-1,1]:
 B('檐口端折',F-.25,A,*sym(16.38,16.43,s),8.56,8.85,'铁')
# P002 可辨校名，以本机楷体近似字形，只生成可替换外形，不写入字体库。
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
font=TTFont('C:/Windows/Fonts/simkai.ttf');gs=font.getGlyphSet()
class Glyph(BasePen):
 def __init__(self):
    super().__init__(gs);self.q=Polygon()
 def _moveTo(self,pt):self.pts=[pt]
 def _lineTo(self,pt):self.pts.append(pt)
 def _qCurveToOne(self,b,c):
    a=np.array(self.pts[-1])
    for i in [.25,.5,.75,1.]:self.pts.append(tuple((1-i)**2*a+2*(1-i)*i*np.array(b)+i*i*np.array(c)))
 def _closePath(self):
    if len(self.pts)>2:self.q=self.q.symmetric_difference(Polygon(self.pts).buffer(0))
for i,c in enumerate('浙江省杭州第二中学余杭学校'):
 pen=Glyph();gs[font.getBestCmap()[ord(c)]].draw(pen)
 q=affinity.translate(affinity.scale(pen.q,-1.16/256,.995/256,origin=(128,128)),M+(6-i)*1.31-128,7.45-128)
 q=q.buffer(.003,quad_segs=2).simplify(.002)
 prism('校名替换字面',q,F-.086,F-.042,'金','X')
