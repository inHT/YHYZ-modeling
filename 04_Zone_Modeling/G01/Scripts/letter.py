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
        if face.area<.00012:continue
        face=sh.set_precision(face,.00008)
        prism(nm,face,y-thick,y,c,'Y')
        pt=polylabel(face,tolerance=.006);xx,zz=pt.x,pt.y
        plan['文字'].append([nm,xx,zz,y-thick])
        if tag=='额字':
            # 每个独立笔画的背面向最近的竖肋布置短金属连接片。
            finx=(floor(xx/.3)+.5)*.3
            tx=finx+max(-.049,min(.049,xx-finx))
            B('小字安装片',min(tx,xx)-.013,max(tx,xx)+.013,y,-6.038,zz-.016,zz+.016,'铁')
        if tag=='墨题':assert face.difference(Polygon([(sx+u*.944,.477+(v-.477)*.901) for u,v in outline])).area<.000001,(ch,face.bounds)
 font.close()
level('GL',0)
inscription('额字','浙江省杭州第二中学余杭学校','STLITI',0,9.129,-6.106,2.272,2.066,1.462,.076,'标金')
inscription('墨题','余杭第一中学','STLITI',sx-.33,1.769,-13.05,1.431,1.166,.809,.029,'墨字')
inscription('壁题','文质彬彬','STXINGKA',wx,1.192,-6.982,1.09,.647,.763,.017,'标金')
