"""同一份候选同时校对装配清单、评估网格、扫掠和射线，通过后留独立版。"""
from base import *
z,tag,scan=sys.argv[1:]
assert z in zones
folder=w/z;ev=folder/'Evidence'
file=folder/'Backup'/(tag+'.blend')
s0=rd(ev/(tag+'.json'));check=rd(ev/'validated.json')
test=rd(ev/(scan+'_统计.json'))
assert s0['sha']==sha(file)==check['sha']
assert s0['清单']==test['输入SHA256']==sha(ev/'parts.json')
assert not test['交叠'] and test['对数']>1000 and not rd(ev/(scan+'.json'))
assert not any(check[k] for k in ['missing','changed','非正体积','topology','detached','errors'])
assert len(check['rays'])>5000 and check['counts']['对象']==s0['对象']
if cp(z).exists() and sha(cp(z))!=sha(file):
 # 初版文件与装配节点完全一致，保留原节点后更新独立版。
 import os
 assert check['本区指纹'].keys()==rd(ev/'verified_初版.json')['本区指纹'].keys()
 assert sha(cp(z))==rd(ev/'verified_初版.json')['sha']==sha(folder/'Backup'/(s0['相机修正来源']+'.blend'))
 tmp=folder/(z+'_相机中转.blend')
 backup(file,tmp)
 os.replace(tmp,cp(z))
backup(file,cp(z))
dump(ev/'checks.json',dict(SHA256=sha(cp(z)),节点=tag,扫描=scan,截面=test,保护对象=check['outside'],测线=len(check['rays']),分组=check['by'],统计=check['counts']))
status(f'[{z} 独立版](04_Zone_Modeling/{z}/{cp(z).name}) 已出，装配、射线和结构检查通过。正在核对图版和累计工程，主工程仍保留开工版。')
print(z,'独立版已存',sha(cp(z)))
