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
from functools import lru_cache
level('GL',H)
# 只取可辨字句。挂幅单独建组，未能辨认的面留出字位。
@lru_cache(None)
def fontset(name):
 font=TTFont('C:/Windows/Fonts/'+name+'.TTF')
 return font.getGlyphSet(),font.getBestCmap()
@lru_cache(None)
def wordshape(fontname,char):
 gs,cmap=fontset(fontname)
 pen=Glyph(gs);gs[cmap[ord(char)]].draw(pen)
 a,b,c,d=pen.q.bounds
 return affinity.translate(affinity.scale(pen.q,1/(c-a),1/(d-b),origin=(a,b)),-a-.5,-b-.5)
def letter(tag,ch,x,z,y,wid,hgt,color,style='STXINGKA',th=.004):
 outline=move(affinity.scale(wordshape(style,ch),wid,hgt,origin=(0,0)),x,z)
 q=sh.set_precision(outline.buffer(.00044,quad_segs=2).buffer(-.00022,quad_segs=2).simplify(.00043),.00004)
 for bit in get_parts(q):
    if bit.area<.000006:continue
    prism(tag,bit,y-th,y,color,'Y')
def panelbox(n,u,v,z,h0,a,b,c,ax):prism(n,rect(u,v,z,h0),a,b,c,ax)
def ink(j,x,y,txt,ang,isred=False):
 def ins():
    nm=('挂幅' if isred else '石刻')+'%02d'%j
    b0=-.2835
    if isred:
        panelbox(nm+'绛底',-.239,.239,.668,3.128,-.295,b0,'红印','Y')
        b0=-.295
        for z0 in [.685,3.11]:
            rod(nm+'绷条',(-.245,-.305,z0),(.245,-.305,z0),.011,'古金')
        for cx in [-.153,0,.153]:
            prism(nm+'金纹',oval(cx,2.95-.25*abs(cx),.053,.028,28),b0-.004,b0,'标金','Y')
            prism(nm+'金纹',oval(cx, .81+.25*abs(cx),.049,.023,28),b0-.004,b0,'标金','Y')
    else:
        panelbox(nm+'印',.076,.129,2.84,2.893,b0-.003,b0,'红印','Y')
    for k,ch in enumerate(txt):
        if ch==' ':continue
        hz=(1.91 if isred else 1.881)+((len(txt)-1)*.5-k)*(.184 if isred else .164)
        wd=.143 if isred else .112
        letter(nm+'字%02d'%k,ch,0,hz,b0,wd,wd,'标金' if isred else '墨字')
 rotateparts(ins,(x,y),ang)
 plan['题字'].append([j,x,y,ang,txt])
for ix,ang,t,red in [
 (5,90,'执圭 鞠躬如也 如不胜',False),(5,0,'龙马蓄力 锋芒待藏',True),
 (1,90,'投我以木瓜 报之以琼琚',False),(9,90,'厚积薄发 骏蹄铿锵',True),
 (2,90,'笔锋破阵 捷报盈囊',True),(14,-90,'执圭 鞠躬如也 如不胜',False),
 (17,-90,'投我以木瓜 报之以琼琚',False),(21,-90,'龙马蓄力 锋芒待藏',True),
 (18,-90,'笔锋破阵 捷报盈囊',True),(22,180,'厚积薄发 骏蹄铿锵',True)]:
 ink(ix,*posts[ix],t,ang,red)
