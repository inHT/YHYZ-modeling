"""用实际工程截图与原图切片排版。全部数据单位为米，图像不重绘构造。"""
import sys,json,math
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw,ImageOps
from functools import lru_cache
p=Path(__file__).resolve().parents[1];e=p/'Evidence';v=p/'Preview'
ink='#182f3a';green='#0e6867';muted='#4f6169';paper='#f6f6f2';line='#c3cbcd';red='#a34a2d'
@lru_cache(None)
def font(size,b):return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if b else '')+'.ttc',size)
def txt(x,y,t,sz=28,col=ink,b=False,al='lm'):
 d.text((x,y),t,fill=col,anchor=al,font=font(sz,b))
def rule(x,y,x2,color=line,w=2):d.line((x,y,x2,y),fill=color,width=w)
def page(h,no,title,desc,wd=2480):
 global doc,d,W,H
 W=wd;H=h
 doc=Image.new('RGB',(W,H),paper);d=ImageDraw.Draw(doc)
 txt(66,80,'C04',51,green,True)
 txt(207,80,title,53,ink,True)
 txt(W-66,78,'余杭一中     /     第四阶段      %02d'%no,26,muted,True,'rm')
 txt(69,149,desc,27,muted)
 rule(66,198,W-66,ink,3)
def foot(name,desc):
 rule(66,H-100,W-66)
 txt(66,H-54,desc,25,muted);txt(W-66,H-54,'C04     /     v01',26,green,True,'rm')
 doc.save(e/(name+'.jpg'),quality=95,subsampling=0,optimize=True)
def file(code):
 if type(code)==str:return next(e.glob(code+'*'))
 return next(v.glob('%02d_'%code+'*.png'))
