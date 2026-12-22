"""前庭验收记录。只读开工版、完稿版和三份重开结果。"""
from base import *
import re,collections,csv,math
from PIL import Image,ImageChops
Z='G02';out=e;folder=p;dest=cp
def get(k):return rd(e/(k+'.json'))
v=get('verified');t=get('checked');reg=get('regression');walk=get('walk')
assert set(v)==set(t) and all(v[k]==t[k] for k in v if k!='file')
assert v['sha']==reg['sha']==sha(cp)==sha(b/'04_精修.blend')==sha(src)==walk['SHA256']
assert sha(prev)==sha(b/'L02_v01.blend')==get('before')['sha']
assert not walk['异常']
assert all(reg[k]==u for k,u in get('checkreg').items())
assert not any(v[k] for k in ['missing','changed','非正体积','topology','detached','errors'])
assert v['by']==reg[Z+'分组'] and reg[Z+'回测']==len(v['rays'])
for file,digest in rd(w/'F01/Evidence/source_hash.json').items():assert sha(r/file)==digest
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
def short(t):return re.sub(r'\d+','',t.split('.')[0].split('_',2)[-1])
cats=collections.Counter();jointlist=[]
for x,y,z,area,points in get('finalscan'):
 assert x.startswith('G02_') and y.startswith('G02_')
 pair={short(x),short(y)};a=' '.join(pair)
 typ=tuple(sorted((x[4:6],y[4:6])))
 if typ==('PL','PL'):
    assert x.split('_')[2][:3]==y.split('_')[2][:3]
    kind='同株干枝和叶团'
 elif typ==('GD','GD') and '灌丛' in a:
    kind='低枝贴沿' if '岛沿' in a else '灌丛与土及绿篱'
 elif typ==('FL','FL') and '槽叶' in a:kind='花叶搭接'
 elif typ==('AR','FL') and ('花土' in a or '托' in a or '支杆' in a or '星柱' in a):kind='花土、支架与花叶'
 elif typ==('HT','HT') and '管' in a:kind='管箍与弯接'
 elif typ==('LT','LT') and '护肋' in a:kind='庭灯护肋嵌接'
 elif pair=={'展窗折线','展窗格横'}:kind='展窗折线焊接'
 elif pair=={'挂幅绛底','挂幅绷条'}:kind='挂幅压边'
 elif typ==('AR','AR') and any(word in a for word in ['球灯支杆','星饰托柱','带托','星柱']):kind='雕塑入座及球灯'
 else:raise ValueError(pair)
 cats[kind]+=1;jointlist.append([kind,x,y,z,area,*points])
assert sum(cats.values())==get('finalscan_统计')['交叠']
assert get('finalscan_统计')['输入SHA256']==sha(e/'parts.json') and get('finalscan_统计')['对象数']==v['counts']['对象']
with (out/'joints.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.writer(f);writer.writerow('分类 甲 乙 高度 截面面积 西 南 东 北'.split());writer.writerows(jointlist)
with (out/'rays.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.writer(f);writer.writerow('类别 X Y Z 方向 实际对象 距离 目标 距离目标'.split());writer.writerows(v['rays'])
u=dict(Blender=v['version'],SHA256=v['sha'],字节=dest.stat().st_size,开工版=sha(prev),工程=src.name,检查点=dest.name,外区未变=v['outside'],原始参照=v['geometry'],三份MC文件哈希比对=True,单区=v['counts'],坐标范围=v['range'],原位保留=v['不变对象'],已换出=get('parts')['remove'],初筛=get('finalscan_统计'),有意搭接=dict(cats),工作台复渲对比={k:{a:b0 for a,b0 in v1.items() if a!='坐标及差值'} for k,v1 in comparison.items()},本区测线=reg[Z+'回测'],本区明细=v['by'],计入已建区=reg['总计'],异常={k:v[k] for k in ['missing','changed','非正体积','topology','detached','errors']})
u.update(另测连续步行=walk['条数'],内存峰值MiB=reg['峰值工作集MiB'],复渲秒=reg['工作台复渲秒'])
if '复查' in sys.argv:
 print('已经确认模型、复渲、联检与搭接',u['有意搭接'],u['另测连续步行']);sys.exit(0)
files=sorted((folder/'Preview').glob('*.png'))
assert [int(q.name[:2]) for q in files]==list(range(1,41))
manifest=[]
for q in files:
 with Image.open(q) as im:
    im.load();lo,hi=im.convert('L').getextrema()
    assert min(im.size)>=840 and max(im.size)>=1900 and hi-lo>72,(q,im.size,lo,hi)
    num=int(q.name[:2]);mode='工作台' if 11<=num<=17 or num in (30,32) else 'Cycles'
    manifest.append([q.name,mode,*im.size,lo,hi,sha(q)])
assert len(set(t[-1] for t in manifest))==40
with (out/'preview.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.writer(f);writer.writerow('文件 类型 宽 高 灰度低 灰度高 SHA256'.split());writer.writerows(manifest)
plates={}
for pic in sorted(out.glob('*.jpg')):
 with Image.open(pic) as im:im.load();plates[pic.stem]=im.size
assert len(plates)==10
u.update(预览=len(manifest),图版=plates,工作台=9,Cycles=31)
hits=get('reopen_hits')
assert len(hits)==sum(t0['差异像素'] for t0 in comparison.values()) and all(h[4].startswith('T05_') for h in hits)
u.update(差异点中心命中='T05 背景',补拍机位=4)
dump(out/'checks.json',u)
print(Z,u['SHA256'],u['单区'],u['计入已建区'],u['有意搭接'],u['预览'],len(plates))
