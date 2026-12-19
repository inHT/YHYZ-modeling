"""从磁盘验证基准、独立版和根工程。发布仅在原基准未变化时以同目录临时文件替换。"""
from pathlib import Path
import json,csv,os,hashlib,shutil,sys
from PIL import Image,ImageChops,ImageStat
p=Path(__file__).resolve().parents[1];e=p/'Evidence';root=p.parents[1]
mode=sys.argv[1]
def sha(f):
 with f.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def read(tag):return json.loads((e/(tag+'.json')).read_text('utf8'))
before=read('before')
main=root/'真实校园建筑项目.blend'
orig=p/'Backup/T05_v02.blend'
path=p/'Project_Building_Zone_C04_v01.blend'
temp=p/'Backup/05_栏座修订.blend'
assert sha(orig)==before['sha']==sha(p.parent/'T05/Project_Building_Zone_T05_v02.blend')
assert not read('overlap') and not read('overlap_统计')['交叠']
def verify(tag,f):
 v=read(tag)
 assert v['sha']==sha(f)
 for key in ['errors','changed','detached','topology','保留变化','非正体积','missing']:
    assert not v[key],(tag,key,v[key][:2])
 assert v['outside']==8221 and v['保留指纹']==4 and v['counts']['对象']==397
 assert len(v['rays'])==8517
 assert all(v[k]==before[k] for k in ('blocks','faces','geometry','boundsBU','scale','offset'))
 assert v['图层']['C04 · 单区检查']==397
 return v
a=verify('fixed',temp)
if mode=='candidate':
 assert not path.exists() and sha(main)==before['sha']
 with temp.open('rb') as src,path.open('xb') as fp:shutil.copyfileobj(src,fp)
 print('已创建独立检查点',path,sha(path))
 assert sha(path)==a['sha']
 sys.exit()
b=verify('candidate',path)
assert a['sha']==b['sha'] and a['rays']==b['rays']
assert (e/'fixed.csv').read_bytes()==(e/'candidate.csv').read_bytes()
def prior(file):
 data=read(file)
 assert not data['高度变化']
 assert [data[k] for k in ('回测数','T06回测','T01回测','T01西梯','T05回测','T05车道')]==[67,219,634,1515,9231,30]
 return data
import numpy as np
points=set();summary=[]
def agree(first,second):
 with Image.open(e/(first+'.png')) as A,Image.open(e/(second+'.png')) as B:
    assert A.size==B.size
    diff=ImageChops.difference(A.convert('RGB'),B.convert('RGB'))
    ar=np.asarray(diff).max(axis=2)
    pts={(int(x),int(y)) for y,x in zip(*np.where(ar>0))}
    summary.append([first,second,len(pts),int(ar.max()),diff.getbbox()])
    if first.endswith('_only'):assert not pts,summary[-1]
    elif pts:
        assert len(pts)<.0001*ar.size and ar.max()<=4,summary[-1]
        points.update(pts)
prior('checkreg')
agree('fixed_reopen','candidate_reopen');agree('candidate_reopen','checkreg')
if mode in ('map','finalmap','final'):
 if mode!='map':
    agree('root_reopen','candidate_reopen');agree('root_reopen','regression')
 (e/'pixelset.json').write_text(json.dumps(sorted(points)),'utf8')
 print(summary)
 if mode!='final':sys.exit()
def pixelcheck(names):
 for tag in names:
    records=read(tag+'_pixels')
    assert records['源文件']==a['sha']
    hit={(x,y) for x,y,n in records['取点'] if not n.startswith('C04')}
    assert hit>=points
    agree('candidate_only',tag+'_only')
mc=json.loads((root/'01_Building_Analysis/Evidence/originals.json').read_text('utf8'))[1:]
assert len(mc)==3 and all(sha(root/Path(q['Path']).name)==q['Hash'].lower() for q in mc)
if mode=='publish':
 pixelcheck(['candidate','fixed'])
 assert sha(main)==before['sha']
 pending=root/'C04_v01_待切换.blend.tmp'
 with path.open('rb') as src,pending.open('xb') as fp:shutil.copyfileobj(src,fp)
 assert sha(pending)==b['sha'] and sha(main)==before['sha']
 os.replace(pending,main)
 assert sha(main)==b['sha']
 print('已切换根工程',b['sha']);sys.exit()
assert mode=='final'
c=verify('root',main)
assert c['sha']==b['sha'] and c['rays']==b['rays']
assert (e/'candidate.csv').read_bytes()==(e/'root.csv').read_bytes()
reg=prior('regression')
pixelcheck(['candidate','root'])
pics=sorted((p/'Preview').glob('*.png'))
assert [int(f.name[:2]) for f in pics]==list(range(1,36))
with (e/'preview.csv').open('w',encoding='utf-8-sig',newline='') as fp:
 w=csv.writer(fp);w.writerow(['文件','宽','高','SHA256'])
 for f in pics:
    with Image.open(f) as im:
        im.load();assert min(im.size)>=850 and max(ImageStat.Stat(im.convert('RGB')).stddev)>6,f
        w.writerow([f.name,*im.size,sha(f)])
for f in ['分区总览.jpg','阶段对读.jpg','实景对照.jpg','平剖与净空.jpg','审阅索引.jpg','桥头线框.png']:
 with Image.open(e/f) as im:im.verify()
# 对所有位于梁底以下的本区求值包围盒做整段车道排除，不以洞口高度推算梁底。
with (e/'root.csv').open(encoding='utf-8-sig') as fp:
 rows=list(csv.DictReader(fp))
low=[v for v in rows if float(v['底'])<4.84998]
assert all(float(v['东'])<=27.74 or float(v['西'])>=34.31 for v in low)
west=max(float(v['东']) for v in low if float(v['东'])<=27.74)
east=min(float(v['西']) for v in low if float(v['西'])>=34.31)
out={k:c[k] for k in ('sha','version','图层','cam','outside','counts','by','range','errors','changed','detached','topology','非正体积')}
out.update(低位件数量=len(low),低位件边界=[west,east],车道边界=[27.74,34.31],旧版=before['sha'],原始参照文件=len(mc),单区重开像素相同=True,全景及单区复渲差异=summary,接口线框对象=len(read('edges')),预览=len(pics),截面抽样=read('overlap_统计'),旧区复测={k:v for k,v in reg.items() if k!='rays'},测线总数=len(c['rays']),桥面最大绝对偏差_m=max(abs(r[6]-r[8]) for r in c['rays'] if r[0] in ('端部齐平','通行标高')))
(e/'checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),'utf8')
print('校验成功',out['sha'],out['桥面最大绝对偏差_m'],len(pics))
