"""从已实渲的图像、现场原片和测线路径制作图版。没有对渲染图改色。"""
from base import *
from PIL import Image,ImageDraw,ImageFont,ImageOps
from functools import lru_cache
import math
W=2380;gap=28;margin=64;col=(W-2*margin-gap)//2
ink='#1a3141';accent='#12736a';muted='#465a65';stone='#f3f3ef'
def view(n):return next((p/'Preview').glob('%02d_*'%n))
def real(key):return next((r/'游戏地图现实参考图片').glob(key+'*'))
@lru_cache(None)
def font(size,bold):return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',size)
def word(x,y,t,size=33,color=ink,bold=False):
 fo=font(size,bold);assert draw.textlength(t,font=fo)+x<W-20,t
 draw.text((x,y),t,font=fo,fill=color)
def start(title,sub,h):
 global board,draw
 board=Image.new('RGB',(W,h),stone);draw=ImageDraw.Draw(board)
 draw.rectangle((65,53,80,128),fill=accent)
 word(110,41,title,64,ink,True);word(67,151,sub,32,muted)
 word(W-391,68,'T07   /   v01',47,accent,True)
 draw.line((margin,219,W-margin,219),fill='#a2b1b1',width=3)
def show(file,x,y,w,h,fill=True):
 with Image.open(file if isinstance(file,Path) else view(file)) as raw:
    im=raw.convert('RGB')
    if fill:im=ImageOps.fit(im,(w,h),method=Image.Resampling.LANCZOS)
    else:im.thumbnail((w,h),Image.Resampling.LANCZOS)
    board.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2))
def finish(key):
 board.save(e/(key+'.jpg'),quality=95,subsampling=0,optimize=True)
 print(key,board.size)
def caption(xx,y,n,lab,sub):
 word(xx,y,'%02d'%n,37,accent,True);word(xx+83,y,lab,37,ink,True);word(xx,y+65,sub,29,muted)
def pair(y,a,b,H=623):
 for k,(n,title,sub) in enumerate([a,b]):
    xx=margin+k*(col+gap);show(n,xx,y,col,H);caption(xx,y+H+21,n,title,sub)
start('教学组三院    /    从西廊望向东廊','按航拍方向排列，左为北院，中为中院，右为南院。树木和日照仅用于空间校样。',2992)
show(10,margin,252,W-2*margin,1086)
pair(1384,(28,'南院 · 弧形木屏','玻璃雨棚覆盖地下入口，主路沿木屏后方通过。'),(1,'中院 · 长条铺装','两侧浅灰坐沿与中间草坪之间保留直行带。'))
pair(2180,(4,'北院 · 草坪环道','由西向东，沿中间绿地分流至两侧院口。'),(5,'北院 · 汀步支线','八块汀步通往一处格栅架，另有铺装入口。'))
finish('三院总览')
start('实景对读    /    三座院子的定位','左列为项目实景原片，右列为 Blender 校样。照片和模型视角存在差异，P008 仅作构造参照。',2765)
for i,(ref,n,hint) in enumerate([('42998084',10,'P004    四翼围合关系、椭圆采光顶、南院弧屏及中院草坪'),('IMG_20260113_143354',1,'P029    朝东廊方向的铺地、条形坐沿、草地轮廓、矮灯与百叶小品'),('915efb9d',5,'P008    单座格栅架与汀步，北院位置结合原模型和用户确认')]):
 y=250+i*831
 show(real(ref),margin,y,col,694,False);show(n,margin+col+gap,y,col,694,False)
 word(margin,y+722,hint,34,ink,True)
finish('实景对读')
if 'partial' in sys.argv:sys.exit(0)
if not (e/'36_剖面原始裁切.png').exists():shutil.copyfile(view(36),e/'36_剖面原始裁切.png')
shutil.copyfile(e/'剖实1.png',view(36))
start('南院    /    从玻璃棚走入地下','弧屏按原模型走向拟合。首跑向北，半层向南折返。地下界面终止于下层门口。',3500)
pair(250,(29,'屏后望棚顶','收边、托梁、玻璃分格和弧形竖片彼此独立。'),(31,'下行入口','院地齐平接入，右侧临空井口单独防护。'),642)
pair(1082,(32,'首跑下行','每级 175 毫米，踏进 295 毫米。'),(33,'折返至地下接口','半层平台 −2.275 米，底层 −4.55 米。'),642)
pair(1914,(35,'东侧檐沟','斜向收水到东檐，落管靠近北端柱。'),(34,'深色木屏','曲线横梁与挂件连接竖向木片。'),594)
for i in [1,2]:
 xx=margin+(i-1)*(col+gap)
 show(e/('剖实%d.png'%i),xx,2693,col,655,False)
 word(xx,3370,['首跑剖面    由西向东看，右侧为南','次跑剖面    由东向西看，左侧为南'][i-1],33,ink,True)
finish('南院下行梯')
start('同机位对照    /    T07 建模前后','左列为已确认 F01 工程中的原始院地，右列为本次建成的空间。近景对照保留同一组相机。',2840)
for i,(n,title) in enumerate([(28,'南院    弧屏、钢玻璃棚与主路'),(1,'中院    望东廊的开放院心'),(5,'北院    汀步、格栅架和坐凳'),(32,'南院    院地以下的折返梯')]):
 y=253+i*650
 show(next(e.glob('原%02d_*'%n)),margin,y,col,544)
 show(n,margin+col+gap,y,col,544);word(margin,y+571,title,35,ink,True)
finish('建模前后')
plan=rd(e/'layout.json')
start('九处院口    /    实测步行线路','上北下南。青线为已检查的路径中心，橙点为东西廊和教学翼下阶位置。图示仅标出抽检线路。',3620)
for i in [1,2,3]:
 y=242+(i-1)*1120
 name=['南院','中院','北院'][i-1];_,x0,y0,x1,y1=plan['院界'][i-1]
 word(margin,y,name+'     /     T06 西廊   ·   T05 东廊   ·   T0'+str(i+1)+' 教学翼',38,ink,True)
 pic=Image.open(view(10+i)).convert('RGB');pic.thumbnail((1876,1005));w,h=pic.size
 xx=(W-w)//2;yy=y+74
 board.paste(pic,(xx,yy));k=w/(46 if i==2 else 55)
 def loc(x,y):return (xx+w/2+(x-(x0+x1)/2)*k,yy+h/2-(y-(y0+y1)/2)*k)
 for j,points in plan['通路']:
    if i!=j:continue
    q=[loc(*v) for v in points];draw.line(q,fill='#f6f9f6',width=13,joint='curve');draw.line(q,fill=accent,width=7,joint='curve')
 for j,n,l,t,m,u in plan['门口']:
    if i!=j:continue
    a,b0=loc((l+m)/2,(t+u)/2);draw.ellipse((a-15,b0-15,a+15,b0+15),fill='#D15927',outline='white',width=4)
finish('九口实测')
start('三院    /    40 个审阅机位','全校实景关系、单区正投影与轴测、九处接缝、步道、格栅和下行梯。编号对应 Preview 目录。',4140)
for i in range(40):
 ff=view(i+1);x=margin+i%4*569;y=250+i//4*389
 show(ff,x,y,543,301,False);word(x,y+316,ff.stem.replace('_','   '),27,ink,True)
finish('审阅索引')
