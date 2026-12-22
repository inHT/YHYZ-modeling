from base import *
from PIL import Image,ImageDraw
import numpy as np
raw=np.load(e/'reference.npy')
# 单位为原始导出网格，叠加主体轮廓；建筑边线来自竖直面的中心点。
for steps,z in enumerate([-41,-35,-11]):
 R=10;im=Image.new('RGB',(1520,2040),'#fbf7ee');dr=ImageDraw.Draw(im)
 def xy(x,y):return (round((x+73)*R),round((-y-21)*R))
 for x,y,h,i,j,n in raw[(raw[:,5]>.98)&(raw[:,2]>=z-1)&(raw[:,2]<=z+.4)]:
    a,c=xy(x,y);col=('#dbd9d1' if h<=z-.85 else '#a7ced3' if h==z else '#cec5b8')
    dr.rectangle((a-4,c-4,a+4,c+4),fill=col)
 for x,y,h,i,j,n in raw[(np.abs(raw[:,5])<.02)&(raw[:,2]>z+.25)&(raw[:,2]<z+(1.82 if steps else 3))]:
    a,c=xy(x,y);dr.line((a-5*j,c-5*i,a+5*j,c+5*i),fill='#3c454a',width=2)
 for q,f,st,n,c,parts in rd(r/'03_Main_Structure/Evidence/geometry.json'):
    if q=='S04' and n=='折廊顶板':
        pts=[xy(x/.73,y/.73) for x,y,h in parts[0][0] if h==19.72];dr.line(pts+[pts[0]],fill='#b03512',width=2)
 for y in range(30,224,10):
    for x in range(-70,79,20):
        a,c=xy(x,-y);dr.text((a,c),str(x)+','+str(-y),fill='#86341b')
 im.save(e/('放样%d.png'%steps))
