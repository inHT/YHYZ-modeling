"""校验发布副本、原件、各类测线与输出图像。只在 T05 当前交接状态运行。"""
from pathlib import Path
import hashlib,csv,json,collections
from PIL import Image,ImageChops,ImageStat
p=Path(__file__).resolve().parents[1];e=p/'Evidence';r=p.parents[1]
def sha(f):
 with f.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def load(f):return json.loads(f.read_text('utf8'))
def ev(n):return load(e/(n+'.json'))
a=ev('root');b=ev('candidate');before=ev('before');parts=ev('parts');reg=ev('regression');planes=ev('planes')
assert a['sha']==sha(r/a['file'])==sha(p/b['file'])==sha(p/'Backup/05_桥檐与端口.blend')==planes['sha']
assert all(a[k]==b[k] for k in a if k not in ('image','file'))
assert all(a[k]==before[k] for k in ('blocks','faces','geometry','boundsBU','scale','offset'))
assert (e/'root.csv').read_bytes()==(e/'candidate.csv').read_bytes()
for name in ('candidate_reopen','regression'):
 assert ImageChops.difference(Image.open(e/'root_reopen.png').convert('RGB'),Image.open(e/(name+'.png')).convert('RGB')).getbbox() is None
assert not any(a[k] for k in ('changed','detached','errors','missing','topology','非正体积'))
assert not planes['非正体积'] and planes['实体数']==a['counts']['连通实体']
assert not ev('overlap') and not reg['高度变化']
assert [reg[k] for k in ('T01回测','T01西梯','T06回测','回测数')]==[634,1515,219,67]
assert len(a['doors'])==20 and sum(len(x[2]) for x in a['doors'])==24
assert a['outside']==len(before['outside'])==3492
assert sha(p/'Backup/T01_v03.blend')==sha(p.parent/'T01/Project_Building_Zone_T01_v03.blend')==before['sha']
assert sha(p.parent/'T06/Project_Building_Zone_T06_v01.blend')=='53d4c11310f0aae020ead44926c3c39502683c88db2f106907b07942148376b3'
assert sha(p.parent/'T01/Project_Building_Zone_T01_v02.blend')=='34a7d471567d8973410711fa88867b4b31025c15dcafa6cb98383568c8b7b7f6'
src=load(r/'01_Building_Analysis/Evidence/originals.json')[1:]
assert len(src)==3 and all(sha(Path(doc['Path']))==doc['Hash'].lower() for doc in src)
wanted=set(before['old'])-set(parts['remove'])
new={q+'_'+f+'_'+part for q,f,z,part,c,solids in parts['parts']}
got=set(row['对象'] for row in csv.DictReader((e/'root.csv').open(encoding='utf-8-sig')))
assert not(wanted&new) and wanted|new==got and len(got)==a['图层']['T05 · 单区检查']
images=sorted((p/'Preview').glob('*.png'))
assert len(images)==40
with (e/'previews.csv').open('w',encoding='utf-8-sig',newline='') as f:
 out=csv.writer(f)
 out.writerow(['文件','宽','高','亮度标准差','SHA-256'])
 for i,img in enumerate(images,1):
    assert img.name.startswith('%02d_'%i)
    with Image.open(img) as im:
        im.load();sd=ImageStat.Stat(im.convert('L')).stddev[0]
        assert sd>4
        out.writerow([img.name,*im.size,round(sd,3),sha(img)])
for n in ['分区总览','实景对照','阶段对读','四座东梯','接桥核对','审阅索引']:
 with Image.open(e/(n+'.jpg')) as im:im.load();assert im.width>2000
checks={'区域':'T05','版本':a['version'],'主工程及独立检查点':a['sha'],'开工前':before['sha'],'发布后重开像素及清单一致':True,'三份MC原件校验':True,
 '场景对象':a['objects'],'区外指纹不变':a['outside'],'统计':a['counts'],'分层':a['图层'],'原位保留':len(wanted),'撤换':len(parts['remove']),'新装':len(new),
 '总测线及净高':len(a['rays'])+len(a['stairs'])+len(a['bridge']),'明细':a['by'],'梯段最低采样净高':min(k[4] for k in a['stairs']),'桥口最低采样净高':min(k[4] for k in a['bridge']),
 '分间墙测点':len(planes['分间墙']),'重叠抽样各轮检出对数':[len(ev(k)) for k in ['initial','pass2','pass3','pass4','overlap']],'最终候选对数':17877,
 '零异常':{k:len(a[k]) for k in ('changed','detached','errors','missing','topology','非正体积')},
 '回测':{k:v for k,v in reg.items() if k!='rays'},'预览数':len(images),'核对图数':6}
(e/'checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),'utf8')
print(checks)
