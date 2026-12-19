"""按实际渲染帧、项目实景和重开记录排版。"""
import csv,json
from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V02';v=p/'Preview/V02'
root=p.parents[1]
rows={x['对象']:x for x in csv.DictReader((e/'candidate.csv').open(encoding='utf-8-sig'))}
def bounds(name):return [float(rows[name][k]) for k in ('西','东','南','北','底','顶')]
def render(j):return next(v.glob('%02d_*.png'%j))
def sheet(w,h):
 global out,d
 out=Image.new('RGB',(w,h),'#f9faf8');d=ImageDraw.Draw(out)
def label(x,y,s,n=28,c='#21383d',bold=False,align='lm'):
 f=ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',n)
 d.text((x,y),s,fill=c,font=f,anchor=align)
def photo(f,x,y,w,h):
 with Image.open(f) as im:
    a=ImageOps.exif_transpose(im).convert('RGB')
    a.thumbnail((w,h),Image.Resampling.LANCZOS)
    out.paste(a,(x+(w-a.width)//2,y+(h-a.height)//2))
teal='#06625b';red='#b94f29';gray='#52696e'

def write(fn):
 out.save(e/(fn+'.jpg'),quality=95,subsampling=0)
def title(w,t,rt):
 label(52,71,'T05     /     '+t,48,teal,True)
 label(w-52,77,rt,28,gray,False,'rm')
 d.line((52,142,w-52,142),fill='#a7bdb9',width=2)

def place(source,x,y,w,h,ratio=1):
 with Image.open(source) as pic:
    data=pic.convert('RGB')
    aspect=data.width/data.height
    k=min(w/data.width,h/data.height)
    rw,rh=round(data.width*k),round(data.height*k)
    out.paste(data.resize((rw,rh),Image.Resampling.LANCZOS),(round(x+(w-rw)/2),round(y+(h-rh)/2)))
def old(i):return next(e.glob('前%02d_*.png'%i))
def line(y,w=2440):d.line((52,y,w-52,y),fill='#b6c7c5',width=2)
def note(x,y,t):label(x,y,t,29,teal,True,'mm')
sheet(2440,1792)
title(2440,'开放梯口与连续折坡','教学东侧通廊    /    04.T05.2')
place(render(54),52,180,1556,671)
place(render(45),1634,180,754,333)
place(render(46),1634,534,754,317)
place(render(55),52,884,2336,345)
for j,(i,n) in enumerate([(48,'一翼首层   /   正面敞开，保留侧门'),(47,'二翼二层   /   上下行共用前厅'),(38,'三翼二层   /   走廊直通两跑梯'),(49,'四翼五层   /   向下折返')]):
 x=52+j*590;place(render(i),x,1266,565,377);note(x+282,1694,n)
line(1732);label(52,1759,'四座东梯位置、朝向与贴窗平台保持原样。三段院间缓坡分别连接前一翼的低边和后一翼的高边。',25,gray)
write('本次修订')
sheet(2440,2482)
title(2440,'梯口同机位对照','左列   v01    /    右列   v02')
for j,(i,name) in enumerate([(48,'一翼首层'),(47,'二翼二层'),(49,'四翼五层')]):
 y=179+j*740
 for k,img in enumerate([old(i),render(i)]):
    x=52+1180*k
    place(img,x,y,1156,650)
    label(x+93,y+690,name+'     /     '+(['原入口墙及门组','敞开入口，保留两侧纵墙'][k]),30,teal if k else gray,True)
line(2400);label(52,2442,'本轮拆除 20 处入口横墙、24 组双开门及附属件。最上层封闭尽端和首层梯下封墙在楼梯内部，均保留。',27,gray)
write('入口对照')
sheet(2440,2560)
title(2440,'三张航拍与对应视角','实景在左或上方    /    模型在右或下方')
label(52,200,'01     西南侧俯看四条教学翼，坡面越过东廊接缝',31,teal,True)
place(e/'屋面实景1.png',52,255,1100,500)
place(render(54),1178,255,1210,500)
line(790)
label(52,838,'02     从三院看向操场，缓坡在两翼之间升起',31,teal,True)
place(e/'屋面实景2.png',52,892,2336,214)
place(render(43),52,1132,2336,504)
line(1682)
label(52,1734,'03     从操场看向教学楼，东檐高低交替，峰下设方窗',31,teal,True)
place(e/'屋面实景3.png',52,1782,2336,228)
place(render(55),52,2033,2336,345)
line(2428)
label(52,2484,'按照片核对坡向与交接方式。标高继承现有四翼工程，方窗、板缝及排水节点为推定。相邻区域保持原有进度。',27,gray)
write('航拍对照')
sheet(2440,2540)
title(2440,'屋面变更对读','相同机位    /    操场侧与内院侧')
for j,(i,t) in enumerate([(42,'操场侧'),(43,'内院侧')]):
 for k,f in enumerate([old(i),render(i)]):
    y=198+j*1150+k*568
    label(52,y,t+'   ·   '+('v01   单向长坡' if not k else 'v02   四段翼坡与三段反坡连续相接'),29,gray if not k else teal,True)
    place(f,52,y+35,2336,501)
line(2444);label(52,2495,'院侧及操场侧视线相反。模型的北向在上组图右侧，在下组图左侧。背景为第三阶段保留的场地与看台。',26,gray)
write('屋面前后')
sheet(2440,1920)
title(2440,'东檐的四段翼坡与三处谷口','自南向北   /   沿 Y 轴展开')
place(render(55),52,182,2336,344)
plan=json.loads((e/'layout.json').read_text('utf8'));geom=json.loads((e/'candidate.json').read_text('utf8'))
profile=plan['折点']
def xx(y):return round(126+(y+22.03)*2188/132.39)
def yy(z):return round(723+(21.95-z)*98)
for k,(h,txt) in enumerate([(21.95,'高边   +21.95 m'),(20.33,'低边   +20.33 m')]):
 y=yy(h);d.line((86,y,2354,y),fill='#c5d5d5',width=2)
for k,((a,ha),(b,hb)) in enumerate(zip(profile,profile[1:])):
 col=teal if not k%2 else '#b66833'
 d.line((xx(a),yy(ha),xx(b),yy(hb)),fill=col,width=7)
 note((xx(a)+xx(b))//2,1050,('翼坡 ' if not k%2 else '院坡 ')+str(1+k//2))
 label((xx(a)+xx(b))//2,1097,'%.2f m'%(b-a),25,gray,False,'mm')
for y,h in profile:
 x=xx(y);v=yy(h)
 d.ellipse((x-10,v-10,x+10,v+10),teal)
 label(x,v+(-89 if h>21 else 51),'+%.2f'%h,30,teal,True,'mm')
 label(x,v+(-46 if h>21 else 93),'Y  %.2f'%y,23,gray,False,'mm')
for values in geom['rays']:
 if values[0]=='七面坡高' and abs(values[1]-26.76)<.001:
    x=xx(values[2]);y=yy(24-values[-1]);d.ellipse((x-3,y-3,x+3,y+3),'#283f46')
line(1154)
label(52,1204,'细点为模型屋面测高，竖向约放大 6 倍。标注长度为相邻折线的水平间距，非斜长。',29,gray)
v=p/'Preview/V02'
for j,(i,t) in enumerate([(18,'一翼北低边接第一段院坡'),(45,'二翼高边、压盖与方窗'),(46,'二翼北侧谷槽与集水斗')]):
 x=52+j*787;place(render(i),x,1272,760,477);note(x+380,1800,t)
line(1845)
label(52,1881,'四翼接缝位于 X = 13.14 m。沿每道接缝抽取 19 个位置，分别检查屋面、结构板底与外露衬板。',26,gray)
write('屋面测线')
files=sorted(v.glob('*.png'))
assert len(files)==39,len(files)
sheet(2900,4070);title(2900,'v02 全部预览','39 张   /   编号对应审查机位，图 40 为接翼线框')
for j,f in enumerate(files):
 x=52+(j%5)*560;y=185+(j//5)*484
 d.rectangle((x,y,x+536,y+399),fill='#e3e9e7')
 place(f,x,y,536,399)
 label(x,y+436,f.stem.replace('_','    '),26,teal,True)
write('审阅索引')
print('六张图已输出')
