"""验算根工程、区域检查点及原件，逐张解码预览，核验前后构件清单。"""
from pathlib import Path
from PIL import Image, ImageChops
import numpy as np, hashlib,json,csv
from proof import proof
p=Path(__file__).resolve().parents[1];r=p.parents[1];e=p/'Evidence'
def sha(f):
 with f.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def data(f):return json.loads(f.read_text('utf8'))
a,b=[data(e/(tag+'.json')) for tag in ('candidate','root')]
assert all(b[k]==v for k,v in a.items() if k not in ['image','file'])
assert sha(r/'真实校园建筑项目.blend')==sha(p/a['file'])==b['sha']
assert sha(p/'Backup/03_真实校园建筑项目.blend')==sha(r/'03_Main_Structure/Main_Structure.blend')
assert all(sha(Path(doc['Path']))==doc['Hash'].lower() for doc in data(r/'01_Building_Analysis/Evidence/originals.json')[1:])
assert (e/'candidate.csv').read_bytes()==(e/'root.csv').read_bytes()
assert all(not a[key] for key in ('missing','changed','topology','detached','verticalIssues','obstructions'))
assert not data(e/'overlap.json')
expected={x['名称'] for x in csv.DictReader((r/'03_Main_Structure/Evidence/components.csv').open(encoding='utf-8-sig')) if x['区号']=='T06'}
parts=data(e/'parts3.json')
expected-=set(parts['remove'])
expected.update(f'{q}_{f}_{tag}' for q,f,z,tag,c,solids in parts['parts'])
assert expected=={x['对象'] for x in csv.DictReader((e/'root.csv').open(encoding='utf-8-sig'))}
x,y=[Image.open(e/(i+'_reopen.png')).convert('RGB') for i in ('candidate','root')]
assert ImageChops.difference(x,y).getbbox() is None
images=sorted((p/'Preview').glob('*.png'))
assert len(images)==25
with (e/'previews.csv').open('w',encoding='utf-8-sig',newline='') as fp:
 wr=csv.writer(fp);wr.writerow(['文件','宽度','高度','亮度标准差','SHA-256'])
 for j,f in enumerate(images,1):
    assert f.name.startswith('%02d_'%j)
    im=Image.open(f);im.load()
    std=float(np.array(im.convert('L')).std())
    assert std>4,f.name
    wr.writerow([f.name,*im.size,round(std,2),sha(f)])
rec={'主工程及检查点':b['sha'],'图数':len(images),'图像逐像素相同':True,'清单一致':True,'第三阶段备份哈希':sha(r/'03_Main_Structure/Main_Structure.blend'),'三份原件一致':True,'竖向':len(a['tests']),'水平':len(a['passage']),'候选与根工程区外不同对象':len(a['changed']),'新增对象':len(parts['parts']),'原件替换':parts['remove'],'上次碰撞数':len(data(e/'contact1.json')),'本次碰撞数':len(data(e/'overlap.json'))}
(e/'checks.json').write_text(json.dumps(rec,ensure_ascii=False,indent=1),'utf8')
proof([(i.name[:2],i) for i in images],'审阅索引.jpg',480,310,5)
proof([('03',next((r/'03_Main_Structure/Preview').glob('白模_14_*.png'))),('04',images[0]),('03',next((r/'03_Main_Structure/Preview').glob('白模_16_*.png'))),('04',images[2])],'阶段对读.jpg',760,535,2)
print(rec)
