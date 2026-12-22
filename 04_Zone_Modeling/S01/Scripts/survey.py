"""三翼参照投影，以首、三层和屋面为准，橙色为现有主体边界。"""
from base import *
import numpy as np
from PIL import Image,ImageDraw
data=np.load(e/'reference.npy')
for j,(x,y) in enumerate([(-133,-69),(-98,-127),(-42,-185)]):
 q=data.copy();q[:,0]-=x;q[:,1]-=y
 q=q[(q[:,0]>-10)&(q[:,0]<84)&(q[:,1]>-46)&(q[:,1]<5)]
 for h,n in [(-41,1),(-29,3),(-11,6)]:
    im=Image.new('RGB',(1360,756),'#f8f6ee');dr=ImageDraw.Draw(im)
    def pt(x,y):return (round((x+9)*14),round((6-y)*14))
    for a,c,z,i,k,t in q[(q[:,5]>.97)&(q[:,2]>=h-1.1)&(q[:,2]<=(h+2 if n<6 else 11))][np.argsort(q[(q[:,5]>.97)&(q[:,2]>=h-1.1)&(q[:,2]<=(h+2 if n<6 else 11)),2])]:
        u,v=pt(a,c);dr.rectangle([u-6,v-6,u+6,v+6],fill=('#a1c8d5' if z==h else '#ddd8c2' if z<h else (207,190-int(z-h)*13,140)))
    for a,c,z,i,k,t in q[(np.abs(q[:,5])<.03)&(q[:,2]>h+.16)&(q[:,2]<h+2.64)]:
        u,v=pt(a,c);dr.line((u-7*k,v-7*i,u+7*k,v+7*i),fill='#2d424d',width=2)
    for a in range(0,81,5):
        for c in range(0,-46,-5):
            u,v=pt(a,c);dr.text((u,v),f'{a},{c}',fill='#932823')
    for a,c,b,f in [(0,0,[73,75,74][j],-23),(-2/.73,-23,23.5/.73,-39)]:
        dr.rectangle([*pt(a,c),*pt(b,f)],outline='#e35813',width=2)
    im.save(w/zones[j]/'Evidence'/f'MC{n}.png')
