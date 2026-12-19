"""从坐标、标高和参数绘制技术图。所有线条均在空白画布生成。"""
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import math,csv,json,numpy as np
from pathlib import Path
p=Path(__file__).resolve().parents[1]
paper='#F6F5F0'; ink='#192F3B'; mute='#506674'; sea='#176F72'; orange='#B45331'; light='#CAD2D1'; pale='#E9EDE9'
white='#FDFCF7'; roof='#515B68'; glass='#7495A2'; dark='#39434A'; wood='#AE8055'; shade='#B8C2C0'
K=2
im=Image.new('RGB',(1800*K,1200*K),paper)
d=ImageDraw.Draw(im)
def pt(a):return tuple(round(v*K) for v in a)
def box(x,y,u,v,c,edge=None,w=1):
    d.rectangle(pt((min(x,u),min(y,v),max(x,u),max(y,v))),fill=c,outline=edge,width=round(K*w))
def poly(a,c,e=None,w=1):d.polygon(list(map(pt,a)),fill=c,outline=e,width=round(K*w))
def line(a,c=ink,w=1):d.line(list(map(pt,a)),fill=c,width=round(K*w),joint='curve')
def ln(x,y,u,v,c=ink,w=1):line([(x,y),(u,v)],c,w)
def oval(x,y,rx,ry,c,e=None,w=1):d.ellipse(pt((x-rx,y-ry,x+rx,y+ry)),fill=c,outline=e,width=round(w*K))
@lru_cache(None)
def font(sz,b):return ImageFont.truetype('C:/Windows/Fonts/'+('msyhbd.ttc' if b else 'msyh.ttc'),sz*K)
def tx(x,y,s,sz=22,c=ink,b=False,anchor='lm'):
    f=font(sz,b)
    bnd=d.textbbox(pt((x,y)),s,font=f,anchor=anchor)
    assert min(bnd)>=0 and bnd[2]<im.width and bnd[3]<im.height,(s,bnd)
    d.text(pt((x,y)),s,font=f,fill=c,anchor=anchor)
    return bnd[2]/K
def head(n,title,sub):
    box(0,0,1800,12,ink)
    tx(62,57,'余杭第一中学    /    建筑设计规范     +     02',20,sea,True)
    tx(62,115,title,42,ink,True)
    tx(1736,60,'设计图册     /     '+n+'     —     05',22,ink,True,'rm')
    tx(1736,121,sub,21,mute,False,'rm')
    ln(62,165,1738,165,ink,2)
def foot(n,text):
    ln(62,1125,1738,1125,light,2)
    tx(62,1160,text,19,mute)
    tx(1738,1160,'2026.12     /     方案  1.0     /     '+n,18,sea,True,'rm')
def title(x,y,s):tx(x,y,s,25,sea,True)
def para(x,y,ss,step=35,sz=21):
    for i,t in enumerate(ss):tx(x,y+i*step,t,sz,mute)
def tick(x,y):ln(x-5,y+5,x+5,y-5,orange,2)
def dim(x,u,y,s):
    ln(x,y,u,y,orange,1)
    tick(x,y);tick(u,y)
    tx((x+u)/2,y-22,s,19,orange,True,'mm')
def vertical(x,y,v,s):
    ln(x,y,x,v,orange)
    tick(x,y);tick(x,v)
    tx(x+15,(y+v)/2,s,19,orange,True)
def person(x,y,k):
    oval(x,y-k*1.6,k*.106,k*.12,ink)
    poly([(x-.115*k,y-1.43*k),(x+.125*k,y-1.43*k),(x+.175*k,y-.8*k),(x+.11*k,y-.76*k),(x+.09*k,y),(x+.025*k,y),(x,y-.72*k),(x-.06*k,y),(x-.12*k,y),(x-.17*k,y-.8*k)],ink)
def save(name):
    im.resize((1800,1200),Image.Resampling.LANCZOS).save(p/'Preview'/(name+'.png'))
