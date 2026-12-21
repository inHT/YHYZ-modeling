"""核对节点后独立保存，再重开复核。西厅接续自东馆独立文件。"""
from base import *
import os
Z,tag,mode=sys.argv[-3:];one=Z=='L01';file=cp if one else cp2;path=p if one else p2;out=path/'Evidence'
f=path/'Backup'/(tag+'.blend')
v=rd(out/'checked.json')
assert sha(f)==v['sha'] and not any(v[k] for k in ['missing','changed','非正体积','topology','detached','errors'])
assert sha(b/'G01_v01.blend')==sha(prev)==rd(e/'before.json')['sha']
assert sha(src) in [sha(prev),sha(f)]
if mode=='copy':
 backup(f,file)
 log(Z+' 保存检查点',f'[{Z} 独立工程](04_Zone_Modeling/{Z}/{file.name}) 与 {tag} 字节一致。正在重开复核，未交接。')
else:
 t=rd(out/'verified.json');reg=rd(out/'checkreg.json')
 assert all(t[key]==v[key] for key in v if key!='file')
 assert reg['sha']==v['sha']==sha(file) and reg[Z+'回测']==len(v['rays'])
 if one:
    backup(cp,p2/'Backup/L01_v01.blend')
    log('东馆已复核','[L01 独立工程](04_Zone_Modeling/L01/'+cp.name+') 核验通过，立面、入口、楼梯和阅览层完成。按本轮指定接续 L02 西厅，保留独立工程与开工备份，待联检、出图和报告。')
 else:
    tmp=r/'真实校园建筑项目.L02.tmp'
    assert sha(cp)==sha(p2/'Backup/L01_v01.blend') and not tmp.exists()
    if sha(src)!=sha(file):
        shutil.copyfile(file,tmp);assert sha(tmp)==sha(file)
        os.replace(tmp,src)
    log('两区已保存','L01、L02 均已重开。主工程已更新，接续根工程回测、检查预览和进度报告。')
print(file,sha(file),file.stat().st_size)
