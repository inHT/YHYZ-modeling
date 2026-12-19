"""以主参照向上面心投影，区分主要楼面、顶构及外围杂点。"""
import numpy as np
from PIL import Image, ImageDraw
from pathlib import Path
p=Path(__file__).resolve().parents[1]
x,y,z,a=np.load(p.parent/'02_Architecture_Bible/Evidence/surface.npy').T
m=np.full((640,510),-48.)
np.maximum.at(m,((375-y).astype(int),(x+260).astype(int)),z)
c=np.array([[249,249,249],[218,225,226],[159,185,175],[128,154,158],[98,124,143],[78,91,126],[45,54,77],[226,150,83],[194,99,65]],dtype='uint8')
im=Image.fromarray(c[np.digitize(m,[-41.5,-37,-32,-26,-19,-11.1,-8.1,-5.2])]).resize((1530,1920),0)
dr=ImageDraw.Draw(im,'RGBA')
for x in range(-250,241,10):
    i=(x+260)*3
    dr.line((i,0,i,1920),(20,10,70,74 if x%50==0 else 26))
    if x%20==0:
        for j in range(10,1910,300):dr.text((i,j),str(x),fill='#550015',stroke_fill='white',stroke_width=1)
for y in range(-250,361,10):
    j=(375-y)*3
    dr.line((0,j,1530,j),(20,10,70,74 if y%50==0 else 26))
    if y%20==0:
        for i in range(5,1530,360):dr.text((i,j),str(y),fill='#20107a',stroke_fill='white',stroke_width=1)
im.save(p/'Evidence/01_源高点定位.png')
