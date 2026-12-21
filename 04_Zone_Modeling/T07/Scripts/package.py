"""归档前将场景验证、交接对象、接头类别和像素验证汇总到同一文件。"""
from base import *
from PIL import Image,ImageChops
import numpy as np,re,csv,collections
def get(k):return rd(e/(k+'.json'))
def short(t):return re.sub(r'\d+','',t.split('.')[0].split('_',2)[-1])
joints=collections.Counter()
for x,y,z,area,point in get('finalcontact'):
 assert x.startswith('T07_') and y.startswith('T07_')
 pair=sorted((short(x),short(y)))
 if '挂件' in pair or '屏腰梁' in pair:typ='曲屏骨架及木片挂件'
 elif '夹件' in pair or '栏顶扶手' in pair:typ='夹片及扶手接柱'
 elif '托颈' in pair or '扶手支臂' in pair:typ='梯段扶手支承'
 elif '斜撑' in pair:typ='斜撑接梁柱'
 elif '沟托' in pair or '管箍' in pair:typ='檐沟托架及管箍'
 else:raise ValueError(pair)
 joints[typ]+=1
assert sum(joints.values())==1158
assert get('finalcontact_统计')['对数']==17287
v=get('verified');t=get('checked');reg=get('regression')
assert v['sha']==reg['sha']==sha(src)==sha(cp)==sha(b/'04_三院精修.blend')
assert set(v)==set(t) and all(v[k]==t[k] for k in v if k!='file')
assert sha(prev)==sha(b/'F01_v01.blend')==get('before')['sha']
assert not any(v[k] for k in ['missing','changed','非正体积','topology','detached','errors'])
assert reg['总计']==45172 and reg['T07回测']==11588 and v['by']==reg['T07分组']
assert all(reg[k]==u for k,u in get('checkreg').items())
for name,ha in rd(p.parent/'F01/Evidence/source_hash.json').items():assert sha(r/name)==ha
im1=Image.open(e/'regression.png').convert('RGB')
for key in ['verified_reopen','checked_reopen']:
 im2=Image.open(e/(key+'.png')).convert('RGB')
 assert im1.size==im2.size and not ImageChops.difference(im1,im2).getbbox()
files=sorted((p/'Preview').glob('*.png'))
assert [int(q.name[:2]) for q in files]==list(range(1,41))
manifest=[]
for q in files:
 with Image.open(q) as im:
    im.load();lo,hi=im.convert('L').getextrema()
    assert min(im.size)>=995 and max(im.size)>=1900 and hi-lo>72,(q,im.size,lo,hi)
    num=int(q.name[:2]);mode='工作台' if num in (2,3,11,12,13,20,21,22,23,24,36,37) else 'Cycles'
    manifest.append([q.name,mode,*im.size,lo,hi,sha(q)])
assert len(set(t[-1] for t in manifest))==40
with (e/'preview.csv').open('w',newline='',encoding='utf-8-sig') as f:
 out=csv.writer(f);out.writerow('文件 类型 宽 高 灰度低 灰度高 SHA256'.split());out.writerows(manifest)
plates={}
for key in ['三院总览','九口实测','实景对读','南院下行梯','审阅索引','建模前后']:
 with Image.open(e/(key+'.jpg')) as im:im.load();plates[key]=im.size
layout=get('layout')
assert len(layout['门口'])==9
assert get('interface')['洞外对称差']==0
counts={k:v0 for k,v0 in reg.items() if k.endswith('回测') or k in ('回测数','T01西梯','总计')}
d=dict(主工程=src.name,检查点=cp.name,版本=v['version'],SHA256=v['sha'],字节=src.stat().st_size,底稿=sha(prev),参考源文件=rd(p.parent/'F01/Evidence/source_hash.json'),原始分块局部面=len(np.load(e/'reference.npy')),单区图层=v['图层'],外部未变化=v['outside'],接口修改=v['底托开洞'],洞口面积=get('interface')['洞口面积'],轮廓外变化面积=0,底托顶点最大误差米=v['开洞最大坐标偏差'],范围=v['range'],几何=v['counts'],抽检候选数=17287,内部连接=dict(joints),未归类=0,跨界冲突=0,异常={k:v[k] for k in ['missing','changed','非正体积','topology','detached','errors']},单区检查=v['by'],汇总=counts,旧测点命中变化=reg['高度变化'],西廊检查=reg['西廊投点变更'],复渲分辨率=im1.size,复渲RGB差异像素=0,预览数=len(files),图版=plates,分院面积=layout['铺装'],弧屏=layout['屏线'])
dump(e/'checks.json',d)
print(d['汇总'],d['SHA256'],len(manifest),len(plates))
