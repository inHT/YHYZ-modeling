"""从主体原始网格取竖剖，另以 Blender 同机位渲染生成对照板。"""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import csv,json,sys,math
import numpy as np
import shapely
import overlap as ov
from shapely import box
p=Path(__file__).resolve().parents[1]
pv=p/'Preview'
ink='#1A333F';teal='#176967';fade='#536974';paper='#F7F6F2';rule='#C1CBC9';terra='#AB4E2D'
def txt(x,y,text,sz=24,c=ink,bold=False,anchor='lm'):
    font=ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',sz)
    dr.text((x,y),text,font=font,anchor=anchor,fill=c)
def line(x,y,t,b,col=rule,w=2):dr.line((x,y,t,b),fill=col,width=w)
def sheet(num,title,sub,h=1550,w=2200):
    global out,dr
    out=Image.new('RGB',(w,h),paper);dr=ImageDraw.Draw(out)
    txt(70,61,'余杭第一中学     /     03    建筑主体结构',24,teal,True)
    txt(w-70,61,'结构审查     /     '+num,24,teal,True,'rm')
    line(70,98,w-70,98,teal,3)
    txt(70,165,title,54,ink,True)
    txt(w-70,166,sub,24,fade,False,'rm')
def finish(n,caption):
    w,h=out.size
    line(70,h-100,w-70,h-100)
    txt(70,h-55,caption,22,fade)
    txt(w-70,h-55,'2026.12.18     /     余杭学校',22,ink,True,'rm')
    out.save(pv/(n+'.png'))
