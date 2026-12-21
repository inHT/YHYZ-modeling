"""两馆各自检查汇总。只读取原件，对比节点、模型求值、测线、联检和预览。"""
from base import *
import re,collections,csv,math
from PIL import Image,ImageChops
Z=sys.argv[1];one=Z=='L01';out=e if one else e2;folder=p if one else p2;dest=cp if one else cp2
def get(k):return rd(out/(k+'.json'))
v=get('verified');t=get('checked');reg=get('checkreg' if one else 'regression')
assert set(v)==set(t) and all(v[k]==t[k] for k in v if k!='file')
assert v['sha']==reg['sha']==sha(dest)==sha(folder/('Backup/05_东馆完稿.blend' if one else 'Backup/04_两馆完稿.blend'))
assert sha(prev)==sha(b/'G01_v01.blend')==rd(e/'before.json')['sha']
assert sha(cp)==sha(p2/'Backup/L01_v01.blend')
if not one:
 assert sha(src)==sha(cp2)
 assert all(reg[k]==u for k,u in get('checkreg').items())
assert not any(v[k] for k in ['missing','changed','非正体积','topology','detached','errors'])
assert v['by']==reg[Z+'分组'] and reg[Z+'回测']==len(v['rays'])
for file,digest in rd(w/'F01/Evidence/source_hash.json').items():assert sha(r/file)==digest
im1=Image.open(out/'verified_reopen.png').convert('RGB')
for name in (['checked_reopen'] if one else ['checked_reopen','regression']):
 im2=Image.open(out/(name+'.png')).convert('RGB')
 assert im1.size==im2.size and not ImageChops.difference(im1,im2).getbbox()
def short(t):return re.sub(r'\d+','',t.split('.')[0].split('_',2)[-1])
cats=collections.Counter();jointlist=[]
for x,y,z,area,points in get('scan5'):
 assert x.startswith(Z+'_') and y.startswith(Z+'_')
 pair={short(x),short(y)};a=' '.join(pair)
 if '把手' in a and '把座' in a:kind='把手入座'
 elif '西雨管' in a:kind='雨管支座和弯接'
 elif '拉杆' in a:kind='悬挑雨篷拉杆入座'
 elif '扣件' in a:kind='点夹连接立柱及玻璃'
 elif any(word in a for word in ['手','压手','木扶','下横','横杆','扶栏','扶手柱','梯栏']):kind='栏杆与柱、横档及支座'
 elif pair=={'梯下横','梯内小柱'}:kind='栏杆与柱、横档及支座'
 else:raise ValueError(pair)
 cats[kind]+=1;jointlist.append([kind,x,y,z,area,*points])
assert sum(cats.values())==get('scan5_统计')['交叠']==(860 if one else 1208)
with (out/'joints.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.writer(f);writer.writerow('分类 甲 乙 高度 截面面积 西 南 东 北'.split());writer.writerows(jointlist)
with (out/'rays.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.writer(f);writer.writerow('类别 X Y Z 方向 实际对象 距离 目标 距离目标'.split());writer.writerows(v['rays'])
u=dict(Blender=v['version'],SHA256=v['sha'],字节=dest.stat().st_size,开工版=sha(prev if one else cp),工程=dest.name if one else src.name,检查点=dest.name,外区未变=v['outside'],原始参照=v['geometry'],三份MC文件哈希比对=True,单区=v['counts'],坐标范围=v['range'],原位保留=v['不变对象'],已换出=get('parts')['remove'],初筛=get('scan5_统计'),有意搭接=dict(cats),工作台复渲RGB差异像素=0,本区测线=reg[Z+'回测'],本区明细=v['by'],计入已建区=reg['总计'],异常={k:v[k] for k in ['missing','changed','非正体积','topology','detached','errors']})
if not one:u.update(内存峰值MiB=reg['峰值工作集MiB'],复渲秒=reg['工作台复渲秒'])
files=sorted((folder/'Preview').glob('*.png'))
assert [int(q.name[:2]) for q in files]==list(range(1,25))
manifest=[]
for q in files:
 with Image.open(q) as im:
    im.load();lo,hi=im.convert('L').getextrema()
    assert min(im.size)>=860 and max(im.size)>=1900 and hi-lo>72,(q,im.size,lo,hi)
    num=int(q.name[:2]);mode='工作台' if 11<=num<=17 else 'Cycles'
    manifest.append([q.name,mode,*im.size,lo,hi,sha(q)])
assert len(set(t[-1] for t in manifest))==24
with (out/'preview.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.writer(f);writer.writerow('文件 类型 宽 高 灰度低 灰度高 SHA256'.split());writer.writerows(manifest)
plates={}
for pic in sorted(out.glob('*.jpg')):
 with Image.open(pic) as im:im.load();plates[pic.stem]=im.size
assert len(plates)==(6 if one else 8)
u.update(预览=len(manifest),图版=plates,工作台=7,Cycles=17)
dump(out/'checks.json',u)
print(Z,u['SHA256'],u['单区'],u['计入已建区'],u['有意搭接'],u['预览'],len(plates))