def img(code,x,y,w,h,center=(.5,.5),fit=False):
 with Image.open(file(code)) as src:
    a=src.convert('RGB')
    if not fit:
        a=ImageOps.fit(a,(w,h),method=Image.Resampling.LANCZOS,centering=center)
        doc.paste(a,(x,y))
    else:
        a.thumbnail((w,h),Image.Resampling.LANCZOS)
        d.rectangle((x,y,x+w-1,y+h-1),fill='white')
        doc.paste(a,(x+(w-a.width)//2,y+(h-a.height)//2))
def cap(x,y,num,note):
 txt(x,y,num,26,green,True);txt(x+68,y,note,27,ink,True)
def hero():
 page(1870,1,'看台跨路平台','三座露天步行桥连接东廊与看台。中桥的椭圆孔将天光引到下方车道，南北两座直桥沿用同一桥边做法。')
 img(8,66,231,1477,928)
 cap(66,1203,'08','从看台侧回望 T05，沿孔口布置夹持式弧形玻璃和连续扶手')
 img(7,1571,231,843,441,(.5,.58))
 cap(1571,706,'07','中桥两侧均可绕行')
 img(3,1571,757,843,402,(.5,.40))
 cap(1571,1203,'03','沿路向北看三座桥的支承关系')
 for j,(num,desc,ct) in enumerate([(2,'孔下看环梁和玻璃夹件',(.5,.38)),(11,'直桥石带、侧沟和雨箅',(.5,.61)),(9,'内环立夹与扶手收口',(.5,.45))]):
    x=66+j*790
    img(num,x,1269,768,388,ct)
    cap(x,1708,'%02d'%num,desc)
 foot('分区总览','桥面 +5.65 m      /      车道最低梁底 +4.85 m      /      栏顶 +6.95 m      /      相邻看台仍为主体阶段模型')
def photos():
 page(1924,2,'实景对照','左侧为项目参考照片的局部，右侧为相近观察方向的 Blender 预览。对照重点为孔沿、桥侧断面与连续跨路关系。')
 for j,(ref,n,desc,rc,dc) in enumerate([('P031',2,'低矮实心翻边、弧形玻璃与金属扶手',(.5,.5),(.5,.29)),('P032',3,'直桥白色实板、上沿轻栏和下方退进的边梁',(.5,.5),(.5,.39)),('P062',15,'三桥之间的视线、路肩柱与中桥下的透光',(.5,.165),(.5,.475))]):
    y=232+j*519
    img(ref,66,y,1159,422,rc)
    img(n,1255,y,1159,422,dc)
    txt(66,y+465,ref,28,green,True);txt(198,y+465,desc,27,ink,True)
    cap(1255,y+465,'%02d'%n,['孔下仰视，远处看台棚归 F01','南桥向北，靠看台一侧设柱','中桥南侧，路面保持连续'][j])
 foot('实景对照','照片用于确认形态，镜位与透视未标定。孔形、柱距、板厚、石材分格与排水尺寸为推定。')
def compare():
 page(2070,3,'阶段对读','左侧为开工备份 T05 v02，右侧为 C04 v01。同机位对读三处结构变化。')
 for j,(num,label1,label2) in enumerate([(1,'桥板和矮翻边','完成玻璃内环、扶手、环形石带及排水'),(2,'孔底为厚板直边','环梁、主次梁、底口与玻璃夹件'),(3,'跨路完整厚板与低矮侧边','白色实板、轻栏、路肩承柱与桥底梁格')]):
    y=235+j*573
    ct=(.5,[.57,.37,.435][j])
    img('原%02d_'%num,66,y,1159,468,ct);img(num,1255,y,1159,468,ct)
    txt(66,y+515,'原有   /   '+label1,28,muted,True)
    txt(1255,y+515,'本次   /   '+label2,28,green,True)
 foot('阶段对读','对读仅覆盖 C04。两侧 T05 教学东廊和 F01 看台仍沿用开工时的几何。')
def dim(x,y,y2,s0):
 d.line((x,y,x,y2),fill=green,width=3)
 for cy,sg in ((y,1),(y2,-1)):
    rule(x-36,cy,x+36,green,2)
    d.polygon([(x,cy),(x-7,cy+sg*18),(x+7,cy+sg*18)],fill=green)
 txt(x+17,(y+y2)//2,s0,27,green,True)
def plans():
 page(1945,4,'平面、剖面与净空','中桥穿孔与实桥带采用两个不同剖切位置。左侧为单区顶视，右侧为包含 T05、F01 和 G02 的东西向剖面。')
 img(27,66,230,820,1450,fit=True)
 cap(66,1722,'27','中桥平面     /     北向上')
 for j,(n,desc) in enumerate([(28,'穿孔剖面    Y = 46.72 m    /    孔边翻起，中心透空'),(29,'实体带剖面    Y = 40.15 m    /    车道上方最低梁底 +4.85 m')]):
    y=230+773*j
    img(n,913,y,1501,690,(.5,.74))
    txt(1203,y+284,'T05',25,muted,True)
    txt(2046,y+287,'F01',25,muted,True)
    if j==1:
        dim(1631,y+384,y+670,'4.85 m')
        txt(1638,y+294,'+5.65 m',26,green,True)
    else:
        rule(1575,y+192,1875,green,2)
        for x1 in (1575,1875):d.line((x1,y+177,x1,y+207),fill=green,width=3)
        txt(1725,y+155,'结构孔宽 5.10 m',25,green,True,'mm')
    cap(913,y+730,str(n),desc)
 foot('平剖与净空','道路标高 0.00 m    /    短梯从 +4.35 m 抬至 +5.65 m    /    以实体带和沿路测线核净空，孔内天空单独检查')
def index():
 page(2855,5,'审阅索引','01–35 对应 Preview 目录。各图保持原幅面比例，单桥轴测与四向立面隐藏了其他分区。',2830)
 for i in range(1,36):
    x=66+544*((i-1)%5);y=234+356*((i-1)//5)
    f=file(i)
    img(i,x,y,522,283,fit=True)
    cap(x,y+319,'%02d'%i,f.stem[3:])
 foot('审阅索引','01–12 人眼与节点     /     13–20 全局及中桥     /     21–29 立面、总图和剖面     /     30–35 两端直桥及孔口')
if __name__=='__main__':
 for task in sys.argv[1:] or ['hero','photos','compare','plans','index']:
    globals()[task]();print('已排版',task)
