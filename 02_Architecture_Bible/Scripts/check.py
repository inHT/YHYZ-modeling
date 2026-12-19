"""检查交付物的逻辑对应、原件完整性与重渲差异。"""
import csv,hashlib,json,re
from pathlib import Path
from urllib.parse import unquote
from PIL import Image
import numpy as np
p=Path(__file__).resolve().parents[1]
root=p.parent
a=root/'01_Building_Analysis'
e=p/'Evidence'
def sha(f):
    with f.open('rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
def read(f):return f.read_text('utf-8-sig')
def rows(f):return list(csv.DictReader(read(f).splitlines()))
def doc(f):return read(p/f)
def info(f):return json.loads(read(e/f))
originals=json.loads(read(a/'Evidence/originals.json'))
for i,src in enumerate(originals):
    f=Path(src['Path']) if i else p/'Backup/00_真实校园建筑项目.blend'
    assert sha(f)==src['Hash'].lower(),f
assert sha(a/'Campus_Survey.blend')=='a1587e2ac8ea386a8dee22d1dffd8eb3231430b7ed605313e0999ab3a2f3a211'
photos=rows(a/'Evidence/photos.csv')
for r in photos:
    assert sha(root/'游戏地图现实参考图片'/r['源文件'])==r['SHA256'].lower()
assert len(photos)==104
assert sha(root/'真实校园建筑项目.blend')==sha(p/'Design_Reference.blend')==info('root.json')['sha256']==info('candidate.json')['sha256']
assert info('root.json')['geometry']==info('inspection.json')['A']['geometry']
table=doc('Building_Design_Table.md')
zones=rows(e/'controls.csv')
assert set(re.findall(r'^\|([A-Z]\d\d) ',table,re.M))==set(r['编号'] for r in zones) and len(zones)==32
for r in zones:
    line=next(line for line in table.splitlines() if line.startswith('|'+r['编号']+' '))
    assert len(line.split('|'))==9
    numbers=re.findall(r'-?\d+',line.split('|')[2].replace('−','-'))
    assert numbers==list(r.values())[2:6],line
mats=doc('Material_Library_Plan.md')
assert set(re.findall(r'^\|(M\d\d) ',mats,re.M))=={'M%02d'%i for i in range(1,21)}
for m in re.findall(r'^\|M\d\d .+',mats,re.M):
    assert len(m.split('|'))==9 and re.search(r'#[0-9A-F]{6}',m)
    l,h,q=map(float,re.findall(r'0\.\d+',m.split('|')[3]))
    assert l<=q<=h
n=0
for f in [*p.glob('*.md'),root/'Project_Status.md']:
    body=read(f)
    assert '\ufffd' not in body
    for link in re.findall(r'\]\(([^)]+)\)',body):
        if link.startswith('http'):continue
        target=f.parent/unquote(link)
        if target!=e/'checks.json':assert target.exists(),(f,link)
        n+=1
ims=sorted((p/'Preview').glob('*.png'))
assert len(ims)==6
for i,f in enumerate(ims):
    image=Image.open(f)
    assert image.size==((1800,1200) if i<5 else (2048,1536)) and np.std(np.asarray(image))>10
one,two=[np.array(Image.open(f),dtype=np.int16) for f in [e/'副本试渲.png',ims[-1]]]
delta=abs(one-two)
assert delta.mean()<.01
assert abs(4.35+8*.1625-5.65)<1e-6 and abs(2*1.935+2*2.7+1.68-10.95)<1e-6
report=dict(原导出=3,原始根工程备份=1,调查工程=1,原始图片=len(photos),分区及框=len(zones),材料=20,本地链接=n,预览=len(ims),像素差异数=int((delta>0).any(axis=2).sum()),通道绝对差均值=float(delta.mean()),通道最大差=int(delta.max()),预览校验={f.name:sha(f) for f in ims})
print(report)
(e/'checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf8')
assert info('checks.json')==report
