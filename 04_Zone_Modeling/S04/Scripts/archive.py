"""保护开工版和独立检查点，验证复测后同步根文件。"""
from base import *
import os
tag,mode=sys.argv[-2:]
f=b/(tag+'.blend')
v=rd(e/'checked.json')
assert sha(f)==v['sha'] and not any(v[k] for k in ['missing','changed','非正体积','topology','detached','errors'])
assert sha(b/'G02_v01.blend')==sha(prev)==rd(e/'before.json')['sha']
assert sha(src) in [rd(b/'V01/Evidence/checks.json')['SHA256'],sha(f)]
if mode=='copy':
 backup(f,cp)
 log('保存检查点',f'[S04 独立工程](04_Zone_Modeling/S04/{cp.name}) 与 {tag} 字节一致。正在重开复核，未交接。')
elif mode=='pass':
 t=rd(e/'verified.json');reg=rd(e/'checkreg.json')
 assert all(t[key]==v[key] for key in v if key!='file')
 assert reg['sha']==v['sha']==sha(cp) and reg['S04回测']==len(v['rays'])
 tmp=r/'真实校园建筑项目.S04.tmp'
 assert not tmp.exists()
 if sha(src)!=sha(cp):
    shutil.copyfile(cp,tmp);assert sha(tmp)==sha(cp)
    os.replace(tmp,src)
 log('折廊已保存','S04 独立工程已重开。主工程已更新，接续根工程回测、检查预览和进度报告。')
else:raise ValueError(mode)
print(cp,sha(cp),cp.stat().st_size)
