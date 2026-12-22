"""从已实渲的图像、现场原片和测线路径制作图版。没有对渲染图改色。"""
from base import *
from PIL import Image,ImageDraw,ImageFont,ImageOps
from functools import lru_cache
import math
W=2380;gap=28;margin=64;col=(W-2*margin-gap)//2
ink='#1c2c3c';accent='#945128';muted='#465a65';stone='#f3f3ef'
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
 word(W-391,68,Z+'   /   v02',47,accent,True)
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
def pair(y,a,b,H=581):
 for k,(n,title,sub) in enumerate([a,b]):
    xx=margin+k*(col+gap);show(n,xx,y,col,H);caption(xx,y+H+21,n,title,sub)
wide=W-2*margin

Z='S04'
def phot(n):
 t=(r/'01_Building_Analysis/Photo_Index.md').read_text('utf-8-sig')
 name=next(k for k in t.splitlines() if '| P%03d '%n in k).split('[')[1].split(']')[0]
 return r/'游戏地图现实参考图片'/name
def main(v,h):
 show(v,margin,250,wide,h,False)
def line(y,ff,left,right,sz=38):
 word(margin,y,left,sz,ink,True);word(margin+col+gap,y,right,sz,ink,True)

def first():
 start('南折廊  /  从体育馆望向转角','首层架空。二至五层用白色腰带和木色竖栅围合，栏杆在格栅内侧。两端分别接教学一翼和南端塔。',2380)
 main(1,1251)
 word(margin,1531,'车行与步行',40,ink,True)
 pair(1612,(4,'从车道穿过','二层局部抬高，桥底折梁和木格片随坡收口。'),(9,'从转角望向斜廊','长廊向东南展开，在三处翼楼入口放宽。'),606)
 finish('南折廊总览')
def compare():
 start('照片与模型','左列为项目照片，右列为本轮预览。前两组核对南折廊形态，后两组只比较构造做法。',3150)
 for j,(a,n,title,note) in enumerate([(55,1,'体育馆旁的折廊','首层通透，白色横带贯穿四层木色竖栅。'),(56,4,'折梁、双层收边与桥底木格','桥底顺车道排格片，两侧灰柱内退。'),(50,9,'同校廊道的线形灯和条板','深色衬底、长向条板和横灯。'),(52,32,'同校格栅和栏杆','外侧竖片与内侧护栏分开，保持开敞。')]):
    y=253+724*j
    show(phot(a),margin,y,col,565,False);show(n,margin+col+gap,y,col,565,False)
    word(margin,y+585,'P%03d    '%a+title,34,accent,True)
    word(margin+col+gap,y+585,'%02d    '%n+note,32,ink,True)
    if j<3:draw.line((margin,y+673,W-margin,y+673),fill='#c0cacc',width=2)
 finish('实景对读')
def bridge():
 start('车道上方的折梁与短梯','用原始模型定位过车带，按 P056 还原折线。图中标高为模型数值，车口在实地的准确位置仍待核对。',2790)
 show(19,margin,250,wide,965,False)
 caption(margin,1235,19,'二层沿廊纵剖','二层从 4.35 米升至 5.18 米。中段长 7 米，下方车道宽 6.90 米。')
 pair(1385,(7,'二层向桥面','每端五次抬高，每级 166 毫米，配沿坡扶手。'),(33,'一层下到车道','路边设两级踏板，第三步到首层平台。'),531)
 pair(2066,(5,'从东侧看折梁','专用边柱避开过车带，竖栅在折线处缩短。'),(6,'桥下仰视','四道灯嵌在格片之间，最低处距标线顶 4.586 米。'),558)
 finish('车口与短梯')
def wings():
 start('三处翼楼入口与端塔','每个接口均核对五个楼层。相邻翼楼和端塔沿用第三阶段主体，本次只做到折廊一侧。',2620)
 pair(245,(20,'南一翼转角','首个侧口设在直廊接斜廊的位置。'),(21,'南二翼前厅','三角平台补齐轴线转折，柱位避开通行中心。'),612)
 pair(1022,(22,'南三翼前厅','前厅沿侧墙展开，设分格、收边和踢脚。'),(23,'端塔前','在塔的西面和北面各留一个入口。'),612)
 pair(1799,(24,'二翼局部平切','斜向廊道接正交翼楼，转角补板延伸到翼口。'),(25,'三翼与端塔平切','塔前平台已加宽，末跨吊顶提前收口。'),643)
 finish('三翼与端塔')
def details():
 start('构造近景','格片按每跨净宽等分，轴线变向处单独收头。条板、吊件和灯盒分组，便于后续统一调节。',2650)
 pair(253,(27,'木色竖片与白腰带','柱和竖片各自落在分格线上。'),(28,'内侧栏杆','扶手距普通层板面 1.30 米，外侧保留透光空隙。'),640)
 pair(1050,(29,'首层檐下','保留开敞柱间，局部设下庭台阶。'),(32,'吊顶与照明','成对吊件穿过格片间隙，灯盒下置光带。'),640)
 pair(1847,(30,'背面分跨','转折段延续白色水平构件。'),(31,'屋面分格','压顶、泛水与沟篦分开建模，内排管线待定。'),634)
 finish('构造近景')
