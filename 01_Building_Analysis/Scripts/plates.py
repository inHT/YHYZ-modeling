from zones import zones,base,src
from PIL import Image, ImageDraw,ImageFont
from functools import lru_cache
work=base/'Work'
out=base/'Preview'
ink='#162d3c'
muted='#4f6874'
rule='#c9d4d5'
accent='#a04829'
paper='#fbfbf8'
palette=dict(G='#b44621',L='#75436c',T='#124865',S='#895111',H='#643497',F='#206143',R='#a03654',D='#006764',C='#565265')
@lru_cache(None)
def font(size,bold=False):return ImageFont.truetype('msyhbd.ttc' if bold else 'msyh.ttc',size)
def tx(x,y,msg,size,color=ink,bold=False,anchor='lm'):
    d.text((x,y),msg,font=font(size,bold),fill=color,anchor=anchor)
def header(w,key,name,desc):
    d.rectangle((0,0,16,136),fill=accent)
    tx(52,42,'余杭第一中学    /    原始建筑调查      +      01     结构记录',26,muted,True)
    tx(49,105,name,46,ink,True)
    tx(w-54,44,'图  '+key,32,accent,True,'rm')
    tx(w-54,107,desc,27,muted,False,'rm')
    d.line((50,151,w-50,151),rule,2)
info={
1:('校园整体等轴测','主门一侧   /   视线朝 +X、+Y','中部四翼围合三院，西接前庭和图书馆，北接餐厅与公寓，南接折廊与体育馆。'),
2:('正面正投影','主门侧   /   朝 +X、+Y','左为图书馆，主门居中偏左，右为三翼及端塔。'),
3:('背面正投影','临水侧   /   朝 −X、−Y','由运动场远侧观察，左为体育馆及端塔，右为公寓。'),
4:('左侧正投影','桥侧   /   朝 +X、−Y','由主门朝内定义左右，左段公寓，中段餐厅，右段图书馆。'),
5:('右侧正投影','球场侧   /   朝 −X、+Y','由主门朝内定义左右，体育馆、看台与公寓沿水面展开。'),
6:('校园顶部正投影','上为 +Y   /   右为 +X   /   560 × 700 BU','图纸方向沿用模型坐标。校门位于左下方斜向街界。分区编号见图 07。'),
8:('教学组团与看台','T01–T07    /    C04    /    F01','从跑道看四翼共用的东侧通廊。请对照 P003、P007 核实看台棚顶与跨路连接。'),
9:('前庭与立春图书馆','G02    /    L01–L02    /    C01','图书馆与教学门厅隔树阵相对。折线廊转向餐厅。实景对照 P009、P011、P020–022。'),
10:('餐厅与五栋公寓','R01    /    D01–D05    /    C02–C03','菱形屋顶在左，三排公寓中第二排含短翼。实景对照 P007、P033–045。'),
11:('南侧三翼与立夏体育馆','S01–S05    /    H01','折廊沿三翼端部延伸，体育馆与之斜向并列。实景对照 P055、P056、P099、P100。'),
12:('临街主门','G01    /    主入口外侧','浅色侧墙夹深色横梁。实景校名、景石和门区细节以 P013、P104 为准。'),
13:('教学入口与三座内院','T06    /    T07    /    近裁剪','为观察入口，镜头略去图书馆前景。中轴采光顶对照 P004、P026、P087。'),
14:('校园反向等轴测','运动场一侧   /   视线朝 −X、−Y','近处为五栋公寓与跑道，远处为前庭。球场在跑道外侧分两组布置。')}
for i,(title,desc,note) in info.items():
    f=next(work.glob(f'{i:02}_*.png'))
    im=Image.open(f).convert('RGB')
    w,h=im.size
    sheet=Image.new('RGB',(w+100,h+286),paper)
    sheet.paste(im,(50,175))
    d=ImageDraw.Draw(sheet)
    header(sheet.width,'%02d'%i,title,desc)
    tx(50,h+226,note,26)
    tx(w+49,h+226,'模型原貌   /   识别色',24,muted,True,'rm')
    sheet.save(out/f.name)
