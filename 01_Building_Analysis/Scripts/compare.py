import numpy as np, json, collections
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
base=Path(__file__).resolve().parents[1]
def geo(i):
    d=np.load(base/f'Work/geo{i}.npz')
    return d['c'].T,d['n'][:,2],d['idx'],d['h']
hashes=[]
for i in (1,2,3):
    (x,y,z),nz,idx,h=geo(i)
    print(i,collections.Counter(z[nz>.99]).most_common(18),collections.Counter(z[nz<-.99]).most_common(8))
    u=np.unique(h)
    t=np.unique(h[z>-40])
    print('唯一',len(u),len(t),'高于路面坐标',[(a[z>-35].min(),a[z>-35].max()) for a in [x,y,z]])
    hashes.append((u,t))
    grid=np.full((900,1320),-65,dtype=np.float32)
    np.maximum.at(grid,((560-y).astype(int),(x+700).astype(int)),z)
    np.save(base/f'Work/base{i}.npy',grid)
    if i==2:
        colors=np.array([[255,255,255],[231,232,228],[194,210,210],[107,166,170],[67,130,157],[43,84,120],[201,127,56],[177,52,40],[60,30,30]])
        im=Image.fromarray(colors[np.searchsorted([-47,-44,-40,-35,-30,-23,-16,-9],grid)].astype('uint8')).crop((200,110,1000,810)).resize((1600,1400),0)
        d=ImageDraw.Draw(im,'RGBA')
        for a in range(0,1600,100):
            d.line((a,0,a,1400),fill=(0,0,0,60))
            if a<1400:d.line((0,a,1600,a),fill=(0,0,0,60))
            for b in (10,730,1360):
                d.text((a+3,b),str(a//2-500),fill='black',font=ImageFont.truetype('arial.ttf',15))
                d.text((b,a+3),str(450-a//2),fill='black',font=ImageFont.truetype('arial.ttf',15))
        im.save(base/'Work/grid.png')
for a,b in [(0,1),(0,2),(1,2)]:
    for j in [0,1]:
        A,B=hashes[a][j],hashes[b][j]
        n=len(np.intersect1d(A,B,assume_unique=True))
        print('对比',a+1,b+1,j,n,len(A)-n,len(B)-n)