def former():
 start('建模前后','左列为 G02 确认版中的南折廊，右列为 S04 完稿。采用同一机位、相同的工作台设置。',4440)
 for j,(n,t1,t2) in enumerate([(1,'体育馆一侧','外立面增加白腰带、竖栅和檐下构造'),(4,'主体阶段预留过车口','按原始模型向教学一翼移动 4.015 米'),(7,'原二层折板','桥面两端分别接短梯和扶手'),(9,'斜向通廊','成跨排布栏杆、条板和照明'),(21,'二翼接口','补齐转角平台及端墙收边'),(16,'单区轴测','包含屋面、五层通廊和首层车口')]):
    y=255+j*695
    for col0,tag in enumerate(['原','后']):show(next(e.glob(tag+'%02d_*'%n)),margin+col0*(col+gap),y,col,572,False)
    line(y+585,0,'原    /    '+t1,'现    /    '+t2,34)
 finish('建模前后')
def orth():
 start('四面、屋面与轴测','在单区视图中观察 S04。屋顶平面左为南、右为北，上方为西。长立面沿斜廊法向观察。',3518)
 for j,(n,label) in enumerate([(11,'东面'),(12,'西面'),(17,'斜廊长立面')]):
    y=250+j*599;show(n,margin,y,wide,499,False);word(margin,y+509,'%02d    '%n+label,34,ink,True)
 for i,(n,t) in enumerate([(13,'南面'),(14,'北面'),(15,'屋顶平面'),(16,'单区轴测')]):
    x=margin+i%2*(gap+col);y=2053+(i//2)*518;h=421 if i<2 else 809
    show(n,x,y,col,h,False);word(x,y+h+11,'%02d    '%n+t,34,ink,True)
 finish('单区六面')
def index():
 start('南折廊审阅索引','工程内保留 36 个机位。11 至 19、24 和 25 使用工作台，其余为 Cycles 预览，36 为临时夜间试光。',3730)
 w0=(wide-3*gap)//4
 for num in range(1,37):
    y=254+((num-1)//4)*380;x=margin+((num-1)%4)*(w0+gap)
    show(num,x,y,w0,294,False)
    word(x,y+305,'%02d'%num,31,accent,True);word(x+67,y+305,view(num).stem.split('_',1)[1],30,ink,True)
 finish('审阅索引')

def pathboard():
 import csv
 start('五层通廊与各翼接口','以 15 号正投影为底图。蓝线取自五层重复测量的通廊中心点，红点表示车口及接头的位置。图左为南，右为北。',2780)
 hh=round(wide*2280/3100)
 show(15,margin,249,wide,hh,False)
 def xy(x,y):return round(W/2+(y+88)*wide/155),round(249+hh/2+x*wide/155)
 # 从步行记录提取第三层实测中心点。
 track=[]
 with (e/'walk.csv').open(encoding='utf-8-sig') as f:
    for row in list(csv.reader(f))[1:]:
        x,y,z=map(float,row[1:4])
        if abs(z-8.261)>.0001:continue
        if row[0]=='直廊净高' and abs(x+40.88)<.001 or row[0]=='折廊净高' and abs((x+40.88)*127+(y+62.05)*128)<.01:track.append(xy(x,y))
 assert len(track)==839
 draw.line(track,fill='white',width=19);draw.line(track,fill='#166783',width=10)
 labels=[(-40.88,-21.17,1930,328,'T01   教学一翼'),(-40.88,-31.755,1800,843,'下方车道'),(-43.8,-64.75,1330,382,'S01   南一翼'),(-16.79,-107.09,601,675,'S02   南二翼'),(23.36,-149.43,130,1290,'S03   南三翼'),(48.16,-152.61,541,1707,'S05   端塔')]
 for x,y,tx,ty,txt in labels:
    hx,hy=xy(x,y);tx1=tx+int(draw.textlength(txt,font=font(37,True)))+36
    draw.line([(hx,hy),((tx+tx1)//2,ty+30)],width=4,fill=accent)
    draw.ellipse((hx-13,hy-13,hx+13,hy+13),fill=accent,outline='white',width=3)
    draw.rounded_rectangle((tx,ty,tx1,ty+70),9,fill=stone)
    word(tx+18,ty+7,txt,37,ink,True)
 pair(1973,(26,'体育馆一侧','从架空层外看立面转折。'),(36,'夜间试光','仅在预览中点亮灯具，检查竖栅间透光。'),634)
 finish('通廊平面与日夜')
def turn():
 start('转角收口复查','同机位查看五层斜廊。左列为首版，右列为补上折弯收边后的结果。下排放大同一处柱间接缝。',2120)
 old=next((b/'V01/Preview').glob('35_*'));new=view(35)
 for j,fn in enumerate([old,new]):
    x=margin+j*(col+gap)
    show(fn,x,260,col,628,False)
    caption(x,919,35,['首版柱间留缝','修订后沿柱包角'][j],['两侧的内栏各自止于柱边，中间仍可看穿。','转角封板与两侧柱相接，未改走廊板面。'][j])
    with Image.open(fn) as im:
        im2=im.crop((34,195,1350,1170)).resize((col,round(col*975/1316)),Image.Resampling.LANCZOS);board.paste(im2,(x,1078))
 draw.line((margin,1947,W-margin,1947),fill='#a2b1b1',width=3)
 word(margin,1982,'二至五层逐段核对，共 56 段临空边。沿扶手高度每隔不超过 25 毫米横向测量，53,400 个点全部命中。',36,ink,True)
 finish('转角复查')
"""以原始面中心绘制剖面式定位依据。下图使用横向原坐标，保留无数据段。"""
import numpy as np
def position():
 data=np.load(e/'reference.npy')
 cut=data[(data[:,0]>=-58)&(data[:,0]<-54)&(data[:,1]>=-53)&(data[:,1]<-34)&(data[:,5]>.98)]
 bands=[]
 for lo,hi in [(-42,-41),(-35,-33)]:
    row={}
    for i in range(-53,-34):
        z=cut[(cut[:,1]>=i)&(cut[:,1]<i+1)&(cut[:,2]>=lo)&(cut[:,2]<=hi),2]
        if len(z):
            assert len(z)==4 and np.ptp(z)==0
            row[i]=float(z[0])
    bands.append(row)
 spans=[]
 for strip,h in zip(bands,[-42,-33]):
    ids=[k for k,v in strip.items() if v==h]
    assert ids==list(range(min(ids),max(ids)+1))
    spans.append((min(ids),max(ids)+1))
 assert spans==[(-48,-39),(-47,-40)]
 center=sum(spans[0])*.5
 config=rd(e/'config.json');original=config['原暂定']/.73
 assert sum(spans[1])*.5==center and center*.73==config['车口']
 dump(e/'position.json',dict(截取X=[-58,-54],每格Z=bands,区间=spans,旧中线=original,中线=center,调整米=(center-original)*.73))
 start('车口沿廊位置的依据','取原始模型中间四列的水平面中心。横轴沿廊向教学一翼递增，两条折线按各自标高显示，间距不代表实际层高。',2310)
 x=lambda a:round(194+(a+53)*104)
 y0=331
 teal='#176778'
 draw.rectangle((x(-53),294,x(-34),1162),fill='white')
 for i in range(-53,-33):
    draw.line((x(i),294,x(i),1162),fill='#d8dfdf',width=2)
    word(x(i)-26,1175,str(i),29,muted)
 for h,dy,interval,vals,title in [(-33,493,spans[1],bands[1],'二层抬高段'),(-41,916,spans[0],bands[0],'一层过车带')]:
    f=lambda n:dy-round((n-h)*83)
    a,b0=interval
    draw.rectangle((x(a),dy-46,x(b0),dy+154),fill='#e5efed')
    word(x(-53)+25,dy-132,title,39,ink,True)
    word(x(-42)+74,dy-123,'Y = %d 至 %d BU'%(a,b0),33,teal,True)
    for k in sorted(set(vals.values())):
        word(80,f(k)-21,str(k).rstrip('0').rstrip('.'),24,ink)
        draw.line((x(-53),f(k),x(-34),f(k)),fill='#d3dadc',width=1)
    for i,z in vals.items():
        colr=teal if a<=i<b0 else '#607588'
        draw.line((x(i)+1,f(z),x(i+1)-1,f(z)),width=9,fill=colr)
        if i-1 in vals:draw.line((x(i),f(vals[i-1]),x(i),f(z)),width=4,fill=colr)
        draw.ellipse((x(i+.5)-8,f(z)-8,x(i+.5)+8,f(z)+8),fill=colr)
 for k in range(297,1162,29):
    draw.line((x(original),k,x(original),k+16),width=5,fill=accent)
 draw.line((x(center),294,x(center),1162),width=5,fill=teal)
 word(x(original)-161,239,'原暂定  −49',32,accent,True)
 word(x(center)-120,239,'现采用  −43.5',32,teal,True)
 word(2014,239,'朝 T01  →',32,ink,True)
 word(75,1253,'两段的中线都在 −43.5 BU。按 0.73 米 / BU 换算，向 T01 移动 4.015 米。二层缺一格水平面数据，图中留空。',34,ink,True)
 draw.line((margin,1340,W-margin,1340),fill='#a2b1b1',width=3)
 pair(1396,(4,'桥下正面','照片 P056 用于判断折梁、木格与边柱。'),(7,'二层短梯','原模型提供层差和过车带位置，现实尺寸仍待核对。'),695)
 finish('车口定位')

tasks=[first,compare,bridge,wings,details,former,orth,index,pathboard,turn,position]
for j in (list(map(int,sys.argv[1:])) or range(1,12)):tasks[j-1]()
