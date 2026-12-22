"""南折廊验收记录。只读开工版、完稿版和三份重开结果。"""
from base import *
import re,collections,csv,math
from PIL import Image,ImageChops
Z='S04';out=e;folder=p;dest=cp
def get(k):return rd(e/(k+'.json'))
v=get('verified');t=get('checked');reg=get('regression');walk=get('walk')
assert set(v)==set(t) and all(v[k]==t[k] for k in v if k!='file')
assert v['sha']==reg['sha']==sha(cp)==sha(b/'07_收口复核.blend')==sha(src)==walk['SHA256']
assert sha(prev)==sha(b/'G02_v01.blend')==get('before')['sha']
assert not walk['异常']
assert all(reg[k]==u for k,u in get('checkreg').items())
assert not any(v[k] for k in ['missing','changed','非正体积','topology','detached','errors'])
assert v['by']==reg[Z+'分组'] and reg[Z+'回测']==len(v['rays'])
for file,digest in rd(w/'F01/Evidence/source_hash.json').items():assert sha(r/file)==digest
edge=get('edge_root')
assert edge==get('edge_check') and edge['SHA256']==v['sha'] and not edge['错误']
im1=Image.open(e/'verified_reopen.png').convert('RGB')
import numpy as np
comparison={}
for name in ['checked_reopen','regression']:
 im2=Image.open(e/(name+'.png')).convert('RGB')
 assert im1.size==im2.size
 delta=np.max(np.asarray(ImageChops.difference(im1,im2)),axis=2)
 comparison[name]=dict(差异像素=int(np.count_nonzero(delta)),总像素=delta.size,最大通道差=int(delta.max()),坐标及差值=[[int(x),int(y),int(delta[y,x])] for y,x in np.argwhere(delta>0)[:100]])
 print(name,comparison[name]['差异像素'],comparison[name]['最大通道差'])
# 逐像素保留工作台重渲差异，与工程字节、逐物件及测量的精确比对分开记录。
dump(out/'reopen_pixels.json',comparison)
assert get('scan8_统计')['交叠']==len(get('scan8'))==0
assert get('scan8_统计')['输入SHA256']==sha(e/'parts.json') and get('scan8_统计')['对象数']+4==v['counts']['对象']
assert sha(b/'07_收口复核.blend')==get('07_收口复核')['sha']
with (out/'rays.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.writer(f);writer.writerow('类别 X Y Z 方向 实际对象 距离 目标 距离目标'.split());writer.writerows(v['rays'])
u=dict(Blender=v['version'],SHA256=v['sha'],字节=dest.stat().st_size,开工版=sha(prev),工程=src.name,检查点=dest.name,外区未变=v['outside'],原始参照=v['geometry'],三份MC文件哈希比对=True,单区=v['counts'],坐标范围=v['range'],原位保留=v['不变对象'],已换出=get('parts')['remove'],初筛=get('scan8_统计'),附加扫描=walk,临空边= edge,工作台复渲对比={k:{a:b0 for a,b0 in v1.items() if a!='坐标及差值'} for k,v1 in comparison.items()},本区测线=reg[Z+'回测'],本区明细=v['by'],计入已建区=reg['总计'],异常={k:v[k] for k in ['missing','changed','非正体积','topology','detached','errors']})
u.update(另测步行及桥下=walk['条数'],内存峰值MiB=reg['峰值工作集MiB'],复渲秒=reg['工作台复渲秒'])
if '复查' in sys.argv:
 print('已经确认模型、复渲、联检与搭接',u['初筛'],u['另测步行及桥下']);sys.exit(0)
files=sorted((folder/'Preview').glob('*.png'))
assert [int(q.name[:2]) for q in files]==list(range(1,37))
manifest=[]
for q in files:
 assert q.stat().st_mtime>(b/'07_收口复核.blend').stat().st_mtime,q
 with Image.open(q) as im:
    im.load();lo,hi=im.convert('L').getextrema()
    assert min(im.size)>=840 and max(im.size)>=1900 and hi-lo>72,(q,im.size,lo,hi)
    num=int(q.name[:2]);mode='工作台' if 11<=num<=19 or num in (24,25) else 'Cycles'
    manifest.append([q.name,mode,*im.size,lo,hi,sha(q)])
assert len(set(t[-1] for t in manifest))==36
with (out/'preview.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.writer(f);writer.writerow('文件 类型 宽 高 灰度低 灰度高 SHA256'.split());writer.writerows(manifest)
plates={}
for pic in sorted(out.glob('*.jpg')):
 with Image.open(pic) as im:im.load();plates[pic.stem]=im.size
assert len(plates)==11
u.update(预览=len(manifest),图版=plates,工作台=11,Cycles=25)

dump(e/'checks.json',u)
print('图版',list(plates),'预览',len(manifest),'总计',reg['总计'])
