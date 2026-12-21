"""排版已渲染的 Blender 图，保留每个原机位的完整画幅。"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
from functools import lru_cache
p=Path(__file__).resolve().parents[2]
e=p/'Evidence/V02'
v=p/'Preview/V02'
files={int(f.name[:2]):f for f in v.glob('*.png')}
old={int(f.name[1:3]):f for f in e.glob('原*.png')}
assert sorted(files)==list(range(1,43))
bg='#f5f6f3'
dk='#183344'
teal='#006e68'
muted='#496170'
line='#bccdce'
@lru_cache(None)
def font(size,b=False):
    return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if b else '')+'.ttc',size)
def txt(x,y,s,z,b=False,color=dk,a='lm'):
    D.text((round(x),round(y)),s,fill=color,font=font(z,b),anchor=a)
def make(w,h,title,desc,code):
    global sheet,D
    sheet=Image.new('RGB',(w,h),bg)
    D=ImageDraw.Draw(sheet)
    D.rectangle((54,42,67,103),fill=teal)
    txt(90,68,title,53,True)
    txt(90,142,desc,29,False,muted)
    txt(w-59,70,code,32,True,teal,'rm')
    D.line((54,186,w-54,186),fill=line,width=2)
def save(name):
    sheet.save(e/(name+'.jpg'),quality=95,subsampling=0,optimize=True)
    print(name,sheet.size)
def place(n,x,y,w,h):
    with Image.open((old if n<0 else files)[abs(n)]) as f:
        im=ImageOps.contain(f.convert('RGB'),(w,h),Image.Resampling.LANCZOS)
        x+=(w-im.width)//2
        y+=(h-im.height)//2
        sheet.paste(im,(x,y))
        return x,y,im.width,im.height
def mark(x,y,s,clr=teal,sz=29):
    w=font(sz,True).getlength(s)/2+18
    D.rounded_rectangle((x-w,y-sz*.85,x+w,y+sz*.85),9,fill=clr)
    txt(x,y-2,s,sz,True,'white','mm')
def plans(n,x,y,w,h):
    x,y,w,h=place(n,x,y,w,h)
    def loc(X,Y):
        return x+w/2+(X+46.76)*w/22,y+h/2-(Y-102.16)*w/22
    mark(*loc(-49.45,102.03),'西梯',dk,26)
    mark(*loc(-38.55,104.47),'教室',dk,26)
    mark(*loc(-44.08,104.38),'首层通道' if n==36 else '独立小房间',teal,29)
    txt(*loc(-55.10,101.75),'北',28,True,dk,'mm')
    a,b=loc(-55.10,102.32)
    D.polygon([(a,b-61),(a-17,b),(a,b-11),(a+17,b)],dk)
    u,t=loc(-47.47,107.58)
    D.line((u,t,u-33,t-22,x+65,t-22),fill=teal,width=4)
    D.ellipse((u-7,t-7,u+7,t+7),fill=teal)
    txt(x+66,t-55,'楼梯东侧独立墙',26,True,teal)
    if n==36:
        u,t=loc(-43.07,110.25)
        D.line((u,t+210,u,t+10),fill=teal,width=7)
        D.polygon([(u,t),(u-16,t+34),(u+16,t+34)],teal)
        txt(u-19,t+132,'去 C02',25,True,teal,'rm')
        u,t=loc(-43.72,103.42)
        D.line((u,t,u,t+226),fill=teal,width=7)
    else:
        txt(*loc(-44.09,103.11),'约 6.49 × 8.50 m',23,True,muted,'mm')
    txt(*loc(-44.00,98.00),'教学外廊',27,True,muted,'mm')
def rowtop(x,y,n,s):
    txt(x,y,n,28,True,teal)
    txt(x+80,y,s,33,True,dk)
make(2240,2704,'教学四翼   /   西梯和北端墙','上两排左侧为首层，右侧为上层。底排对照 C03 一侧封墙前后的变化。','T04    /    v02')
for x,n,lab,below,desc in [(54,36,'首层  ·  西梯贴墙，东侧通往 C02',42,'从外廊看西梯双门和右侧通道'),(1134,29,'二至五层  ·  梯间和教室之间各一间',38,'小房间内看北侧双窗')]:
    rowtop(x,240,str(n),lab)
    plans(n,x,292,1052,843)
    rowtop(x,1197,str(below),desc)
    place(below,x,1245,1052,646)
for x,n,b,m in [(54,-35,'原','北端可见栏杆和开敞廊口'),(1134,35,'现','封墙后每层保留两组等宽方格窗')]:
    rowtop(x,1951,b,m)
    place(n,x,2001,1052,666)
save('修订总览')
make(2240,1940,'西梯东侧的两种布局','两张平面图按同一比例剖切，北向朝上。上层以二楼示例。','T04    /    v02')
for x,n,lab,below,desc in [(54,36,'首层  ·  东侧留通道',31,'向北看 C02 接口，包边后净宽约 2.82 m'),(1134,29,'二至五层  ·  每层增设一间房',9,'外廊看居中梯门与右侧房间门窗')]:
    rowtop(x,240,str(n),lab)
    plans(n,x,292,1052,843)
    rowtop(x,1197,'%02d'%below,desc)
    place(below,x,1245,1052,646)
save('西梯与房间')
rows=[(35,'C03 侧北端墙','五层封墙，每层设两组等宽方格窗。'),(42,'首层西梯口','梯间贴西墙，右侧通道贯通至 C02。'),(37,'二层原梯口','梯口移至更西侧，原位置改为房间门窗。'),(39,'C02 侧北立面','楼梯半层窗和上层房间双窗跟随新布局调整。')]
w=1040
heights=[round(w*Image.open(files[n]).height/Image.open(files[n]).width) for n,_,_ in rows]
make(2240,336+sum(heights)+117*4,'同机位对照   /   西梯与两处连廊','左侧为修订前的工程，右侧为本次检查点。','T04    /    v02')
txt(54,248,'修订前     /     v01',32,True,muted)
txt(1146,248,'修订后     /     v02',32,True,teal)
y=295
for (n,name,note),h in zip(rows,heights):
    place(-n,54,y,w,h)
    place(n,1146,y,w,h)
    rowtop(54,y+h+52,str(n),name)
    txt(1146,y+h+52,note,30,False,dk)
    y+=h+117
save('修订前后')
make(2660,3624,'教学四翼   /   全部审阅机位','01–10   建筑与室内        11–18   立面与轴测        19–28   接楼与剖面        29–42   西梯、低廊与端墙','T04    /    42')
for n,f in sorted(files.items()):
    i,j=divmod(n-1,6)
    x,y=54+j*429,230+i*481
    D.rectangle((x,y,x+407,y+367),fill='#e3e9e8')
    place(n,x,y,407,367)
    txt(x,y+411,'%02d'%n,25,True,teal)
    txt(x+56,y+411,f.stem[3:],24,True,dk)
save('审阅索引')
