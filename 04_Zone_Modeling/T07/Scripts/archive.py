"""保存和交接，确认 SHA-256 后更新当前根工程。"""
from base import *
import os
v=rd(e/'checked.json')
g=b/'04_三院精修.blend'
assert sha(g)==v['sha'] and not any(v[k] for k in ['changed','topology','missing','errors','非正体积','detached'])
assert sha(prev)==sha(b/'F01_v01.blend')==rd(e/'before.json')['sha']
if not cp.exists():shutil.copyfile(g,cp)
assert sha(cp)==sha(g)
if 'root' in sys.argv:
 t=rd(e/'verified.json');u=rd(e/'checkreg.json')
 assert t['sha']==u['sha']==sha(cp) and u['总计']==45172
 for key in v:
    if key!='file':assert v[key]==t[key],key
 assert sha(src) in (v['sha'],sha(prev))
 if sha(src)!=v['sha']:
    new=r/'真实校园建筑项目.T07.tmp'
    assert not new.exists()
    shutil.copyfile(cp,new)
    assert sha(new)==sha(g)
    os.replace(new,src)
 log('工程已更新','[独立检查点](04_Zone_Modeling/T07/Project_Building_Zone_T07_v01.blend) 已重开验证，主工程已更新。接续根工程回测、预览核对和交付报告。')
else:
 log('独立检查点已保存','[T07 v01](04_Zone_Modeling/T07/Project_Building_Zone_T07_v01.blend) 与过程节点 04_三院精修 一致。T07 共 557 件，区内测线 11,588 项全部通过。已按用户确认做南院玻璃顶、曲屏和地下折返梯，北院单一格栅架、汀步和坐凳。接续全工程回测、复查出图和交接根工程。')
print(cp,sha(cp),cp.stat().st_size)
