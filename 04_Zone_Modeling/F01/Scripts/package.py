"""校验正式交付的预览、回测、工程、参考源。写检查摘要和预览清单。"""
from base import *
from PIL import Image,ImageChops
import numpy as np,csv
def get(k):return rd(e/(k+'.json'))
def source_files():
    assert sha(b/'T04_v02.blend')==sha(prev)==get('before')['sha']
    mc={}
    for item in rd(r/'01_Building_Analysis/Evidence/originals.json')[1:]:
        f=r/Path(item['Path']).name
        mc[f.name]=sha(f)
        assert mc[f.name]==item['Hash'].lower()
    assert len(mc)==3
    dump(e/'source_hash.json',mc)
    print('三个原始模型通过')
    return mc
def diff():
    with Image.open(e/'verified_reopen.png') as u,Image.open(e/'regression.png') as v:
        assert u.size==v.size
        d=ImageChops.difference(u.convert('RGB'),v.convert('RGB'))
        c1,c2,c3=d.split()
        mask=ImageChops.lighter(ImageChops.lighter(c1,c2),c3)
        return dict(分辨率=u.size,差异像素=u.width*u.height-mask.histogram()[0],最大通道差=mask.getextrema()[1])
def final():
    vc=get('verified');t=get('checked');reg=get('regression');g=get('joints')
    assert sha(src)==sha(cp)==sha(b/'06_完稿.blend')==vc['sha']==reg['sha']==g['版号']
    assert not [k for k in vc if t[k]!=vc[k] and k!='file']
    assert not any(vc[k] for k in ['detached','topology','非正体积','errors','missing','changed'])
    assert not any(g[k] for k in ['跨区','其余','重复'])
    assert reg['F01回测']==len(vc['rays']) and not reg['高度变化']
    counts={k:reg[k] for k in ['回测数','T06回测','T01回测','T01西梯','T05回测','C04回测','T04回测','T03回测','T02回测','F01回测']}
    assert sum(counts.values())==33584
    meta=[]
    files=sorted((p/'Preview').glob('*.png'))
    assert [int(f.name[:2]) for f in files]==list(range(1,41))
    for f in files:
        n=int(f.name[:2])
        mode='结构剖切' if n in (29,30,31,32) else '单区工作台' if n in range(11,18) else 'Cycles'
        with Image.open(f) as im:
            im.load()
            lo,hi=im.convert('L').getextrema()
            assert hi-lo>52 and min(im.size)>=750 and max(im.size)>=1800,(f.name,im.size,lo,hi)
            meta.append([f.name,mode,*im.size,lo,hi,sha(f)])
    assert len(set(row[-1] for row in meta))==40
    with (e/'preview.csv').open('w',newline='',encoding='utf-8-sig') as f:
        out=csv.writer(f);out.writerow('文件 类型 宽 高 最低灰度 最高灰度 SHA256'.split());out.writerows(meta)
    pics={}
    for key in ['看台总览','实景对读','分层与剖面','三桥通行','审阅索引','建模前后']:
        f=e/(key+'.jpg')
        with Image.open(f) as im:im.load();pics[f.name]=im.size
    c=get('layout')
    extra=diff()
    # 全景中非零的微小差异逐点回投。同时对单区两组复渲作全像素一致性校验。
    hits=get('pixel_hits')
    assert len(hits['明细'])==extra['差异像素']
    extra['像素中心命中']=hits['像素中心命中']
    extra['本区最大通道差']=max([d[2] for d in hits['明细'] if d[3]=='F01']+[0])
    for n in ('11','16'):
        f1,f2=[next(e.glob(k+n+'_*.png')) for k in ('核点','核根')]
        with Image.open(f1) as a,Image.open(f2) as b2:
            assert a.size==b2.size and ImageChops.difference(a.convert('RGB'),b2.convert('RGB')).getbbox() is None
            extra['单区'+n+'差异像素']=0
    obj=dict(主工程=src.name,独立检查点=cp.name,字节数=cp.stat().st_size,SHA256=vc['sha'],版本=vc['version'],开工底稿=get('before')['sha'],MC源文件=get('source_hash'),MC局部面数=len(np.load(e/'reference.npy')),区域外保护=vc['outside'],变化=vc['changed'],范围=vc['range'],几何=vc['counts'],单区=vc['图层'],座椅=c['座位颜色'],棚峰=len(c['棚线']),门=len(c['门']),窗=len(c['窗口']),场边梯=len(set(i[0] for i in c['台阶'])),跨桥=c['桥'],分项=vc['by'],检查数=len(vc['rays']),全工程回测=counts,累计=sum(counts.values()),问题=vc['errors'],体积异常=vc['非正体积'],悬空=vc['detached'],长凳支承点=sum(vc['横托接触']),候选对=g['初筛对数'],内部连接=g['连接类别'],跨界交叠=g['跨区'],未归类=g['其余'],完全重复=g['重复'],复渲=extra,正式预览=len(files),图版=pics)
    dump(e/'checks.json',obj)
    print(obj['累计'],extra,len(meta),len(pics))
if __name__=='__main__':
    if 'source' in sys.argv:source_files()
    else:final()
