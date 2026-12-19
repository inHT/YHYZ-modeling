"""交付检查，只读核对图像、工程、原件哈希、已有报告本地链接。"""
from pathlib import Path
import csv,hashlib,json,re,sys
from PIL import Image
import numpy as np
from urllib.parse import unquote
p=Path(__file__).resolve().parents[1];e=p/'Evidence';pv=p/'Preview';root=p.parent
def sha(f):
    with f.open('rb') as s:return hashlib.file_digest(s,'sha256').hexdigest()
r,c=[json.loads((e/(n+'.json')).read_text('utf8')) for n in ['root','candidate']]
assert sha(root/'真实校园建筑项目.blend')==sha(p/'Main_Structure.blend')==r['sha256']==c['sha256']
assert (e/'candidate_bounds.csv').read_bytes()==(e/'root_bounds.csv').read_bytes()
for key in ('counts','geometry','floors','envelopes','rays','topology','missing'):assert r[key]==c[key]
assert not json.loads((e/'overlap.json').read_text('utf8'))
checks={}
for f in json.loads((root/'01_Building_Analysis/Evidence/originals.json').read_text('utf8'))[1:]:
    assert sha(Path(f['Path']))==f['Hash'].lower()
checks['三份原件']='匹配'
s=[]
for f in sorted(pv.glob('*.png')):
    im=Image.open(f);im.load()
    sig=np.std(np.asarray(im.resize((128,128)).convert('L')))
    assert sig>5,(f,sig)
    s.append([f.name,im.width,im.height,round(float(sig),3),sha(f)])
assert len(s)==52,len(s)
with (e/'previews.csv').open('w',newline='',encoding='utf-8-sig') as fo:
    w=csv.writer(fo);w.writerow(['文件','宽','高','亮度标准差','SHA256']);w.writerows(s)
checks['预览数量']=len(s)
for f1,f2 in [(e/'candidate_reopen.png',e/'root_reopen.png'),(e/'root_reopen.png',pv/'01_整体等轴测.png')]:
    d=abs(np.array(Image.open(f1),int)-np.array(Image.open(f2),int))
    checks[f1.stem+' 对照 '+f2.stem]=dict(差异像素=int((d.max(axis=2)>0).sum()),通道平均绝对差=float(d.mean()),最大差=int(d.max()))
    assert d.mean()<.05
if 'docs' in sys.argv:
    for f in [p/'Structure_Progress_Report.md',root/'Project_Status.md']:
        urls=re.findall(r'\]\(([^)]+)\)',f.read_text('utf8'))
        for url in urls:
            if url.startswith(('https://','http://','#')):continue
            assert (f.parent/unquote(url.split('#')[0])).exists(),url
        checks[f.name+'链接数']=len(urls)
print(checks)
(e/'checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),'utf8')
