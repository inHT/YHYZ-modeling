"""核对保存的建模节点，更新本阶段进度。"""
from base import *
name=sys.argv[1]
g=b/(name+'.blend');assert g.is_file() and g.stat().st_size>200000000
d=rd(e/'layout.json');dump(e/(name+'.json'),d)
log('实际建模进度','最新过程检查点 ['+name+'](04_Zone_Modeling/T07/Backup/'+name+'.blend)，校验值 `'+sha(g)+'`。已放样 '+str(len(d['院界']))+' 座院地。用户确认南院玻璃顶、弧屏和地下折返梯，北院只建一处格栅架、坐凳及汀步。保留九处原踏步和雨管。下一步完成剩余构件、试渲、检查、修复并重开验证。')
