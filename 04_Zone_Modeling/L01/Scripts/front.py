"""中央入口沿原弧带的 80 分段裁切肋脚。"""
level('EN',1.35)
def crownarc():
 rr=18.05;lim=math.acos(12.6/rr)
 return Polygon([(M+rr*sin(t),1.35+rr*cos(t)-12.60) for t in lin(-lim,lim,80)])
arc0=crownarc()
for j in range(-8,9):
 yy=M+j*2.0
 prism('弧上竖肋%02d'%(j+9),rect(yy-.32,yy+.32,1.35,7.68)-arc0,F-.98,F-.04,'拱','X')
B('门廊上梁',F-1.78,F-.31,M-16.5,M+16.5,7.68,7.996,'炭')
B('厅内悬板',E,F-1.78,M-16.5,M+16.5,7.68,7.996,'板')
for j in range(-8,9):
 yy=M+j*1.94
 trim('嵌灯底托',F-1.338,yy,7.655,.198,.128,.025,'铁')
 trim('门下灯',F-1.338,yy,7.644,.153,.09,.011,'暖光')
# 门幕与玻璃上亮相接，整段背衬门厅。中间主门保留双扇，玻璃固定侧光同节奏。
for j,yy in enumerate([M-4.2,M,M+4.2]):
 doors('主门%d'%j,yy,1.35,F-1.8,F-1.94)
for j,(u,v) in enumerate([(-16.5,-5.25),(-3.15,-1.05),(1.05,3.15),(5.25,16.5)]):
 glass('入口侧光',M+u,M+v,1.35,4.05,F-1.8,F-1.96,cols=8 if j in (0,3) else 2)
glass('主入口上亮',M-16.5,M+16.5,4.05,7.68,F-1.8,F-1.96,rows=2,cols=22)
for sign in [-1,1]:
 a1,a2=sorted([M+16.5*sign,M+16.8*sign])
 B('深门套',E,F-.31,a1,a2,1.35,7.68,'拱')
 # 封闭架空体两侧，沿门厅退口包至挑檐。
 B('横额内衬',E,F-.31,a1,a2,7.996,10.87,'板')
 y0=M+17.12*sign
 post(F-1.29,y0,1.35,6.97,.62,.59,'门廊端柱')
 post(F-1.29,y0,7.42,10.87,.62,.59,'门廊端柱')
# 大阶两边留石材侧带，实测总进深为八个踏面。
for sg in [-1,1]:
 yy=M+sg*17.9
 prism('阶侧翼',Polygon([(F+3.6,0),(F+6,0),(F+6,.20),(F+3.6,1.415)]),yy-.1,yy+.1,'浅石','Y')
 for j in range(8):
    xx=F+6-.30*j-.048
    trim('梯口防滑',xx,M+sg*8.885,.15*(j+1),.032,17.76,.003,'中石')
# 南侧向前庭的顺坡与中平台。南端踏实接地，坡段分别升高 0.675。
Xr=F+1.89
for j,(u,v,z0,z1) in enumerate([(18.,28.125,1.35,.675),(28.125,29.925,.675,.675),(29.925,40.05,.675,.002)]):
 B('南侧坡台',F+.19,F+3.59,M-v,M-u,0,lambda x,y:z0+(z1-z0)*(M-y-u)/(v-u),'浅石')
 for xx in [F+.235,F+3.545]:
    B('坡道挡边',xx-.045,xx+.045,M-v,M-u,lambda x,y:z0+(z1-z0)*(M-y-u)/(v-u),lambda x,y:.105+z0+(z1-z0)*(M-y-u)/(v-u),'基')
    rod('南坡扶手',(xx,M-u,z0+.95),(xx,M-v,z1+.95),.022,'钢')
    for q0 in mid(0,1,ceil((v-u)/1.29)):
        zs=z0+(z1-z0)*q0
        pole('坡边立柱',xx,M-u-(v-u)*q0,zs+.105,zs+.95,.02,'嵌')
        for hh in [.415,.718]:
            if q0==mid(0,1,ceil((v-u)/1.29))[0]:rod('坡栏横杆',(xx,M-u,z0+hh),(xx,M-v,z1+hh),.014,'钢')
# 平台前后防护和踏步双侧扶栏
fence('北侧临空',F+.084,M+17.922,F+3.51,M+17.922,1.35,1.35,1.24)
for sg in [-1,1]:
 yy=M+sg*17.9
 for t in [.12,1.2,2.26]:
    zz=1.415-t*1.215/2.4
    pole('扶栏支柱',F+3.6+t,yy,zz,zz+.96,.023)
 rod('梯侧扶手',(F+3.6,yy,2.375),(F+6,yy,1.16),.026,'钢')
# 入口题名沿用 G01 字面算法并切换至东向。
level('TX',7.68)
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from shapely.ops import polylabel
class Glyph(BasePen):
 def __init__(self,gs):
    super().__init__(gs);self.q=Polygon()
 def _moveTo(self,pt):self.pts=[pt]
 def _lineTo(self,pt):self.pts.append(pt)
 def _qCurveToOne(self,b,c):
    a=np.array(self.pts[-1])
    for i in [.25,.5,.75,1.]:self.pts.append(tuple((1-i)**2*a+2*(1-i)*i*np.array(b)+i*i*np.array(c)))
 def _closePath(self):
    if len(self.pts)>2:self.q=self.q.symmetric_difference(Polygon(self.pts).buffer(0))
def inscription(tag,msg,file,x,z,y,inc,width,height,thick,c):
 font=TTFont('C:/Windows/Fonts/'+file+'.TTF');gs=font.getGlyphSet();arr=[]
 for ch in msg:
    pen=Glyph(gs);gs[font.getBestCmap()[ord(ch)]].draw(pen);arr.append(pen.q)
 ulo,vlo,uhi,vhi=union_all(arr).bounds
 for j,(ch,m) in enumerate(zip(msg,arr)):
    cx=x+(j-(len(msg)-1)/2)*inc
    outline1=affinity.translate(affinity.scale(m,width/(uhi-ulo),height/(vhi-vlo),origin=((ulo+uhi)/2,(vlo+vhi)/2)),cx-(ulo+uhi)/2,z-(vlo+vhi)/2)
    delta=height*.0023
    outline1=outline1.buffer(delta*2,quad_segs=2).buffer(-delta*.85,quad_segs=2).simplify(delta*1.4)
    nm=tag+'%02d'%j+ch
    for face in get_parts(outline1):
        if face.area<.00012:continue
        face=sh.set_precision(face,.00008)
        prism(nm,face,y,y+thick,c,'X')
        pt=polylabel(face,tolerance=.004);plan['字'].append([nm,pt.x,pt.y,y+thick])
inscription('馆名','立春图书馆','STLITI',M,9.48,F,1.608,1.584,1.148,.067,'标金')
inscription('副标','LICHUN','arial',M,8.555,F,.348,.317,.392,.036,'标金')
