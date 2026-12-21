"""标明 P004 中各院位置，局部仅作等比放大。"""
from base import *
from PIL import Image,ImageDraw,ImageFont
img=Image.open(next((r/'游戏地图现实参考图片').glob('42998084*'))).convert('RGB')
can=Image.new('RGB',(1512,964),'#f2f1ec');d=ImageDraw.Draw(can)
def txt(x,y,t,n,c='#193344'):
 d.text((x,y),t,fill=c,font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n))
def paste(box,area):
 a,b,c,d=box;sub=img.crop((round(a*img.width),round(b*img.height),round(c*img.width),round(d*img.height)))
 x,y,w,h=area;sub=sub.resize((w,h),Image.Resampling.LANCZOS);can.paste(sub,(x,y))
txt(36,22,'P004    /    四翼三院位置核对',34)
txt(1110,34,'上方为操场，图右为南',23)
paste((0,.08,1,.57),(36,94,1440,391))
for i,lab in enumerate(['北院','中院','南院']):
 x=[538,765,1028][i];d.rounded_rectangle((x-43,121,x+43,164),4,fill='#115d5b' if i!=2 else '#bb502a');txt(x-23,125,lab,23,'white')
d.rectangle((962,283,1134,391),outline='#ffd476',width=4)
paste((.645,.279,.808,.464),(36,518,650,408))
txt(730,535,'南院局部   /   黄色框内及周边',31)
txt(730,614,'图中可以辨认灰色顶面和深褐色弧形构件。',25)
txt(730,670,'在原模型相应位置，玻璃顶下有一部折返楼梯。',25)
txt(730,726,'台阶从院地向下，经半层平台到达地下空间。',25)
txt(730,806,'航拍无法直接确认地下用途，左图只作等比放大。',22,'#646962')
txt(730,877,'T07     /     实景索引  P004',22,'#115d5b')
can.save(e/'P004_南院定位.png')
