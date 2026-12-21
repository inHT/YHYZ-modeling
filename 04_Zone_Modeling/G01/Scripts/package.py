"""实测、场景保护、初筛交叠归类、工程复开及图像归档。"""
from base import *
from PIL import Image,ImageChops
import numpy as np,re,csv,collections
def get(k):return rd(e/(k+'.json'))
def short(t):return re.sub(r'\d+','',t.split('.')[0].split('_',2)[-1])
cats=collections.Counter();jointlist=[]
plants={'石前色带','矮花带','箱植','侧池冠幅','前缘修剪'}
for x,y,z,area,points in get('scan3'):
 assert x.startswith('G01_') and y.startswith('G01_')
 pair={short(x),short(y)}
 if pair<=plants:kind='同池或箱内冠幅相邻'
 elif pair in [{'伸缩骨','剪撑轴'},{'门剪撑','剪撑轴'}]:kind='活动门剪撑轴入位'
 elif pair=={'横向挂轨','题壁字板'}:kind='字板背槽嵌挂轨'
 elif pair=={'门把座','门把'}:kind='门把端连接'
 elif pair=={'出水弯','后立管'}:kind='立管弯接'
 else:raise ValueError(pair)
 cats[kind]+=1;jointlist.append([kind,x,y,z,area,*points])
assert sum(cats.values())==get('scan3_统计')['交叠']==343
with (e/'joints.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.writer(f);writer.writerow('分类 甲 乙 高度 截面面积 西 南 东 北'.split());writer.writerows(jointlist)
v=get('verified');t=get('checked');reg=get('regression')
assert v['sha']==reg['sha']==sha(src)==sha(cp)==sha(b/'03_门岗精修.blend')
assert set(v)==set(t) and all(v[k]==t[k] for k in v if k!='file')
assert sha(prev)==sha(b/'T07_v01.blend')==get('before')['sha']
assert not any(v[k] for k in ['missing','changed','非正体积','topology','detached','errors'])
assert reg['总计']==51999 and reg['G01回测']==6827 and v['by']==reg['G01分组']
assert all(reg[k]==u for k,u in get('checkreg').items())
for name,ha in rd(p.parent/'F01/Evidence/source_hash.json').items():assert sha(r/name)==ha
im1=Image.open(e/'regression.png').convert('RGB')
for key in ['verified_reopen','checked_reopen']:
 im2=Image.open(e/(key+'.png')).convert('RGB')
 assert im1.size==im2.size and not ImageChops.difference(im1,im2).getbbox()
u=dict(Blender=v['version'],SHA256=v['sha'],字节=cp.stat().st_size,开工版=sha(prev),工程=src.name,检查点=cp.name,外区未变=v['outside'],原始参照=v['geometry'],三份MC文件哈希比对=True,单区=v['counts'],坐标范围=v['range'],原位保留=v['不变对象'],已换出=get('parts')['remove'],初筛=get('scan3_统计'),有意搭接=dict(cats),工作台复渲RGB差异像素=0,本区测线=reg['G01回测'],本区明细=v['by'],计入已建区=reg['总计'],内存峰值MiB=reg['峰值工作集MiB'],复渲秒=reg['工作台复渲秒'],异常={k:v[k] for k in ['missing','changed','非正体积','topology','detached','errors']})
print(cats,reg['总计'],u['SHA256'])
if 'model' in sys.argv:
 dump(e/'model.json',u)
 log('模型验收通过','[独立检查点](04_Zone_Modeling/G01/'+cp.name+') 与[主工程](真实校园建筑项目.blend)一致。主门 617 件，6,827 项本区检查、合计 51,999 项通过。[测量汇总](04_Zone_Modeling/G01/Evidence/model.json)。正在输出 36 张正式分区预览、对照图和报告，未开始其他区域。')
 raise SystemExit(0)
files=sorted((p/'Preview').glob('*.png'))
assert [int(q.name[:2]) for q in files]==list(range(1,37))
manifest=[]
for q in files:
 with Image.open(q) as im:
    im.load();lo,hi=im.convert('L').getextrema()
    assert min(im.size)>=995 and max(im.size)>=1900 and hi-lo>72,(q,im.size,lo,hi)
    num=int(q.name[:2]);mode='工作台' if num in (11,12,13,14,15,16,17,27,28) else 'Cycles'
    manifest.append([q.name,mode,*im.size,lo,hi,sha(q)])
assert len(set(t[-1] for t in manifest))==36
with (e/'preview.csv').open('w',newline='',encoding='utf-8-sig') as f:
 out=csv.writer(f);out.writerow('文件 类型 宽 高 灰度低 灰度高 SHA256'.split());out.writerows(manifest)
plates={}
for key in ['主门总览','门洞实测','实景对读','门额与题刻','审阅索引','建模前后','单区六面','接头详查']:
 with Image.open(e/(key+'.jpg')) as im:im.load();plates[key]=im.size
for img in list(e.glob('*.png'))+files:
 with Image.open(img) as obj:obj.verify()
 with Image.open(img) as obj:obj.load()
u.update(预览=len(manifest),图版=plates,工作台=9,Cycles=27)
dump(e/'checks.json',u)
print('逐图检查通过',len(manifest),len(plates))
