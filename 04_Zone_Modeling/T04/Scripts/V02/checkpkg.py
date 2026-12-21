"""校验 T04 v02 交付文件，读取已重开检查的数据，不启动建模。"""
from pathlib import Path
from PIL import Image,ImageChops
import json,hashlib,re,collections
p=Path(__file__).resolve().parents[2]
r=p.parents[1]
e=p/'Evidence/V02'
vdir=p/'Preview/V02'
back=p/'Backup/V02'
def get(f):
    return json.loads(f.read_text('utf-8-sig'))
def sha(f):
    h=hashlib.sha256()
    with f.open('rb') as b:
        for c in iter(lambda:b.read(4*1024*1024),b''):
            h.update(c)
    return h.hexdigest()
def dat(n):
    return get(e/(n+'.json'))
v=dat('verified')
b=dat('before')
a=dat('passed')
pl=dat('planes')
g=dat('regression')
root=r/'真实校园建筑项目.blend'
cp=p/'Project_Building_Zone_T04_v02.blend'
assert (p/'Project_Building_Zone_T04_v01.blend').exists()
digest=sha(root)
assert digest==sha(cp)==sha(back/'02_收口.blend')==v['sha']==a['sha']==pl['sha']==g['sha']
assert sha(back/'T02_v01.blend')==sha(p.parent/'T02/Project_Building_Zone_T02_v01.blend')==b['sha']
mc={}
for k in get(r/'01_Building_Analysis/Evidence/originals.json')[1:]:
    f=r/Path(k['Path']).name
    mc[f.name]=sha(f)
    assert mc[f.name]==k['Hash'].lower()
assert len(mc)==3 and v['geometry']==b['geometry'] and not g['高度变化']
assert v['outside']==len(b['outside']) and not v['changed']
for rec in [v,a]:
    assert not any(rec[k] for k in ['missing','changed','topology','detached','非正体积','obstructions','verticalIssues'])
    assert not any(rec['counts'][k] for k in ('开边或绕序','孤点','退化面'))
    assert [i[3] for i in rec['门组']]==[2,1,1,1,1] and not rec['已移除管件']
    assert rec['checks']==sum(map(len,(rec['tests'],rec['glazing'],rec['passage'],rec['headroom'])))
    assert rec['checks']+len(rec['west'])+len(pl['分间墙'])==g['T04回测']
    assert rec['move']==199 and rec['copies']==5
assert pl['实体数']==v['counts']['连通实体'] and not pl['非正体积'] and not dat('overlap') and not dat('overlap_统计')['交叠']
assert len(dat('parts')['links'])==v['共用'] and all(k.startswith('T01_') for k in dat('parts')['links'].values())
group={k:g[k] for k in ['回测数','T06回测','T01回测','T01西梯','T05回测','C04回测','T04回测','T03回测','T02回测']}
total=sum(group.values())
def pixel(f1,f2):
    with Image.open(f1) as i,Image.open(f2) as j:
        assert i.size==j.size
        diff=ImageChops.difference(i.convert('RGB'),j.convert('RGB'))
        u,w,t=diff.split()
        m=ImageChops.lighter(ImageChops.lighter(u,w),t)
        return {'宽高':i.size,'RGB不同像素':i.width*i.height-m.histogram()[0],'最大通道差':m.getextrema()[1]}
d=pixel(e/'verified_reopen.png',e/'regression.png')
assert d['RGB不同像素']==0
files=sorted(vdir.glob('*.png'))
assert len(files)==v['counts']['新相机']==42 and [int(k.name[:2]) for k in files]==list(range(1,43))
meta={}
for f in files+[e/(k+'.jpg') for k in ('修订总览','修订前后','西梯与房间','审阅索引')]:
    with Image.open(f) as im:
        im.load()
        assert min(im.size)>=700
        lo,hi=im.convert('L').getextrema()
        assert hi-lo>40
        meta[f.name]={'宽高':im.size,'灰度范围':[lo,hi],'sha256':sha(f)}
assert len(set(i['sha256'] for i in meta.values()))==len(meta)
old={}
for f in e.glob('原*.png'):
    # 开工前图按 53% 或 62% 出图，仅检查相机画幅和可读性。正式复渲仍按原分辨率逐像素比较。
    with Image.open(f) as i,Image.open(vdir/f.name[1:]) as j:
        k=min([.53,.62],key=lambda s:abs(i.width/j.width-s))
        assert abs(i.width-j.width*k)<1.01 and abs(i.height-j.height*k)<1.01
        assert i.convert('L').getextrema()[1]-i.convert('L').getextrema()[0]>40
        old[f.name]={'修订前宽高':i.size,'修订后宽高':j.size,'原比例':k}
assert len(old)==7
spec=dict(collections.Counter(y[0] for y in v['west']))
cnt=v['counts']
layer=v['图层']
ids=dat('overlap_统计')
base={k:len(v[k]) for k in ('tests','glazing','passage','headroom','west')}
base['分间墙']=len(pl['分间墙'])
assert sum(base.values())==g['T04回测']
result={'工程':root.name,'检查点':cp.name,'字节数':cp.stat().st_size,'SHA256':digest,'开工前SHA256':b['sha'],'Blender':v['version'],'MC源文件':mc,'受保护网格':v['outside'],'范围外变化':v['changed'],'图层网格':layer,'T01关联':v['共用'],'移位复用':v['move'],'复用方格':v['copies'],'T04与T05合计':cnt,'正体积实体':pl['实体数'],'候选对':ids,'T04分项':base,'专项细分':spec,'门组':v['门组'],'根工程各区复核':group,'根工程检查总数':total,'工作台第35机位复渲':d,'同机位修订前后对照':old,'预览与图版':meta}
(e/'checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n','utf8')
print(digest,total,d,base,len(meta),min((min(k['宽高']) for k in meta.values())))
