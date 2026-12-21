"""只从 Blender 已保存的预览、截取的线框和项目原照片排审阅页。"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import sys,json,math
p=Path(__file__).resolve().parents[2];q=sys.argv[1];e=p/q/'Evidence';o=p/q/'Preview'
read=lambda n:json.loads((e/(n+'.json')).read_text('utf8'))
blue='#183a57';ink='#182d41';teal='#08766e';gold='#bf6538';bg='#f4f4ef';grey='#506574'
name={'T04':'教学四翼','T03':'教学三翼','T02':'教学二翼'}
focus={'T04':'首层双低廊与教学区分流','T03':'环廊北口与主入口挑檐','T02':'环廊南口与低厅屋面'}
phot={"P001":"12265D024D33A1A012C90360CF938018.jpg","P002":"25f74f63-97a5-4b84-916a-0c47aebb6772.png","P003":"35b6c9a66af54ab1577becf795b7ed9c.png","P004":"42998084-4db7-44c1-a8b7-5a0cb178c1b5.png","P005":"43f23bf01ba892437643b253b280e9b8.png","P006":"59f6195e-329c-4854-8635-a02018dd5fd6.png","P007":"6d2a7d54-519e-4970-a4dc-a214abd7245c.png","P008":"915efb9d-faaa-487a-8bc7-61baf27c7940.png","P009":"a9e9672c-142b-478e-b848-db08ab3c302c.png","P010":"AA1014FC48EEFE4226B1433A04B7B657.jpg","P011":"bcf3cd2731ff625bcd04270988a0feed.png","P012":"f5370169-b9ba-42f7-9385-aff25a26a1c2.png","P013":"IMG_20260113_141122.jpg","P014":"IMG_20260113_141308.jpg","P015":"IMG_20260113_141605.jpg","P016":"IMG_20260113_141744.jpg","P017":"IMG_20260113_141756.jpg","P018":"IMG_20260113_143123.jpg","P019":"IMG_20260113_143129.jpg","P020":"IMG_20260113_143216.jpg","P021":"IMG_20260113_143218.jpg","P022":"IMG_20260113_143222.jpg","P023":"IMG_20260113_143237.jpg","P024":"IMG_20260113_143257.jpg","P025":"IMG_20260113_143309.jpg","P026":"IMG_20260113_143315.jpg","P027":"IMG_20260113_143330.jpg","P028":"IMG_20260113_143336.jpg","P029":"IMG_20260113_143354.jpg","P030":"IMG_20260113_143441.jpg","P031":"IMG_20260113_143447.jpg","P032":"IMG_20260113_143512.jpg","P033":"IMG_20260113_143600.jpg","P034":"IMG_20260113_143604.jpg","P035":"IMG_20260113_143636.jpg","P036":"IMG_20260113_143749.jpg","P037":"IMG_20260113_143821.jpg","P038":"IMG_20260113_143832.jpg","P039":"IMG_20260113_143836.jpg","P040":"IMG_20260113_143839.jpg","P041":"IMG_20260113_143915.jpg","P042":"IMG_20260113_143926.jpg","P043":"IMG_20260113_143951.jpg","P044":"IMG_20260113_144133.jpg","P045":"IMG_20260113_144409.jpg","P046":"IMG_20260113_144656.jpg","P047":"IMG_20260113_144708.jpg","P048":"IMG_20260113_144859.jpg","P049":"IMG_20260113_145433.jpg","P050":"IMG_20260113_145537.jpg","P051":"IMG_20260113_145633.jpg","P052":"IMG_20260113_145937.jpg","P053":"IMG_20260113_151123.jpg","P054":"IMG_20260113_162046.jpg","P055":"IMG_20260113_162050.jpg","P056":"IMG_20260113_162307.jpg","P057":"IMG_20260113_162539.jpg","P058":"IMG_20260113_162541.jpg","P059":"IMG_20260113_162733.jpg","P060":"IMG_20260113_162831.jpg","P061":"IMG_20260113_162944.jpg","P062":"IMG_20260113_163114.jpg","P063":"IMG_20260113_164450.jpg","P064":"IMG_20260113_164529.jpg","P065":"IMG_20260113_164555.jpg","P066":"IMG_20260113_164601.jpg","P067":"IMG_20260113_164700.jpg","P068":"IMG_20260113_164712.jpg","P069":"IMG_20260113_174814.jpg","P070":"IMG_20260113_182319.jpg","P071":"IMG_20260113_182327.jpg","P072":"IMG_20260113_182344.jpg","P073":"IMG_20260113_182432.jpg","P074":"IMG_20260113_182434.jpg","P075":"IMG_20260113_182439.jpg","P076":"IMG_20260113_182535.jpg","P077":"IMG_20260113_182538.jpg","P078":"IMG_20260113_182547.jpg","P079":"IMG_20260113_182558.jpg","P080":"IMG_20260113_182630.jpg","P081":"IMG_20260113_182638.jpg","P082":"IMG_20260113_182715.jpg","P083":"IMG_20260113_182730.jpg","P084":"IMG_20260113_182745.jpg","P085":"IMG_20260113_182748.jpg","P086":"IMG_20260113_182750.jpg","P087":"IMG_20260113_182848.jpg","P088":"IMG_20260113_182942.jpg","P089":"IMG_20260113_183043.jpg","P090":"IMG_20260113_183148.jpg","P091":"IMG_20260113_183206.jpg","P092":"IMG_20260113_183232.jpg","P093":"IMG_20260113_183306.jpg","P094":"IMG_20260113_183310.jpg","P095":"IMG_20260113_183349.jpg","P096":"IMG_20260113_183353.jpg","P097":"IMG_20260113_183708.jpg","P098":"QQ_1767248459249.png","P099":"体育馆 (2).jpg","P100":"体育馆.jpg","P101":"体育馆2楼内部.jpg","P102":"操场的灯塔.jpg","P103":"楼梯口.jpg","P104":"正门.jpg"}
def txt(x,y,t,size=28,color=ink,b=False,align='lt'):
 d.text((x,y),t,font=ImageFont.truetype('C:/Windows/Fonts/'+('msyhbd' if b else 'msyh')+'.ttc',size),fill=color,anchor=align)
def sheet(w,h,title,desc):
 global im,d
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im)
 d.rectangle((0,0,w,12),fill=teal)
 txt(52,55,title,46,blue,True)
 txt(w-52,60,'余杭一中   /   建筑结构    04     +     '+q+'     v01',24,teal,True,'rt')
 txt(54,129,desc,25,grey)
 d.line((52,183,w-52,183),fill='#b5c9c8',width=2)
def drawpic(path,x,y,w,h,caption=None):
 s=ImageOps.exif_transpose(Image.open(path)).convert('RGB')
 s=ImageOps.contain(s,(w,h),Image.Resampling.LANCZOS)
 d.rectangle((x,y,x+w-1,y+h-1),fill='#e4e7e6')
 im.paste(s,(x+(w-s.width)//2,y+(h-s.height)//2))
 if caption:txt(x,y+h+15,caption,24,blue,True)
def pre(n,zone=q,old=False):
 return next((p/zone/('Evidence' if old else 'Preview')).glob(('原' if old else '')+f'{n:02d}_*.png'))
def tag(f):return f.stem.replace('_','    ')
def save(n):
 f=e/(n+'.jpg');im.save(f,quality=94,subsampling=0);print(f.name)
if q=='ALL':
 q='T04   T03   T02';e=p/'T04'/'Evidence'
 sheet(2220,1680,'教学组团    /    三翼与连廊','教学四翼至教学二翼，由北向南排列。左侧为组团视角，右侧为独立建模的连接部位。预览使用临时材质和照明。')
 for j,(s,u,v,w) in enumerate([('T04',33,31,32),('T03',33,31,32),('T02',34,31,32)]):
    y=220+j*482
    txt(52,y,s+'    '+name[s]+'    /    '+focus[s],30,blue,True)
    txt(765,y,{'T04':'西侧  ·  教餐廊','T03':'二层  ·  环廊北口','T02':'二层  ·  环廊南口'}[s],26,teal,True)
    txt(1477,y,{'T04':'东侧  ·  生活廊','T03':'三层  ·  采光井边','T02':'首至三层  ·  教室内窗'}[s],26,teal,True)
    for k,n in enumerate([u,v,w]):
        f=pre(n,s);drawpic(f,52+k*712,y+50,690,409)
 save('三翼总览');sys.exit()
v=read('verified')
sheet(2060,2060,q+'    '+name[q]+'    /    '+focus[q],f"五层   ·   25 间教室   ·   T01 共享网格对象 {v['共用']} 个   ·   接东侧 T05 与西侧 T06   ·   单位为米")
for j,n in enumerate([33,1,31,32,34,2,9,10]):
 f=pre(n);drawpic(f,52+j%2*990,215+j//2*455,964,395,tag(f))
save('分区总览')
sheet(2480,3465,q+'    '+name[q]+'    /    预览索引','按文件编号查阅 Preview 目录原图。正面朝北，左侧为东。25、26、29 为实际模型剖切，未向工程添加切口。')
for j in range(34):
 f=pre(j+1);drawpic(f,52+(j%4)*600,220+(j//4)*359,574,295,tag(f))
save('审阅索引')
sheet(2000,2415,q+'    '+name[q]+'    /    装配前后','左栏为接手时的第三阶段主体，右栏为本翼检查点。使用相同机位，室内照明仅为审阅。')
for j,n in enumerate([16,17,31,32]):
 for k in range(2):
    f=pre(n,q,k==0);drawpic(f,52+k*960,216+j*543,934,472,('原结构    ' if k==0 else '当前版    ')+tag(f).replace('原',''))
save('阶段对读')
sheet(2060,2560,q+'    '+name[q]+'    /    实景对照','左栏为项目影像，右栏为模型。航拍用于确认组团，局部照片用于判断构造与比例。视点不同，不能据此量取尺寸。')
for j,(pic,n,title) in enumerate([('P004',19,'教学组团与西入口'),('P007',33 if q=='T04' else 17,'翼楼坡面和屋顶转折'),('P012',24,'外廊白框、实栏与横向分层'),('P029',27 if q!='T02' else 3,'院落窗组、设备与竖向分格'),('P026',32 if q=='T03' else 31 if q=='T02' else 8,'环廊转接与明暗层次' if q!='T04' else '西廊连续性，仅用作同组建筑参照')]):
 y=215+j*466
 drawpic(p.parent/'游戏地图现实参考图片'/phot[pic],52,y,962,398,pic+'    '+title)
 f=pre(n);drawpic(f,1046,y,962,398,tag(f))
save('实景对照')

edges=read('edges')
sheet(2460,1920,q+'    '+name[q]+'    /    接楼线框',('首层' if q=='T04' else '二层')+'实体正投影，北向上。蓝色为本翼，青绿为相邻区域，橙色为分区界线。图内包含柱网、开口和实际窗框。')
def plot(x1,x2,y1,y2,px,py,w,h,note):
 scale=min(w/(x2-x1),h/(y2-y1))
 buf=Image.new('RGB',(w,h),'white');dr=ImageDraw.Draw(buf)
 def pt(x,y):return ((x-x1)*scale,(y2-y)*scale)
 for x in range(math.ceil(x1),math.ceil(x2)):
    for y in range(math.ceil(y1),math.ceil(y2)):
        sx,sy=pt(x,y);dr.rectangle((sx,sy,sx+2,sy+2),fill='#d1d8d9')
 for name0,lines in sorted(edges.items(),key=lambda item:item[0].startswith(q)):
    for a,b,c,k in lines:
        if max(a,c)<x1 or min(a,c)>x2 or min(b,k)>y2 or max(b,k)<y1:continue
        dr.line((pt(a,b),pt(c,k)),fill=blue if name0.startswith(q) else teal,width=2)
 for a,b,c,k in [(-51.83,-21.17,13.14,-21.17),(-51.83,-6.57,13.14,-6.57),(13.14,-21.17,13.14,-6.57),(-51.83,-21.17,-51.83,-6.57)]:
    (x,y),(xx,yy)=pt(a,b),pt(c,k)
    for j in range(0,round(max(xx-x,y-yy)),24):
        dx,dy=(1,0) if xx>x else (0,-1)
        dr.line((x+j*dx,y+j*dy,x+(j+14)*dx,y+(j+14)*dy),fill=gold,width=3)
 im.paste(buf,(px,py));txt(px,py-46,note,27,blue,True)
 for j in range(5):
    l=px+j*scale;d.rectangle((l,py+h+17,l+scale,py+h+29),fill=blue if j%2==0 else '#becbcd')
 txt(px+5*scale+12,py+h+11,'5 m',21,grey)
plot(-55,17,-23.82,-4.3,52,278,2356,640,'01    南北界与东西端')
plot(-54,-28,-22.9,-4.1,52,1060,1316,720,'02    西梯、教室与接廊')
plot(2.2,19.4,-22.9,-4.1,1412,1060,994,720,'03    东梯与 T05 敞口')
txt(52,1860,'图中横向为世界 X 轴。南、北界 Y = %.2f / %.2f m，东界 X = 13.14 m。相邻分区仅投影对应楼层，屋面与跨层细部详见剖面。'%(v['Y平移']-21.17,v['Y平移']-6.57),24,grey)
im.save(e/'接楼线框.png')
