"""塔身与馆体原始面中心按法向投影。橙色为水平面，深色为垂直面。"""
from base import *
from PIL import Image,ImageDraw,ImageFont
import numpy as np
arr=np.load(e/'reference.npy');pos=arr[:,:3];norm=arr[:,3:]
def view(n,px,py,x0,x1,y0,y1,mask):
 sca=min(1080/(x1-x0),1230/(y1-y0))
 out=Image.new('RGB',(int((x1-x0)*sca+45),int((y1-y0)*sca+45)),'#fffdf6');pen=ImageDraw.Draw(out)
 def xy(x,y):return 27+(x-x0)*sca,18+(y1-y)*sca
 for k in range(int(x0),int(x1)+1,2 if x1-x0<35 else 10):
    pen.line([xy(k,y0),xy(k,y1)],fill='#dddcd1');pen.text(xy(k,y0),str(k),fill='#222')
 for k in range(int(y0),int(y1)+1,2 if y1-y0<55 else 10):
    pen.line([xy(x0,k),xy(x1,k)],fill='#dbcaca');pen.text((0,xy(x0,k)[1]),str(k),fill='#222')
 for j in np.flatnonzero(mask):
    x,y=xy(px[j],py[j]);r0=sca*.15
    pen.rectangle([x-r0,y-r0,x+r0,y+r0],fill='#bf6630' if abs(norm[j,2])>.80 else '#223c51')
 out.save(e/(n+'.png'))
x,y,z=pos.T
view('MC_E',y,z,-222,-202,-43,4,(x>76)&(x<80))
view('MC_S',x,z,62,82,-43,4,(y<-216)&(y>-220))
for k in [1,3,5,6]:
 t=-42+6*(k-1)
 view('MC_%d'%k,x,y,61,83,-223,-201,(z>t+.2)&(z<t+5.9))
view('MC_顶',x,y,61,83,-223,-201,z>-5)
