"""验证已发布版本、修订范围、重开结果、原始参照、旧区与全部预览。"""
from pathlib import Path
import csv,hashlib,json
from PIL import Image,ImageChops,ImageStat
p=Path(__file__).resolve().parents[2];e=p/'Evidence/V02';r=p.parents[1]
def read(n):return json.loads((e/(n+'.json')).read_text('utf8'))
def sha(f):
 with f.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
src=read('source');a=read('root');b=read('candidate');c=read('planes');reg=read('regression')
delta=read('delta');geom=read('parts');layout=read('layout')
before=json.loads((p/'Evidence/before.json').read_text('utf8'))
assert sha(r/a['file'])==sha(p/b['file'])==a['sha']==c['sha']==sha(p/'Backup/V02/03_檐底与接缝.blend')
v1=p/'Project_Building_Zone_T05_v01.blend'
assert src['sha']==sha(v1)==sha(p/'Backup/V02'/v1.name)
assert sha(p.parent/'T01/Project_Building_Zone_T01_v03.blend')==before['sha']
assert sha(p.parent/'T06/Project_Building_Zone_T06_v01.blend')=='53d4c11310f0aae020ead44926c3c39502683c88db2f106907b07942148376b3'
mc=json.loads((r/'01_Building_Analysis/Evidence/originals.json').read_text('utf8'))[1:]
assert len(mc)==3 and all(sha(Path(q['Path']))==q['Hash'].lower() for q in mc)
assert all(a[k]==before[k] for k in ('blocks','faces','geometry','boundsBU','scale','offset'))
assert all(a[k]==b[k] for k in a if k not in ('image','file'))
assert (e/'root.csv').read_bytes()==(e/'candidate.csv').read_bytes()
for name in ('candidate_reopen','regression'):
 assert ImageChops.difference(Image.open(e/'root_reopen.png').convert('RGB'),Image.open(e/(name+'.png')).convert('RGB')).getbbox() is None
wanted=set(before['old'])-set(geom['remove'])
names=lambda parts:{q+'_'+f+'_'+n for q,f,z,n,col,solids in parts}
got=set(row['对象'] for row in csv.DictReader((e/'root.csv').open(encoding='utf-8-sig')))
assert wanted|names(geom['parts'])==got==(set(src['obj'])-set(delta['撤换']))|names(delta['新增'])
assert not any('东梯' in k and ('门' in k or k.endswith(('廊墙','踢脚'))) for k in got)
assert sum(k.endswith('贴窗半层平台') for k in got)==16
assert sum(k.endswith(('东上梯段','西返梯段')) for k in got)==32
assert len(got)==a['图层']['T05 · 单区检查']==a['counts']['对象']==4681
assert not any(a[k] for k in ['errors','changed','保留变化','detached','topology','missing','非正体积'])
assert not c['非正体积'] and not read('overlap') and c['实体数']==a['counts']['连通实体']
assert [reg[k] for k in ('T01回测','T01西梯','T06回测','回测数')]==[634,1515,219,67] and not reg['高度变化']
assert len(a['doors'])==20 and a['原梯件']==68 and a['保留指纹']==4300 and a['outside']==3492
assert len(a['rays'])+len(a['stairs'])+len(a['bridge'])==9231 and len(c['分间墙'])==675
images=sorted((p/'Preview/V02').glob('*.png'))
assert set(int(k.name[:2]) for k in images)=={1,4,5,7,8,9,13,18,19,21,22,23,24,25,26,27,28,29,30,33,38,39,40,*range(41,57)}
boards=['本次修订','航拍对照','入口对照','屋面前后','屋面测线','审阅索引']
with (e/'previews.csv').open('w',encoding='utf-8-sig',newline='') as fp:
 out=csv.writer(fp);out.writerow(['文件','宽','高','亮度标准差','SHA-256'])
 for path in images+[e/(name+'.jpg') for name in boards]:
    with Image.open(path) as im:
        im.load();sd=ImageStat.Stat(im.convert('L')).stddev[0]
        assert sd>4 and max(im.size)>1500,path
        out.writerow([path.name,*im.size,round(sd,3),sha(path)])
result={'版本':'04.T05.2','根工程与检查点':a['sha'],'修订前':src['sha'],'原件及旧区校验':True,'两版重开清单及复渲一致':True,'区外不变':a['outside'],'区内原件不变':a['保留指纹'],'撤换':len(delta['撤换']),'新增':len(delta['新增']),'网格统计':a['counts'],'开放入口':len(a['doors']),'移除门组':sum(k.endswith('门框') for k in delta['撤换']),'翼坡':4,'跨院缓坡':3,'折点':layout['折点'],'东落管':layout['雨水管'],'测线及净高':len(a['rays'])+len(a['stairs'])+len(a['bridge']),'分项':a['by'],'测线异常':len(a['errors']),'分间墙测点':len(c['分间墙']),'体积异常':len(c['非正体积']),'失联':len(a['detached']),'截面抽查':read('overlap_统计'),'回测':{k:v for k,v in reg.items() if k!='rays'},'预览数量':len(images),'核对图':boards}
(e/'checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),'utf8')
print({k:v for k,v in result.items() if k!='分项'})
