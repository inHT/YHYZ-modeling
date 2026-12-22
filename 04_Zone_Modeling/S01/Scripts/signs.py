"""按 T06 的矢量字轮廓做实体字。每个字各是一件，允许按照片替换题刻。"""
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
        if face.area<.000003:continue
        face=sh.set_precision(face,.00008)
        face=affinity.scale(face,-1,1,origin=(x,0))
        for piece in get_parts(face):
            if piece.area<.000003:continue
            prism(nm,piece,y-.038-thick,y-.038,c,'X')
            pt=polylabel(piece,tolerance=.0018)
            plan['字'].append([nm,pt.x,pt.y,y-.038-thick])
 font.close()
level('RF',19.95)
# 临街山墙为连续抹面，避免楼板侧边直接穿过字牌。
wall('北端抹面',3.70,N,-.038,.038,.45,19.95,[(9.02,2.20,16.63,2.2)],'X')
B('短翼抹面',-2.038,-2,C,0,4.12 if idx==0 else .45,19.95)
level('ID',0)
for j,ch in enumerate('躬耕楼'):
 inscription('竖题',ch,'STXINGKA',9.02,15.77-1.39*j,0,0,1.16,1.12,.062,'金字')
for j,ch in enumerate('PRACTICE'):
 inscription('小字'+str(j),ch,'STXIHEI',9.99,16.31-.257*j,0,0,.153,.193,.025,'暗铜')
number=idx+1
inscription('楼号',str(number),'STKAITI',9.02,11.48,0,0,.31 if number==1 else .52,.79,.057,'暗铜')
prism('楼号环',oval(9.02,11.48,.683,.683)-oval(9.02,11.48,.627,.627),-.088,-.038,'暗铜','X')
if not idx:
 inscription('墙题','社会主义','STZHONGS',-3.85,12.95,-2,.737,.651,.64,.046,'墨字')
 inscription('墙题大','核心','STXINGKA',-6.48,12.99,-2,1.06,.984,.972,.05,'红印')
 inscription('墙题下','价值观','STZHONGS',-7.89,12.07,-2,.707,.624,.63,.044,'墨字')
 for row,(label,words) in enumerate(zip(['国家','社会','公民'],['富强民主文明和谐','自由平等公正法治','爱国敬业诚信友善'])):
    height=10.96-row*1.33
    tile=rect(-3.92,-2.56,height-.392,height+.392)
    prism('印方',tile.buffer(.051,quad_segs=4),-2.078,-2.038,'红印','X')
    inscription('印'+str(row),label,'STZHONGS',-3.24,height,-2.04,.588,.50,.516,.024,'瓷')
    for pair in range(4):
        inscription('词%d%d'%(row,pair),words[pair*2:pair*2+2],'STZHONGS',-4.825-pair*1.352,height,-2,.59,.528,.552,.043,'字灰')