# 顶视图按 Blender 中的正交视宽及中心换算，图签不改动模型
sheet=Image.new('RGB',(3130,3100),paper)
d=ImageDraw.Draw(sheet)
header(3130,'07','校园分区与连接关系','32 个调查单元     /     世界坐标     /     1 BU = 4 像素（原图）')
im=Image.open(next(work.glob('06_*.png'))).convert('RGB')
sheet.paste(im,(94,193))
def px(x,y):return (94+(x+285)*4,193+(438-y)*4)
for k in range(-250,251,50):
    u,v=px(k,438)
    tx(u,v-20,str(k),21,muted,False,'mm')
    d.line((u,v,u,v+14),ink,3)
for k in range(-250,401,50):
    u,v=px(-285,k)
    tx(u-14,v,str(k),21,muted,False,'rm')
    d.line((u,v,u+14,v),ink,3)
for key,name,box,pt,*_ in zones:
    pts=[pt] if key!='T07' else [pt,(-10,61),(-16,113)]
    for pos in pts:
        x,y=px(*pos)
        d.rounded_rectangle((x-42,y-27,x+42,y+27),radius=10,fill=palette[key[0]],outline=paper,width=3)
        tx(x,y-1,key,29,'white',True,'mm')
x=2395
tx(x,225,'图签索引',42,ink,True)
tx(x,288,'上为 +Y，右为 +X。方向未经地理配准。',29,muted)
for j,(k,name,*_) in enumerate(zones):
    y=363+j*72
    d.line((x,y+32,3070,y+32),rule,1)
    tx(x,y,k,31,palette[k[0]],True)
    tx(x+135,y,name,31)
tx(x,2730,'同一编号可对应多个位置。',29,muted)
tx(x,2782,'图签指示位置，未按构件切分网格。',29,muted)
tx(x,2834,'餐厅位置较可信，西侧低厅用途待核。',29,muted)
tx(x,2912,'详见 Building_Zone_Map.md',29,accent,True)
tx(94,3040,'图中编号仅供调查，公寓与教学翼的编号不代表学校官方楼号。',26,muted)
for i in range(4):
    d.rectangle((1700+i*100,3032,1800+i*100,3050),fill=ink if i%2==0 else paper,outline=ink,width=2)
tx(1675,3041,'0',21,ink,True,'rm')
tx(2115,3041,'100 BU',22,ink,True)
sheet.save(out/'07_建筑分区.png')
sheet=Image.new('RGB',(3300,2070),paper)
d=ImageDraw.Draw(sheet)
header(3300,'15','四向立面对读','正面以主门法向为准     /     Z = −42 为室外参照面')
for i in range(2,6):
    y=220+(i-2)*460
    tx(50,y,info[i][0],34,ink,True)
    tx(415,y,info[i][1],26,muted)
    tx(3250,y,info[i][2],26,muted,False,'rm')
    im=Image.open(next(work.glob(f'{i:02}_*.png'))).convert('RGB')
    sheet.paste(im,(50,y+50))
    d.line((50,y+50+286,3250,y+50+286),accent,2)
tx(50,2015,'橙线指示场地基准。线下切口为导出地形，未据此推定楼层。投影包含相互遮挡。',27,muted)
sheet.save(out/'15_四向对读.png')

sheet=Image.new('RGB',(2580,3010),paper)
d=ImageDraw.Draw(sheet)
header(2580,'16','水平剖切与用途核验','沿 −Z 观察   /   不同视宽   /   仅临时相机近裁剪')
for i,(key,name,caption) in enumerate([('低厅','L02    西侧低厅  ·  Z = −31','三片阶梯席与台口，报告厅位置较可信'),('泳池','H01    体育馆下层  ·  Z = −35','长池与上方球场在平面上叠合'),('餐厅','R01    菱形建筑  ·  Z = −31','成排桌椅、长台与双向廊道'),('中厅','T06    教学门厅  ·  Z = −31','中庭弧形边界，左右可见相邻教学翼')]):
    x=60+(i%2)*1260
    y=237+(i//2)*1390
    tx(x,y-28,name,31,ink,True)
    im=Image.open(work/f'切面_{key}.png')
    sheet.paste(im,(x,y+12))
    tx(x,y+1252,caption,27,muted)
tx(60,2960,'显示截面以下可见表面，未封切口。室内布置只供功能比对，不能作为实测平面。',26,accent,True)
sheet.save(out/'16_水平剖切.png')