def image(path,x,y,w,h):
    a=Image.open(path).convert('RGB')
    a.thumbnail((w,h),Image.Resampling.LANCZOS)
    out.paste(a,(x+(w-a.width)//2,y+(h-a.height)//2))
def side():
    sheet('A','原始参照与主体重建','相同相机   ·   相同正交尺度   ·   图上方为 +Y',1830)
    for j,key in enumerate(['参照_06','06']):
        x=70+j*1045
        txt(x,255,['01    共享图集分块版','02    第三阶段模型'][j],32,teal,True)
        image(next(pv.glob(key+'_*.png')),x,310,1010,1263)
        txt(x,1635,['原始分块保持原位。道路归零，竖向仅作比例参照。','四翼围三院，三座桥跨车道。中排东侧保留短翼。'][j],25,ink)
        txt(x,1683,['沿河路、桥外道路及场地植被保留在参考集合中。','浅色底板仅校核建筑间距，未制作正式道路与绿化。'][j],22,fade)
    finish('A_同位总图','平面 0.73 m/BU    ·    地理方位和红线未测定    ·    教学轴距 38.69 / 37.96 / 39.42 m')
    sheet('B','轮廓与庭院对读','相同相机   ·   左列为原始参照   /   右列为重建体量',1990)
    for j,key in enumerate(['01','08']):
        y=224+j*833
        txt(70,y+19,['01    从临街主门看全校','02    从西面看四翼与三院'][j],28,teal,True)
        for n,prefix in enumerate(['参照_','']):
            image(next(pv.glob(prefix+key+'_*.png')),70+n*1045,y+52,1010,748)
    finish('B_同位轴测','竖向按各组团设计层高校正。看台连续折棚、门架高度和折檐参照实景。')
    sheet('C','主要空间与交通','白模试光   ·   结构识别色   ·   无正式材质',1960)
    for j,(key,cap) in enumerate([('08','四翼围合三座露天庭院'),('11','南翼错动与体育馆斜轴'),('14','教学门厅    /    净跨 10.80 m'),('15','图书馆    /    净跨 24.00 m'),('17','中桥孔下的车道'),('19','南折廊局部抬板')]):
        x=70+j%2*1045;y=220+j//2*545
        image(next(pv.glob('白模_'+key+'_*.png')),x,y,1010,479)
        txt(x+505,y+511,cap,25,teal,True,'mm')
    finish('C_结构近景','拱带、楼板与车口均来自实际模型。开口保留为空，门窗扇、护栏和表层尚未安装。')
def sections():
    old=ov.mesh[:]
    def sliceit(start,d,offset,interval,origin,scale,lim,keys):
        lo,hi=interval;ox,oy=origin;low,high=lim
        def loc(a,z):return (int(ox+(a-lo)*scale),int(oy-z*scale))
        def span(a,b,z):line(*loc(a,z),*loc(b,z),rule,1)
        def note(a,z,t,col=teal):
            x,y=loc(a,z);txt(x,y,t,22,col,True,'mm')
        for z in [0,4.35,8.25,12.15,16.05,19.95]:
            if z<=high:span(lo,hi,z)
        d=np.array(d)/np.linalg.norm(d)
        proj=np.array([[*d,0],[0,0,1],[-d[1],d[0],0]]).T
        plane=box(lo,low,hi,high)
        ov.cut.cache_clear()
        for i,(vv,ff) in enumerate(old):
            q=ov.names[i][:3]
            if q not in keys:continue
            ar=(vv-np.array([*start,0]))@proj
            if ar[:,2].max()<=offset or ar[:,2].min()>=offset or ar[:,0].max()<lo or ar[:,0].min()>hi:continue
            ov.mesh[i]=ar,ff
            sh=ov.cut(i,offset).intersection(plane)
            col=teal if q in ['C04','S04'] else ink
            if q in ['G02','F02']:col='#7A8B92'
            if '八级' in ov.names[i] or '桥端' in ov.names[i] or '池面' in ov.names[i] or '阶梯席' in ov.names[i]:col=terra
            for g in shapely.get_parts(sh):
                if g.area<.00001:continue
                dr.polygon([loc(*pt) for pt in g.exterior.coords],fill=col)
                for hole in g.interiors:dr.polygon([loc(*pt) for pt in hole.coords],fill=paper)
        line(*loc(lo,0),*loc(hi,0),fade,2)
        return note
    sheet('D','二层跨接与下穿','按模型截面绘制   ·   横竖等比   ·   单位 m',1680)
    for j,(by,desc) in enumerate([(55,'穿过实体带'),(64,'穿过孔心')]):
        y=284+j*452
        txt(70,y,'0'+str(j+1)+'    教学东廊 → 看台    /    '+desc,30,teal,True)
        txt(2120,y,'Y = '+str(by)+' BU',23,fade,False,'rm')
        note=sliceit((0,0),(1,0),by*.73+.00073,(18,47),(150,y+357),52,(0-1.1,5.99),['T05','C04','F01','G02'])
        note(20.5,5.21,'+4.35',terra);note(24.93,6.18,'+5.65',terra)
        note(31.03,2.5,'4.85 m' if not j else '净孔 5.10 m')
        note(37.6,6.18,'+5.65')
        txt(1730,y+137,['八级短梯升高 1.30 m','内环长轴 8.76 m'][j],24,ink,True)
        txt(1730,y+190,['平台与桥面接平。','孔心处向上通空。'][j],22,fade)
        txt(1730,y+232,['面层与桥梁共占 0.80 m。','梁底检查取上图实体带。'][j],22,fade)
        txt(1730,y+329,'路面    ±0.00',22,terra,True)
        line(70,y+420,2130,y+420)
    txt(70,1189,'03    南翼折廊    /    顺廊剖过车道',30,teal,True)
    note=sliceit((-56*.73,-49*.73),(0,1),.003,(-14,14),(150,1530),52,(-.9,6),['S04','G02'])
    note(0,2.5,'4.60 m');note(0,5.76,'+5.18');note(-12,5,'+4.35');note(12,5,'+4.35')
    txt(1730,1300,'两侧各 6 m 过渡',24,ink,True)
    txt(1730,1350,'车道范围内撤去首层板。',22,fade)
    txt(1730,1394,'抬高段下缘为 +4.60 m。',22,fade)
    txt(1730,1504,'路面    ±0.00',22,terra,True)
    finish('D_跨接剖面','取自装配前实体截面，省去切面以外构件。以上为可视化设计标高，未作净空合规审查。')
    sheet('E','通高空间与下沉层','按模型截面绘制   ·   各图横竖等比   ·   单位 m',1840)
    for j,(title,info,config) in enumerate([
        ('图书馆与西低厅','低厅屋顶 +11.90    /    东段最高 +21.60    /    下沉面 −1.95',((0,0),(1,0),44.537,(-174,-109),(110,798),24,(-2.6,22.5),['L01','L02','G02'])),
        ('体育馆短向剖面','池底 −1.65    /    上馆 +7.60    /    梁底 +18.00',((38.5*.73,-114.5*.73),(1,1),.053,(-22,22),(150,1490),24,(-2.6,21),['H01','G02'])),
    ]):
        y=[240,917][j];txt(70,y,'0'+str(j+1)+'    '+title,28,teal,True)
        txt(2130,y,info,23,fade,False,'rm')
        note=sliceit(*config)
        if j==0:
            note(-166,4,'舞台');note(-154,4.5,'阶梯厅');note(-132,9,'共享空间')
            txt(1790,507,'西低东高',26,ink,True)
            txt(1790,561,'低厅不铺通层板。',23,fade)
            txt(1790,604,'报告厅归属待核。',23,fade)
        else:
            note(0,3,'池厅');note(0,12.2,'球场上空 10.40 m')
            txt(1400,1180,'分片屋盖',26,ink,True)
            txt(1400,1236,'中央留沟，梁下净高从球场楼面量起。',23,fade)
            txt(1400,1282,'端部夹台不跨过主球场。',23,fade)
            txt(1400,1368,'水面 +0.35    /    池岸 +0.45',23,terra,True)
    txt(70,1655,'剖切范围只含本体及场地。水平细线沿用教学标高校核网格，构造以实体轮廓为准。',23,fade)
    finish('E_场馆剖面','暖色表示阶梯席基座或池面。梁柱与顶构为可视化体量，未作工程计算。')
if __name__=='__main__':
    if 'sec' in sys.argv:sections()
    else:side()

