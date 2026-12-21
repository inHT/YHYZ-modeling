"""选择柱廊曝光并保存原预览，提取根工程与检查点的工作台复渲差异位置。"""
from base import *
from PIL import Image
import numpy as np
for i,lab in [(4,'门面'),(5,'柱廊'),(6,'门面'),(38,'门面')]:
 f=next((p/'Preview').glob('%02d_*.png'%i))
 source=e/(lab+f.name)
 assert Image.open(f).size==Image.open(source).size
 if sha(f)!=sha(source):
    backup(f,e/('初光'+f.name))
    shutil.copyfile(source,f)
 assert sha(f)==sha(source)
a,b1=[np.array(Image.open(e/(t+'.png')).convert('RGB'),np.int16) for t in ['verified_reopen','regression']]
d=abs(a-b1).max(axis=2)
yx=np.argwhere(d>0)
dump(e/'pixels.json',[[int(x),int(y),int(d[y,x])] for y,x in yx])
print(len(yx),'像素；全部差异位置已留档')
