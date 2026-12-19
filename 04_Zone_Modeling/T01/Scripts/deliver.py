"""验算根工程、区域检查点及原件，逐张解码预览，核验前后构件清单。"""
from pathlib import Path
from PIL import Image, ImageChops
import numpy as np, hashlib,json,csv
from proof import proof,photos
p=Path(__file__).resolve().parents[1];r=p.parents[1];e=p/'Evidence'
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
parts=data(e/'parts4.json')
expected-=set(parts['remove'])
expected.update(f'{q}_{f}_{tag}' for q,f,z,tag,c,solids in parts['parts'])
assert expected=={x['对象'] for x in csv.DictReader((e/'root.csv').open(encoding='utf-8-sig'))}
x,y=[Image.open(e/(i+'_reopen.png')).convert('RGB') for i in ('candidate','root')]
assert ImageChops.difference(x,y).getbbox() is None
images=sorted((p/'Preview').glob('*.png'))
assert len(images)==29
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
assert a['图层']['T06 · 单区检查']==376 and a['outside']==len(data(e/'baseline.json'))
assert sha(p/'Backup/T06_Project_Status.md')=='ff2732170b1ed5590fa43adab6343dec89f41cdd7c149444b056f1fbea1c36c7'
assert len(data(r/'01_Building_Analysis/Evidence/originals.json')[1:])==3
assert ImageChops.difference(y,Image.open(e/'regression.png').convert('RGB')).getbbox() is None
rec={'主工程及检查点':b['sha'],'图数':len(images),'重开及回测图像像素相同':True,'清单一致':True,
 'T06备份哈希':sha(p/'Backup/T06_真实校园建筑项目.blend'),'三份原件一致':True,
 '竖向':len(a['tests']),'水平':len(a['passage']),'安装深度':len(a['glazing']),'梯段净高':len(a['headroom']),
 '分间墙另测':len(walls['分间墙']),'非正体积':len(walls['非正体积']),'最低采样净高':min(t[4] for t in a['headroom']),
 'T06回测':reg['T06回测'],'主体标高回测':reg['回测数'],'区外对象':a['outside'],'区外指纹不同':len(a['changed']),
 'T01统计':a['counts'],'新增网格对象':len(parts['parts']),'本区替换':parts['remove'],
 '截面重叠对数':{name:len(data(e/(name+'.json'))) for name in ('sample','fixed','full_first','full_second','overlap')}}
(e/'checks.json').write_text(json.dumps(rec,ensure_ascii=False,indent=1),'utf8')
proof([(i.stem.replace('_','    '),i) for i in images],'审阅索引.jpg',512,322,5)
proof([(caption,f) for j in [1,5,9,18] for caption,f in [('建模前    /    T06 确认版内的教学一翼',next(e.glob('Prev%02d_*'%j))),('本轮    /    '+images[j-1].stem.replace('_','    '),images[j-1])]],'阶段对读.jpg',790,510,2)
proof([(caption,f) for i,j in [(6,3),(29,27),(12,24),(4,19),(60,18)] for caption,f in [('P%03d    /    实景参照'%i,photos[i]),('T01    /    '+images[j-1].stem.replace('_','    '),images[j-1])]],'照片对读.jpg',800,540,2)
print(rec)
