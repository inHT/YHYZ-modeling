"""验算根工程、区域检查点及原件，逐张解码预览，核验前后构件清单。"""
from pathlib import Path
from PIL import Image, ImageChops
import numpy as np, hashlib,json,csv
import sys,collections
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from proof import proof
p=Path(__file__).resolve().parents[2];r=p.parents[1];e=p/'Evidence/V03'
def sha(f):
 with f.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def data(f):return json.loads(f.read_text('utf8'))
a,b=[data(e/(tag+'.json')) for tag in ('candidate','root')]
assert all(b[k]==v for k,v in a.items() if k not in ['image','file'])
assert sha(r/'真实校园建筑项目.blend')==sha(p/a['file'])==b['sha']
assert sha(p/'Backup/T06_真实校园建筑项目.blend')==sha(p.parent/'T06/Project_Building_Zone_T06_v01.blend')=='53d4c11310f0aae020ead44926c3c39502683c88db2f106907b07942148376b3'
assert all(sha(Path(doc['Path']))==doc['Hash'].lower() for doc in data(r/'01_Building_Analysis/Evidence/originals.json')[1:])
assert (e/'candidate.csv').read_bytes()==(e/'root.csv').read_bytes()
assert all(not a[key] for key in ('missing','changed','topology','detached','verticalIssues','obstructions'))
assert not data(e/'overlap.json')
expected={x['名称'] for x in csv.DictReader((r/'03_Main_Structure/Evidence/components.csv').open(encoding='utf-8-sig')) if x['区号']=='T01'}
parts=data(e/'parts6.json')
expected-=set(parts['remove'])
expected.update(f'{q}_{f}_{tag}' for q,f,z,tag,c,solids in parts['parts'])
assert expected=={x['对象'] for x in csv.DictReader((e/'root.csv').open(encoding='utf-8-sig'))}
x,y=[Image.open(e/(i+'_reopen.png')).convert('RGB') for i in ('candidate','root')]
assert ImageChops.difference(x,y).getbbox() is None
images=sorted((p/'Preview/V03').glob('*.png'))
assert len(images)==42
with (e/'previews.csv').open('w',encoding='utf-8-sig',newline='') as fp:
 wr=csv.writer(fp);wr.writerow(['文件','宽度','高度','亮度标准差','SHA-256'])
 for j,f in enumerate(images,1):
    assert f.name.startswith('%02d_'%j)
    im=Image.open(f);im.load()
    std=float(np.array(im.convert('L')).std())
    assert std>4,f.name
    wr.writerow([f.name,*im.size,round(std,2),sha(f)])
reg=data(e/'regression.json')
walls=data(e/'planes.json')
assert reg['T06回测']==219 and reg['回测数']==67 and not reg['高度变化']
assert not walls['非正体积'] and walls['sha']==b['sha'] and walls['实体数']==b['counts']['连通实体']
assert len(walls['分间墙'])==225 and a['checks']==634
assert all(a[k]==data(e/'before.json')[k] for k in ['blocks','faces','geometry','boundsBU','scale','offset'])
assert not a['counts']['孤点'] and not a['counts']['退化面'] and not a['counts']['开边或绕序']
assert a['图层']['T01 · 单区检查']==len(expected)
assert a['图层']['T06 · 单区检查']==376 and a['outside']==len(data(p/'Evidence/baseline.json'))
assert sha(p/'Backup/T06_Project_Status.md')=='ff2732170b1ed5590fa43adab6343dec89f41cdd7c149444b056f1fbea1c36c7'
assert len(data(r/'01_Building_Analysis/Evidence/originals.json')[1:])==3
assert ImageChops.difference(y,Image.open(e/'regression.png').convert('RGB')).getbbox() is None
delta=data(e/'delta.json')
before=data(e/'before.json')
assert sha(p/'Project_Building_Zone_T01_v02.blend')==before['sha']
assert before['photo']==sha(r/'游戏地图现实参考图片/楼梯口.jpg')
assert a['preserved']==1928 and not a['unexpected'] and len(a['west'])==1515
assert len(delta['parts'])+len(delta['move'])+a['preserved']==a['counts']['对象']
assert all(not key.endswith(('折返梯','井口围栏直杆','回折护栏','平台西直杆')) for key in expected)
rec={'西梯专项':len(a['west']),'专项分项':dict(collections.Counter(t[0] for t in a['west'])),'上版哈希':before['sha'],'实景哈希':before['photo'],'本区保留':a['preserved'],'主工程及检查点':b['sha'],'图数':len(images),'重开及回测图像像素相同':True,'清单一致':True,
 'T06备份哈希':sha(p/'Backup/T06_真实校园建筑项目.blend'),'三份原件一致':True,
 '竖向':len(a['tests']),'水平':len(a['passage']),'安装深度':len(a['glazing']),'梯段净高':len(a['headroom']),
 '分间墙另测':len(walls['分间墙']),'非正体积':len(walls['非正体积']),'最低采样净高':min(t[4] for t in a['headroom']),
 'T06回测':reg['T06回测'],'主体标高回测':reg['回测数'],'区外对象':a['outside'],'区外指纹不同':len(a['changed']),
 'T01统计':a['counts'],'本次新装':len(delta['parts']),'本次移除':len(delta['remove']),'管件数':a['已移除管件'],'平移沿用':len(delta['move']),'层号中线及门组':a['门组'],
 '截面重叠对数':{name:len(data(e/(name+'.json'))) for name in ('overlap',)}}
(e/'checks.json').write_text(json.dumps(rec,ensure_ascii=False,indent=1),'utf8')

from PIL import ImageDraw,ImageFont
out=Image.new('RGB',(2430,3004),'#1c282e')
d=ImageDraw.Draw(out)
def label(x,y,t,size,c='white'):
 d.text((x,y),t,font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',size),fill=c,anchor='lm')
label(35,59,'T01     /     教学一翼     ·     分层门组修订',42)
label(2011,60,'42 张预览     /     v03',32,'#c9e3de')
order=[37,9,38,39,40,41,42,30,31,33,10,35,34,26,36,32,25,29,8,21,23,19,18,28,1,2,3,4,5,6,7,11,12,13,14,15,16,17,20,22,24,27]
assert sorted(order)==list(range(1,43))
for j,k in enumerate(order):
 f=images[k-1];im=Image.open(f);im.thumbnail((383,346),Image.Resampling.LANCZOS)
 x,y=25+j%6*398,120+(j//6)*409
 out.paste(im,(x+(383-im.width)//2,y+(346-im.height)//2))
 label(x+1,y+370,f.stem.replace('_','    '),23,'#aadfce' if j<12 else '#e3edef')
out.save(e/'审阅索引.jpg',quality=95,subsampling=0)
print(rec)
